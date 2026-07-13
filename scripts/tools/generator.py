import sys
from pathlib import Path

from generators.registry import COMMANDS

ROOT = Path(__file__).resolve().parents[2]


def show_help():
    print("""
Usage:

generator <command> <Name>

Commands:
""")
    for cmd in COMMANDS:
        print(f"  {cmd}")
    print("\nExamples:\n  generator module Viewer\n  generator page Dashboard")


def main():
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].lower()

    if command not in COMMANDS:
        print(f"Unknown command: {command}")
        return

    if len(sys.argv) < 3:
        print("Name missing.")
        return

    COMMANDS[command].create(sys.argv[2])


if __name__ == "__main__":
    main()
