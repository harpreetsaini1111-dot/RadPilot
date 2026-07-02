"""
=========================================================================
RadPilot
Module : Configuration Manager
Version: 0.1.0
Feature: RP-002
=========================================================================
"""

import json
from pathlib import Path


class ConfigManager:
    """Loads and saves application configuration."""

    def __init__(self):

        self.config_folder = Path("config")
        self.config_file = self.config_folder / "settings.json"

        self.default_config = {
            "application": "RadPilot",
            "version": "0.1.0",
            "theme": "dark",
            "autosave": True,
            "language": "en",
        }

    def load(self):

        if not self.config_file.exists():
            self.save(self.default_config)

        with open(self.config_file, "r", encoding="utf-8") as file:
            return json.load(file)

    def save(self, config):

        self.config_folder.mkdir(exist_ok=True)

        with open(self.config_file, "w", encoding="utf-8") as file:
            json.dump(config, file, indent=4)
