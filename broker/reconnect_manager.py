# =========================================================
# RECONNECT MANAGER
# brokers/reconnect_manager.py
# =========================================================

import time

# =========================================================
# RECONNECT MANAGER
# =========================================================

class ReconnectManager:

    def __init__(

        self,

        max_retries=10,

        retry_delay=5
    ):

        self.max_retries = max_retries

        self.retry_delay = retry_delay

        self.retry_count = 0

    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        self.retry_count = 0

    # =====================================================
    # CAN RETRY
    # =====================================================

    def can_retry(self):

        return (

            self.retry_count
            < self.max_retries
        )

    # =====================================================
    # WAIT
    # =====================================================

    def wait(self):

        print(

            f"RECONNECT WAIT : "
            f"{self.retry_delay}s"
        )

        time.sleep(
            self.retry_delay
        )

    # =====================================================
    # RETRY
    # =====================================================

    def retry(

        self,

        reconnect_function
    ):

        while self.can_retry():

            try:

                print(

                    f"RECONNECT ATTEMPT : "
                    f"{self.retry_count + 1}"
                )

                reconnect_function()

                print(
                    "RECONNECTED"
                )

                self.reset()

                return True

            except Exception as e:

                self.retry_count += 1

                print(

                    f"RECONNECT ERROR : "
                    f"{e}"
                )

                self.wait()

        print(
            "MAX RETRIES EXCEEDED"
        )

        return False