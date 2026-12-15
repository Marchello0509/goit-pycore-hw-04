from utils import parse_user_input, add_contact, show_all, change_contact, show_phone

def main():
    contacts = {}

    while True:
        command, *args = parse_user_input(input("Enter a command: "))

        match command:
            case "hello":
                print("How can I help you?")
            case "add":
                print(add_contact(contacts, *args))
            case "all":
                print(show_all(contacts))
            case "change":
                print(change_contact(contacts, *args))
            case "phone":
                print(show_phone(contacts, *args))
            case "close" | "exit":
                print("Good bye!")
                break
            case _:
                print("Invalid command.")

if __name__ == "__main__":
    main()