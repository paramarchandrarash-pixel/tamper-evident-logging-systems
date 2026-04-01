from logger_system import add_log, view_logs, verify_logs


def menu():
    while True:
        print("=== Tamper Evident Logging System ===")
        print("1. Add Log")
        print("2. View Logs")
        print("3. Verify Logs")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            event_type = input("Enter event type: ")
            description = input("Enter description: ")
            add_log(event_type, description)

        elif choice == "2":
            view_logs()

        elif choice == "3":
            verify_logs()

        elif choice == "4":
            print("Exiting system.")
            break

        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    menu()