from pathlib import Path


def create_module():

    print()
    name = input("Module Name : ").strip()

    if not name:
        print("\nInvalid module name.\n")
        return

    root = Path("../../app/modules") / name.lower()

    root.mkdir(parents=True, exist_ok=True)

    files = [
        "__init__.py",
        f"{name.lower()}.py",
        f"{name.lower()}_manager.py",
        f"{name.lower()}_models.py",
        f"{name.lower()}_constants.py",
        "README.md",
    ]

    for file in files:

        path = root / file

        if not path.exists():
            path.write_text("", encoding="utf-8")

    print(f"\nModule '{name}' created successfully.\n")
