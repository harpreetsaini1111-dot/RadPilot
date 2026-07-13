from pathlib import Path


class ModuleGenerator:

    def __init__(self):

        self.root = Path(__file__).resolve().parents[3]

    def create(self, name):

        module = self.root / "app" / "modules" / name.lower()

        module.mkdir(parents=True, exist_ok=True)

        files = [
            "__init__.py",
            f"{name.lower()}.py",
            "manager.py",
            "service.py",
            "ui.py",
            "models.py",
            "constants.py",
            "README.md",
        ]

        for file in files:

            path = module / file

            if not path.exists():

                path.touch()

        print()
        print("Module Created")
        print(module)
