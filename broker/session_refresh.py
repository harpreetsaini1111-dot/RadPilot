# =========================================================
# SESSION REFRESH
# broker/session_refresh.py
# =========================================================

import time

class SessionRefresh:

    def __init__(

        self,

        broker,

        login_callback
    ):

        self.broker = broker

        self.login_callback = (
            login_callback
        )

        self.last_login = None

        self.session_active = False

    # =====================================================
    # VALIDATE
    # =====================================================

    def validate_session(self):

        try:

            profile = (

                self.broker.getProfile()
            )

            return profile is not None

        except:

            return False

    # =====================================================
    # REFRESH
    # =====================================================

    def refresh(self):

        if self.validate_session():

            self.session_active = True

            return True

        return self.relogin()

    # =====================================================
    # RELOGIN
    # =====================================================

    def relogin(self):

        try:

            self.login_callback()

            self.last_login = (

                time.strftime(
                    "%H:%M:%S"
                )
            )

            self.session_active = True

            return True

        except Exception as e:

            print(
                f"RELOGIN ERROR : {e}"
            )

            self.session_active = False

            return False

    # =====================================================
    # STATUS
    # =====================================================

    def status(self):

        return {

            "session_active":
            self.session_active,

            "last_login":
            self.last_login
        }