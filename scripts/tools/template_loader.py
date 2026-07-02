from pathlib import Path

TEMPLATE_FOLDER = Path(__file__).parent / "templates"


def load_template(filename: str) -> str:

    template = TEMPLATE_FOLDER / filename

    return template.read_text(encoding="utf-8")
