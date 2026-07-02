# broker/paper_broker.py
from config import Config

class PaperBroker:
    def __init__(self):
        self.state_file = Config.STATE_FILE
        
    def place_order(self, order_details):
        return {"success": True, "order_id": "paper_mock_id"}

    def get_balance(self):
        return 100000.0

    def order_book(self):
        return []

    def positions(self):
        return []
        
    def buy(self, symbol, token, qty):
        return {"success": True, "order_id": "paper_buy_id"}
        
    def sell(self, symbol, token, qty):
        return {"success": True, "order_id": "paper_sell_id"}