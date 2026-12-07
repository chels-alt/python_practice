import json
from pathlib import Path

CONTACTS_FILE = Path(__file__).with_name("contacts.json")

print("==============================")
print("        CONTACT BOOK")
print("==============================")
print("Welcome to your Contact Book!")

def save_contacts():
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file)  

def load_contacts():
    try:
        with open(CONTACTS_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        print(
            f"Error: {CONTACTS_FILE.name} contains invalid JSON "
            f"(line {error.lineno}, column {error.colno})."
        )
        raise SystemExit(1)

contacts = load_contacts() 

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Update Contact")
    print("6. Exit") 

    choice = input("Enter your choice: ")

    if choice == "6":
        print("Goodbye!")
        break

    elif choice == "1":
        name = input("Enter contact name: ").strip()
        if not name:
            print("Contact name cannot be empty.")
            continue

        if any(
            contact["name"].strip().casefold() == name.casefold()
            for contact in contacts
        ):
            print("A contact with that name already exists.")
            continue

        phone = input("Enter phone number: ")
        contacts.append({"name": name, "phone": phone})
        save_contacts()
        print("Contact added successfully!")

    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts found!")
        else:    
            for contact in contacts:
                print(contact["name"], "-", contact["phone"])

    elif choice == "3":
        search_name = input("Enter the name to search: ").strip()
        found = False

        for contact in contacts:
            if contact["name"].strip().casefold() == search_name.casefold():
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])
                found = True
        
        if not found:
            print("Contact not found!")

    elif choice == "4":
        delete_name = input("Enter the name of the contact to delete: ").strip()
        found = False

        for contact in contacts:
            if contact["name"].strip().casefold() == delete_name.casefold():
                contacts.remove(contact)
                save_contacts()
                print("Contact deleted successfully!")
                found = True
                break

        if not found:
            print("Contact not found!")

    elif choice == "5":
        update_name = input("Enter the name of the contact to update: ").strip()
        found = False

        for contact in contacts:
            if contact["name"].strip().casefold() == update_name.casefold():
                found = True
                break 

        if found:
            new_name = input("Enter the new name: ").strip()
            if not new_name:
                print("Contact name cannot be empty.")
                continue

            if any(
                existing is not contact
                and existing["name"].strip().casefold() == new_name.casefold()
                for existing in contacts
            ):
                print("A contact with that name already exists.")
                continue

            new_phone = input("Enter the new phone number: ")
            
            contact["name"] = new_name
            contact["phone"] = new_phone
            
            save_contacts()
            print("Contact updated successfully!")
        else:
            print("Contact not found!")
        
    else:
        print("Invalid choice! Please select 1, 2, 3, 4, 5, or 6.")
 