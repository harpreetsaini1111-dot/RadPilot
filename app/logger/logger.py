"""
=========================================================================
Project     : RadPilot
File        : logger.py
Module      : Logger
Purpose     : Central Logging System

Author      : Dr. Harpreet Singh Saini
Version     : 0.1.0
=========================================================================
"""

from pathlib import Path
from datetime import datetime


class Logger:
    """
    Central Logger for RadPilot.
    """

    def __init__(self, log_folder="logs"):

        self.log_folder = Path(log_folder)
        self.log_folder.mkdir(exist_ok=True)

        self.log_file = self.log_folder / "radpilot.log"

    # ---------------------------------------------------------

    def _write(self, level: str, message: str):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        line = f"[{timestamp}] [{level}] {message}\n"

        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(line)

        print(line.strip())

    # ---------------------------------------------------------

    def info(self, message: str):

        self._write("INFO", message)

    # ---------------------------------------------------------

    def warning(self, message: str):

        self._write("WARNING", message)

    # ---------------------------------------------------------

    def error(self, message: str):

        self._write("ERROR", message)

    # ---------------------------------------------------------

    def debug(self, message: str):

        self._write("DEBUG", message)