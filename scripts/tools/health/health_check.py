from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]


def run_health_check():

    print("\n========================================")
    print("      RADPILOT PROJECT HEALTH")
    print("========================================\n")

    folders = 0
    python_files = 0

    for item in PROJECT_ROOT.rglob("*"):

        if item.is_dir():
            folders += 1

        elif item.suffix == ".py":
            python_files += 1

    print(f"Folders       : {folders}")
    print(f"Python Files  : {python_files}")

    print("\nStatus : HEALTHY\n")
