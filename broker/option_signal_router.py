# =========================================================
# OPTION SIGNAL ROUTER
# =========================================================

class OptionSignalRouter:

    def route(

        self,

        signal,

        mode="ATM"
    ):

        if signal == "BUY":

            return {

                "option":
                "CE",

                "mode":
                mode
            }

        if signal == "SELL":

            return {

                "option":
                "PE",

                "mode":
                mode
            }

        return None