"""
RadPilot Project Inspector
"""

from pathlib import Path


class Inspector:

    def __init__(self):

        self.root = Path(__file__).resolve().parents[3]

    def run(self):

        print("=" * 60)
        print("RADPILOT PROJECT INSPECTOR")
        print("=" * 60)

        folders = 0
        files = 0
        pyfiles = 0

        for item in self.root.rglob("*"):

            if item.is_dir():
                folders += 1

            elif item.is_file():

                files += 1

                if item.suffix == ".py":
                    pyfiles += 1

        print()

        print(f"Folders      : {folders}")
        print(f"Files        : {files}")
        print(f"Python Files : {pyfiles}")

        print()
        print("Inspection Complete.")


def run():

    Inspector().run()


if __name__ == "__main__":

    run()
