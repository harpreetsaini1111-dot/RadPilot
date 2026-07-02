# =========================================================
# BROKER FACTORY
# broker/broker_factory.py
# =========================================================

from broker.angel_live import AngelLiveBroker
from broker.websocket_manager import WebSocketManager


def create_broker():

    broker = AngelLiveBroker()

    return broker


def create_websocket(
    broker,
    tokens
):

    return WebSocketManager(

        broker,

        tokens

    )