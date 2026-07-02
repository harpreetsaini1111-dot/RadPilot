# =========================================================
# EXIT MANAGER
# broker/exit_manager.py
# =========================================================

import time

class ExitManager:

    def __init__(

        self,

        broker,

        contract
    ):

        self.broker = broker

        self.contract = contract

    # =====================================================
    # MARKET EXIT
    # =====================================================

    def market_exit(

        self,

        position,

        qty
    ):

        try:

            if position == "LONG":

                transaction = "SELL"

            elif position == "SHORT":

                transaction = "BUY"

            else:

                return {

                    "success": False,

                    "message":
                    "NO POSITION"
                }

            orderparams = {

                "variety":
                "NORMAL",

                "tradingsymbol":
                self.contract["symbol"],

                "symboltoken":
                self.contract["token"],

                "transactiontype":
                transaction,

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

            return {

                "success": True,

                "timestamp":
                time.strftime(
                    "%H:%M:%S"
                ),

                "response":
                response
            }

        except Exception as e:

            return {

                "success": False,

                "message":
                str(e)
            }

    # =====================================================
    # LONG EXIT
    # =====================================================

    def exit_long(

        self,

        qty
    ):

        return self.market_exit(

            "LONG",

            qty
        )

    # =====================================================
    # SHORT EXIT
    # =====================================================

    def exit_short(

        self,

        qty
    ):

        return self.market_exit(

            "SHORT",

            qty
        )

    # =====================================================
    # FORCE EXIT ENGINE STATE
    # =====================================================

    def force_flatten(

        self,

        engine_state
    ):

        try:

            position = engine_state.get(

                "position",

                "NONE"
            )

            qty = engine_state.get(

                "broker_qty",

                0
            )

            if position == "NONE":

                return {

                    "success": False,

                    "message":
                    "NO ACTIVE POSITION"
                }

            result = self.market_exit(

                position,

                qty
            )

            if result["success"]:

                engine_state["position"] = (
                    "NONE"
                )

                engine_state["entry_price"] = 0

                engine_state["live_pnl"] = 0

                engine_state["signal"] = (
                    "HOLD"
                )

                engine_state["broker_qty"] = 0

            return result

        except Exception as e:

            return {

                "success": False,

                "message":
                str(e)
            }