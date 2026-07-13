 from pathlib import Path


class CreatorBase:

    def __init__(self):

        self.root = Path(__file__).resolve().parents[3]

    def create_folder(self, folder):

        folder.mkdir(parents=True, exist_ok=True)

    def create_file(self, file):

        if not file.exists():

            file.touch()

            print(f"[OK] {file.relative_to(self.root)}")