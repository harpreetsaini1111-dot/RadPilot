import pyotp
import logging
from SmartApi import SmartConnect
from config import Config

class AngelLiveBroker:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.connected = False
        self.jwt_token = None
        self.feed_token = None
        self.api_key = Config.API_KEY
        self.client_code = Config.CLIENT_ID
        self.obj = None
        self.login()

    def login(self):
        try:
            # Initialize SmartConnect with API Key
            self.obj = SmartConnect(api_key=self.api_key)
            
            # Generate TOTP using Config secret
            totp = pyotp.TOTP(Config.TOTP_SECRET).now()
            
            # Generate Session using PIN (as defined in Config)
            session = self.obj.generateSession(
                self.client_code, 
                Config.PIN, 
                totp
            )
            
            if session.get("status") == False:
                raise Exception(session.get("message", "Login failed"))
                
            self.jwt_token = session["data"]["jwtToken"]
            self.feed_token = self.obj.getfeedToken()
            
            self.connected = True
            self.logger.info("[ANGEL] LOGIN SUCCESS")
            
        except Exception as e:
            self.connected = False
            self.logger.error(f"[ANGEL] LOGIN ERROR: {str(e)}")

    def is_connected(self):
        return self.connected