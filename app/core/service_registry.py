"""
RadPilot Service Registry
"""

from typing import Any


class ServiceRegistry:

    def __init__(self):

        self._services = {}

    # ------------------------------------

    def register(self, name: str, service: Any):

        if name in self._services:
            raise ValueError(f"Service '{name}' already registered.")

        self._services[name] = service

    # ------------------------------------

    def get(self, name: str):

        if name not in self._services:
            raise KeyError(f"Service '{name}' not found.")

        return self._services[name]

    # ------------------------------------

    def exists(self, name: str):

        return name in self._services

    # ------------------------------------

    def remove(self, name: str):

        if name in self._services:
            del self._services[name]

    # ------------------------------------

    def clear(self):

        self._services.clear()

    # ------------------------------------

    def count(self):

        return len(self._services)

    # ------------------------------------

    def names(self):

        return sorted(self._services.keys())

    # ------------------------------------

    def all(self):

        return self._services.copy()
