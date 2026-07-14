import sys

from builders.measurement_builder import run as measurement_builder

BUILDERS = {
    "measurements": measurement_builder,
}


def banner():
    print("=" * 60)
    print("RADPILOT PROJECT BUILDER")
    print("=" * 60)


def menu():

    while True:

        banner()

        print("1. Build Measurements")
        print("2. Build Everything")
        print("0. Exit")
        print()

        choice = input("Select : ").strip()

        if choice == "1":
            measurement_builder()
            input("\nPress ENTER...")
            continue

        elif choice == "2":
            build_all()
            input("\nPress ENTER...")
            continue

        elif choice == "0":
            return

        else:
            print("Invalid Option")
            input("\nPress ENTER...")


def build_all():

    print()
    print("Building RadPilot...")
    print()

    for name, builder in BUILDERS.items():

        print(f"----- {name.upper()} -----")

        try:
            builder()

        except Exception as ex:
            print(ex)

        print()


def main():

    if len(sys.argv) == 1:
        menu()
        return

    command = sys.argv[1].lower()

    if command == "all":
        build_all()
        return

    if command in BUILDERS:

        BUILDERS[command]()
        return

    print(f"Unknown Builder : {command}")


if __name__ == "__main__":
    main()
