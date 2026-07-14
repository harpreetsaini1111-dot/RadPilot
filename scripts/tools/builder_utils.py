from datetime import datetime
from pathlib import Path

CREATED_FILES = 0
SKIPPED_FILES = 0
CREATED_DIRS = 0
SKIPPED_DIRS = 0


def banner(title: str):
    print("=" * 60)
    print(title)
    print("=" * 60)


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def ensure_dir(path):
    global CREATED_DIRS, SKIPPED_DIRS

    path = Path(path)

    if not path.exists():
        path.mkdir(parents=True, exist_ok=True)
        CREATED_DIRS += 1
        print(f"[NEW DIR ] {path}")
    else:
        SKIPPED_DIRS += 1
        print(f"[OK  DIR ] {path}")


def ensure_file(path, content=""):
    global CREATED_FILES, SKIPPED_FILES

    path = Path(path)

    if path.exists():
        SKIPPED_FILES += 1
        print(f"[OK FILE] {path}")
        return

    ensure_dir(path.parent)

    path.write_text(content, encoding="utf-8")

    CREATED_FILES += 1
    print(f"[NEW FILE] {path}")


def ensure_python(path):
    ensure_file(path, "")


def ensure_json(path):
    ensure_file(path, "{}")


def ensure_md(path):
    ensure_file(path, "# " + Path(path).stem + "\n")


def ensure_package(folder):
    folder = Path(folder)

    ensure_dir(folder)

    init = folder / "__init__.py"

    if not init.exists():
        init.write_text("")
        print(f"[NEW FILE] {init}")
    else:
        print(f"[OK FILE] {init}")


def create_dirs(root, folders):
    root = Path(root)

    for folder in folders:
        ensure_dir(root / folder)


def create_files(root, files):
    root = Path(root)

    for file in files:
        ext = Path(file).suffix.lower()

        full = root / file

        if ext == ".py":
            ensure_python(full)

        elif ext == ".json":
            ensure_json(full)

        elif ext == ".md":
            ensure_md(full)

        else:
            ensure_file(full)


def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def summary():

    print()

    print("=" * 60)
    print("BUILD SUMMARY")
    print("=" * 60)

    print(f"Folders Created : {CREATED_DIRS}")
    print(f"Folders Existing: {SKIPPED_DIRS}")

    print(f"Files Created   : {CREATED_FILES}")
    print(f"Files Existing  : {SKIPPED_FILES}")

    print("=" * 60)


def build(root, folders, files):

    banner("RADPILOT BUILDER")

    create_dirs(root, folders)

    create_files(root, files)

    summary()
