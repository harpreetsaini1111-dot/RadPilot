# =========================================================
# BROKER ADAPTER
# broker/broker_adapter.py
# =========================================================

import logging


class BrokerAdapter:

    def __init__(self, broker):

        self.broker = broker

    # =====================================================
    # CONNECTION
    # =====================================================

    def is_connected(self):

        return self.broker.is_connected()

    # =====================================================
    # BUY
    # =====================================================

    def buy(

        self,

        symbol,

        token,

        qty,

        exchange="NFO",

        order_type="MARKET",

        product="INTRADAY",

        price=0

    ):

        return self.place_order(

            side="BUY",

            symbol=symbol,

            token=token,

            qty=qty,

            exchange=exchange,

            order_type=order_type,

            product=product,

            price=price

        )

    # =====================================================
    # SELL
    # =====================================================

    def sell(

        self,

        symbol,

        token,

        qty,

        exchange="NFO",

        order_type="MARKET",

        product="INTRADAY",

        price=0

    ):

        return self.place_order(

            side="SELL",

            symbol=symbol,

            token=token,

            qty=qty,

            exchange=exchange,

            order_type=order_type,

            product=product,

            price=price

        )

    # =====================================================
    # PLACE ORDER
    # =====================================================

    def place_order(

        self,

        side,

        symbol,

        token,

        qty,

        exchange,

        order_type,

        product,

        price

    ):

        try:

            response = self.broker.place_order(

                symbol=symbol,

                token=token,

                transaction_type=side,

                quantity=qty,

                exchange=exchange,

                order_type=order_type,

                product_type=product,

                price=price

            )

            return {

                "success": True,

                "order_id": response,

                "response": response

            }

        except Exception as e:

            logging.exception(e)

            return {

                "success": False,

                "reason": str(e)

            }

    # =====================================================
    # CANCEL
    # =====================================================

    def cancel(

        self,

        order_id

    ):

        try:

            return self.broker.cancel_order(

                order_id

            )

        except Exception as e:

            logging.exception(e)

            return None

    # =====================================================
    # MODIFY
    # =====================================================

    def modify(

        self,

        **kwargs

    ):

        try:

            return self.broker.modify_order(

                **kwargs

            )

        except Exception as e:

            logging.exception(e)

            return None

    # =====================================================
    # POSITIONS
    # =====================================================

    def positions(self):

        try:

            return self.broker.positions()

        except Exception:

            return []

    # =====================================================
    # HOLDINGS
    # =====================================================

    def holdings(self):

        try:

            return self.broker.holdings()

        except Exception:

            return []

    # =====================================================
    # ORDER BOOK
    # =====================================================

    def order_book(self):

        try:

            return self.broker.order_book()

        except Exception:

            return []

    # =====================================================
    # MARGIN
    # =====================================================

    def margin(self):

        try:

            return self.broker.margin()

        except Exception:

            return {}

    # =====================================================
    # FUNDS
    # =====================================================

    def funds(self):

        try:

            return self.broker.funds()

        except Exception:

            return {}

    # =====================================================
    # LOGOUT
    # =====================================================

    def logout(self):

        try:

            self.broker.logout()

        except Exception:

            pass