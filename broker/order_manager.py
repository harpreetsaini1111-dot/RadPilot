# =========================================================
# ORDER MANAGER
# broker/order_manager.py
# =========================================================

import time
import uuid

class OrderManager:

    def __init__(

        self,

        broker,

        contract
    ):

        self.broker = broker

        self.contract = contract

    # =====================================================
    # BUY ORDER
    # =====================================================

    def place_buy(

        self,

        qty
    ):

        try:

            orderparams = {

                "variety": "NORMAL",

                "tradingsymbol":
                self.contract["symbol"],

                "symboltoken":
                self.contract["token"],

                "transactiontype":
                "BUY",

                "exchange":
                self.contract["exchange"],

                "ordertype":
                "MARKET",

                "producttype":
                "INTRADAY",

                "duration":
                "DAY",

                "price":
                "0",

                "quantity":
                str(qty)
            }

            response = (

                self.broker.place_order(
                    orderparams
                )
            )

            return self.parse_response(
                response
            )

        except Exception as e:

            return {

                "success": False,

                "message": str(e)
            }

    # =====================================================
    # SELL ORDER
    # =====================================================

    def place_sell(

        self,

        qty
    ):

        try:

            orderparams = {

                "variety": "NORMAL",

                "tradingsymbol":
                self.contract["symbol"],

                "symboltoken":
                self.contract["token"],

                "transactiontype":
                "SELL",

                "exchange":
                self.contract["exchange"],

                "ordertype":
                "MARKET",

                "producttype":
                "INTRADAY",

                "duration":
                "DAY",

                "price":
                "0",

                "quantity":
                str(qty)
            }

            response = (

                self.broker.place_order(
                    orderparams
                )
            )

            return self.parse_response(
                response
            )

        except Exception as e:

            return {

                "success": False,

                "message": str(e)
            }

    # =====================================================
    # CANCEL ORDER
    # =====================================================

    def cancel_order(

        self,

        order_id
    ):

        try:

            response = (

                self.broker.cancel_order(
                    order_id
                )
            )

            return {

                "success": True,

                "response": response
            }

        except Exception as e:

            return {

                "success": False,

                "message": str(e)
            }

    # =====================================================
    # ORDER STATUS
    # =====================================================

    def get_order_status(

        self,

        order_id
    ):

        try:

            orderbook = (

                self.broker.order_book()
            )

            for order in orderbook:

                if str(

                    order.get(
                        "orderid"
                    )

                ) == str(order_id):

                    return order

            return None

        except Exception as e:

            print(
                f"STATUS ERROR : {e}"
            )

            return None

    # =====================================================
    # PARSE RESPONSE
    # =====================================================

    def parse_response(

        self,

        response
    ):

        try:

            order_id = None

            if isinstance(
                response,
                dict
            ):

                order_id = (

                    response.get(
                        "orderid"
                    )
                )

            if not order_id:

                order_id = str(
                    uuid.uuid4()
                )

            return {

                "success": True,

                "order_id": order_id,

                "timestamp":
                time.strftime(
                    "%H:%M:%S"
                ),

                "raw":
                response
            }

        except Exception as e:

            return {

                "success": False,

                "message": str(e)
            }

    # =====================================================
    # LONG ENTRY
    # =====================================================

    def long_entry(

        self,

        qty
    ):

        return self.place_buy(
            qty
        )

    # =====================================================
    # SHORT ENTRY
    # =====================================================

    def short_entry(

        self,

        qty
    ):

        return self.place_sell(
            qty
        )