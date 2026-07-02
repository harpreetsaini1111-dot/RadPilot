from banner import show_banner
from menu import show_menu
from module import create_module
from health.health_check import run_health_check


def main():

    while True:

        show_banner()

        show_menu()

        choice = input("Select Option : ")

        if choice == "2":

            create_module()

            input("Press Enter...")

        elif choice == "6":

            run_health_check()

            input("Press Enter...")

        elif choice == "7":

            break

        else:

            print("\nFeature Coming Soon...\n")

            input("Press Enter...")


if __name__ == "__main__":

    main()
