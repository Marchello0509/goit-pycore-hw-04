def add_contact(contacts: dict[str, str], *args) -> str:
    try:
        name, number_phone = args

        contacts[name] = number_phone
        return "Contact added."
    except ValueError:
        return "Invalid arguments. Usage: add <name> <phone>"

def show_all(contacts: dict[str, str]) -> str:
    if not contacts == {}:
        return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())
    else:
        return "No contacts."

def change_contact(contacts: dict[str, str], *args) -> str:
    try:
        name, number_phone = args

        if name in contacts:
            contacts[name] = number_phone
            return "Contact updated."
        else:
            return "This contact does not exist"
    except ValueError:
        return "Invalid arguments. Usage: change <name> <phone>"

def show_phone(contacts: dict[str, str], *args) -> str:
    try:
        (search_name,) = args

        if search_name in contacts:
            return f"{search_name}: {contacts[search_name]}"
        else:
            return "Contact not found."
            
    except ValueError:
        return "Invalid arguments. Usage: phone <name>"