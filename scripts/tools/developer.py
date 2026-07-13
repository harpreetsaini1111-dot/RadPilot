from banner import show_banner
from creators.creator_registry import CREATORS
from health.health_check import run_health_check
from inspector.inspector import run as run_inspector
from menu import show_menu
from module import create_module


def main():

    while True:

        show_banner()

        show_menu()

        choice = input("Select Option : ")

        if choice == "1":
            name = input("Feature Name : ")
            CREATORS["feature"].create(name)
            input("Press Enter...")

        elif choice == "2":

            create_module()

            input("Press Enter...")

        elif choice == "6":

            run_health_check()

            input("Press Enter...")

        elif choice == "7":

            break

        elif choice == "8":

            run_inspector()

            input("Press Enter...")

        else:

            print("\nFeature Coming Soon...\n")

            input("Press Enter...")


if __name__ == "__main__":

    main()
