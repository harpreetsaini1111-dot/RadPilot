"""
RadPilot Configuration Manager

Single source of truth for all application settings.

Author: Dr. Harpreet Singh Saini
Project: RadPilot
Version: 0.1
"""

from pathlib import Path
import json
from typing import Any


class ConfigManager:
    """
    Central configuration manager.

    Loads, saves and provides access to all configuration
    used throughout RadPilot.

    Example:

        config = ConfigManager()

        config.load()

        word_path = config.get("paths.word")

        config.set("paths.report_folder", "D:/Reports")

        config.save()
    """

    def __init__(self, config_folder: str = "config"):

        self.config_folder = Path(config_folder)

        self.config_data = {}

        self.config_files = [
            "config.json",
            "paths.json",
            "platforms.json",
            "templates.json",
            "workflow.json",
            "automation.json",
            "speech.json",
            "llm.json",
            "gmail.json",
            "plugins.json",
            "user.json",
        ]

    # --------------------------------------------------

    def load(self):

        """
        Load every configuration file.
        """

        self.config_data = {}

        for file_name in self.config_files:

            path = self.config_folder / file_name

            if not path.exists():

                self.config_data[path.stem] = {}

                continue

            try:

                with open(path, "r", encoding="utf-8") as f:

                    self.config_data[path.stem] = json.load(f)

            except Exception:

                self.config_data[path.stem] = {}

    # --------------------------------------------------

    def save(self):

        """
        Save every configuration file.
        """

        self.config_folder.mkdir(exist_ok=True)

        for name, data in self.config_data.items():

            path = self.config_folder / f"{name}.json"

            with open(path, "w", encoding="utf-8") as f:

                json.dump(data, f, indent=4)

    # --------------------------------------------------

    def get(self, key: str, default: Any = None):

        """
        Get value using dotted notation.

        Example

        paths.report_folder

        speech.engine

        llm.provider
        """

        parts = key.split(".")

        if len(parts) < 2:

            return default

        file_name = parts[0]

        value = self.config_data.get(file_name, {})

        for item in parts[1:]:

            if isinstance(value, dict):

                value = value.get(item)

            else:

                return default

            if value is None:

                return default

        return value

    # --------------------------------------------------

    def set(self, key: str, value):

        """
        Set value using dotted notation.
        """

        parts = key.split(".")

        file_name = parts[0]

        if file_name not in self.config_data:

            self.config_data[file_name] = {}

        current = self.config_data[file_name]

        for item in parts[1:-1]:

            if item not in current:

                current[item] = {}

            current = current[item]

        current[parts[-1]] = value

    # --------------------------------------------------

    def reload(self):

        """
        Reload configuration from disk.
        """

        self.load()


config = ConfigManager()