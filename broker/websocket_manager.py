import time
import threading
import logging
from SmartApi.smartWebSocketV2 import SmartWebSocketV2
from engine.tick_processor import TickProcessor

# Configure logging for production auditing
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class WebSocketManager:
    def __init__(self, broker, token_list, exchange_type=2):
        self.broker = broker
        self.token_list = token_list
        self.exchange_type = exchange_type  # Support for dynamic exchanges
        self.connected = False
        self.running = False
        self.last_tick_timestamp = 0
        self.tick_callback = None
        self.sws = None
        self.tick_processor = TickProcessor()
        self.tick_count = 0 
        self._lock = threading.Lock()
        self._reconnect_delay = 2

    def set_tick_callback(self, callback):
        self.tick_callback = callback

    def build_socket(self):
        self.sws = SmartWebSocketV2(
            self.broker.jwt_token,
            getattr(self.broker, "api_key", ""),
            self.broker.client_code,
            self.broker.feed_token
        )
        self.sws.on_open = self.on_open
        self.sws.on_data = self.on_data
        self.sws.on_error = self.on_error
        self.sws.on_close = self.on_close

    def connect(self):
        with self._lock:
            if self.sws:
                try:
                    self.sws.close()
                except Exception:
                    pass
            
            try:
                self.build_socket()
                threading.Thread(target=self.sws.connect, daemon=True).start()
                return True
            except Exception as e:
                logging.error(f"WS CONNECT ERROR: {e}")
                return False

    def on_open(self, wsapp):
        logging.info("WS CONNECTED")
        with self._lock:
            self.connected = True
            self.tick_count = 0  # Reset counter on new connection
            self._reconnect_delay = 2
        self.subscribe()

    def on_data(self, wsapp, message):
        self.last_tick_timestamp = time.time()
        self.tick_count += 1
        
        if self.tick_count % 100 == 0:
            logging.info(f"Ticks Received : {self.tick_count}")

        # Protected processing
        try:
            self.tick_processor.process(message)
            if self.tick_callback:
                self.tick_callback(message)
        except Exception as e:
            logging.exception(f"TICK PROCESS ERROR: {e}")

    def on_error(self, wsapp, error):
        logging.exception(f"WS ERROR: {error}")
        self.connected = False

    def on_close(self, wsapp):
        logging.warning("WS CLOSED")
        with self._lock:
            self.connected = False

    def subscribe(self):
        try:
            logging.info(f"SUBSCRIBING TOKENS: {self.token_list} | Exchange: {self.exchange_type}")
            token_data = [{"exchangeType": self.exchange_type, "tokens": self.token_list}]
            self.sws.subscribe("stream_1", 1, token_data)
        except Exception as e:
            logging.error(f"SUBSCRIBE ERROR: {e}")

    def feed_stale(self, seconds=30):
        if self.last_tick_timestamp == 0:
            return False
        return (time.time() - self.last_tick_timestamp) > seconds

    def reconnect(self):
        logging.info(f"Attempting reconnect in {self._reconnect_delay}s...")
        time.sleep(self._reconnect_delay)
        self._reconnect_delay = min(self._reconnect_delay * 2, 60)
        self.connect()

    def heartbeat_loop(self):
        while self.running:
            time.sleep(10)
            if self.running and ((not self.connected) or self.feed_stale()):
                self.reconnect()

    def start(self):
        self.running = True
        self.connect()
        threading.Thread(target=self.heartbeat_loop, daemon=True).start()

    def stop(self):
        self.running = False
        if self.sws:
            self.sws.close()
        logging.info("WebSocket Manager Stopped")