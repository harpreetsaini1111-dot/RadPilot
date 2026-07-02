import json
from pathlib import Path

MANIFEST_FILE = Path(__file__).resolve().parents[2] / "manifest.json"


def load_manifest():

    if not MANIFEST_FILE.exists():
        return {}

    with open(MANIFEST_FILE, "r", encoding="utf-8") as file:
        return json.load(file)
