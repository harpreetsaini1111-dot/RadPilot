"""
=========================================================================
Project     : RadPilot
File        : kernel.py
Module      : Core
Purpose     : Application Kernel

Author      : Dr. Harpreet Singh Saini
Version     : 0.1.0
=========================================================================
"""

from app.core.service_registry import ServiceRegistry
from app.logger.logger import Logger
from app.settings.config_manager import ConfigManager


class Kernel:
    """
    Core application kernel.

    Responsibilities
    ----------------
    • Start RadPilot
    • Register core services
    • Provide services to modules
    • Shutdown gracefully
    """

    def __init__(self):

        self.registry = ServiceRegistry()

    # --------------------------------------------------------

    def initialize(self):

        print("Initializing Kernel...")

        # Configuration
        config = ConfigManager()
        config.load()

        # Logger
        logger = Logger()

        # Register Services
        self.registry.register("config", config)
        self.registry.register("logger", logger)

        logger.info("Kernel initialized.")

        print("Kernel initialized.")

        print()
        print("Registered Services")
        for name in self.registry.names():
            print(f"  ✓ {name}")
        print()
        print(f"Total Services : {self.registry.count()}")
        print()

        print("Kernel Ready.")

    # --------------------------------------------------------

    def get_service(self, name):

        return self.registry.get(name)

    # --------------------------------------------------------

    def shutdown(self):

        logger = self.registry.get("logger")

        if logger:

            logger.info("RadPilot Closed.")

        print("Shutdown Complete.")
