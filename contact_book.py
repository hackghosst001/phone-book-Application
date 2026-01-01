
# Command-Line Contact Book Application 


FILE_NAME = "contacts.txt"  # File to store contacts

# Display menu options
def show_menu():
    print("\n------ Contact Book ------")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Phone Number")
    print("5. Delete Contact")
    print("6. Exit")

# validation functions for phone and email
def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10 and phone[0] in ['6', '7', '8', '9']


def validate_email(email):
    return email.endswith(".com")

# Add a new contact
def add_contact():
    name = input("Enter Name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    # Primary phone
    while True:
        phone1 = input("Enter Primary Phone Number: ").strip()
        if validate_phone(phone1):
            break
        print("Invalid phone number! Must be 10 digits and start with 6–9.")

    # Secondary phone (optional)
    phone2 = input("Enter Secondary Phone Number (optional): ").strip()
    if phone2 and not validate_phone(phone2):
        print("Invalid secondary phone. Saved as NA.")
        phone2 = "NA"
    elif not phone2:
        phone2 = "NA"

    # Tertiary phone (optional)
    phone3 = input("Enter Third Phone Number (optional): ").strip()
    if phone3 and not validate_phone(phone3):
        print("Invalid third phone. Saved as NA.")
        phone3 = "NA"
    elif not phone3:
        phone3 = "NA"

    # Email
    while True:
        email = input("Enter Email: ").strip()
        if validate_email(email):
            break
        print("Invalid email! Must end with .com")

    with open(FILE_NAME, "a") as file:
        file.write(f"{name}|{phone1}|{phone2}|{phone3}|{email}\n")

    print("Contact added successfully!")

# View all contacts
def view_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

        if not contacts:
            print("No contacts found.")
            return

        print("\n--- All Contacts ---")
        for c in contacts:
            name, p1, p2, p3, email = c.strip().split("|")
            print("-" * 30)
            print(f"Name  : {name}")
            print(f"Phone : {p1}")
            if p2 != "NA":
                print(f"Phone2: {p2}")
            if p3 != "NA":
                print(f"Phone3: {p3}")
            print(f"Email : {email}")

    except FileNotFoundError:
        print("Contacts file not found.")

# Search for a contact by name
def search_contact():
    keyword = input("Enter name to search: ").strip().lower()
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for c in file:
                name, p1, p2, p3, email = c.strip().split("|")
                if keyword in name.lower():
                    print("\nContact Found")
                    print("-" * 30)
                    print(f"Name  : {name}")
                    print(f"Phone : {p1}")
                    if p2 != "NA":
                        print(f"Phone2: {p2}")
                    if p3 != "NA":
                        print(f"Phone3: {p3}")
                    print(f"Email : {email}")
                    found = True

        if not found:
            print("Contact not found.")

    except FileNotFoundError:
        print("Contacts file not found.")

# Update a contact's primary phone number
def update_phone():
    name_to_update = input("Enter name to update phone: ").strip().lower()
    updated = False
    new_contacts = []

    try:
        with open(FILE_NAME, "r") as file:
            for c in file:
                name, p1, p2, p3, email = c.strip().split("|")
                if name.lower() == name_to_update:
                    while True:
                        new_phone = input("Enter new primary phone number: ").strip()
                        if validate_phone(new_phone):
                            break
                        print("Invalid phone number!")

                    new_contacts.append(f"{name}|{new_phone}|{p2}|{p3}|{email}\n")
                    updated = True
                else:
                    new_contacts.append(c)

        with open(FILE_NAME, "w") as file:
            file.writelines(new_contacts)

        if updated:
            print("Phone number updated successfully!")
        else:
            print("Contact not found.")

    except FileNotFoundError:
        print("Contacts file not found.")

# Delete a contact by name
def delete_contact():
    name_to_delete = input("Enter name to delete: ").strip().lower()
    deleted = False
    remaining_contacts = []

    try:
        with open(FILE_NAME, "r") as file:
            for c in file:
                name = c.split("|")[0]
                if name.lower() != name_to_delete:
                    remaining_contacts.append(c)
                else:
                    deleted = True

        with open(FILE_NAME, "w") as file:
            file.writelines(remaining_contacts)

        if deleted:
            print("Contact deleted successfully!")
        else:
            print("Contact not found.")

    except FileNotFoundError:
        print("Contacts file not found.")


# Main loop for the application
def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_phone()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
