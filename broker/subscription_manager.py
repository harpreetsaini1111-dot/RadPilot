# =========================================================
# DYNAMIC CONTRACT SUBSCRIPTION MANAGER
# broker/subscription_manager.py
# =========================================================

class SubscriptionManager:

    def __init__(self, websocket):

        self.websocket = websocket

        self.active_symbol = None

        self.active_token = None

    def switch(

        self,

        symbol,

        token
    ):

        try:

            token = str(token)

            if (

                token
                ==
                self.active_token

            ):

                return

            print(

                f"[SUB SWITCH] "

                f"{self.active_symbol}"

                f" -> "

                f"{symbol}"

            )

            try:

                self.websocket.unsubscribe()

            except:

                pass

            self.websocket.token_list = [

                token

            ]

            self.websocket.subscribe()

            self.active_symbol = symbol

            self.active_token = token

        except Exception as e:

            print(
                f"[SUB ERROR] {e}"
            )

    def status(self):

        return {

            "symbol":
            self.active_symbol,

            "token":
            self.active_token
        }