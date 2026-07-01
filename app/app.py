"""
=========================================================================
Project     : RadPilot
File        : app.py
Module      : Application Entry Point
Purpose     : Starts the RadPilot Application

Author      : Dr. Harpreet Singh Saini
Version     : 0.1.0
=========================================================================
"""

from app.core.kernel import Kernel


class RadPilot:
    """
    Main application class.

    Responsible for:
    - Creating the application kernel
    - Initializing all core services
    - Starting the application
    """

    def __init__(self):
        self.kernel = Kernel()

    def start(self):
        """Start the RadPilot application."""

        print("=" * 60)
        print("           RadPilot v0.1")
        print(" AI Powered Radiology Workflow Platform")
        print("=" * 60)

        self.kernel.initialize()

        print("RadPilot Started Successfully.")


def main():
    """Application entry point."""

    app = RadPilot()
    app.start()


if __name__ == "__main__":
    main()