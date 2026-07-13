from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]


class PageGenerator:

    def create(self, name):

        folder = ROOT / "app" / "ui" / "pages" / name.lower()

        folder.mkdir(parents=True, exist_ok=True)

        files = [
            "__init__.py",
            f"{name.lower()}_page.py",
            f"{name.lower()}_controller.py",
            f"{name.lower()}_service.py",
            f"{name.lower()}_model.py",
            f"{name.lower()}_widgets.py",
            f"{name.lower()}_constants.py",
            f"{name.lower()}_styles.py",
            "README.md",
        ]

        for file in files:

            path = folder / file

            if not path.exists():

                path.touch()

                print(f"[OK] {path.relative_to(ROOT)}")

        print()
        print(f"Page '{name}' created successfully.")