class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def display(self):
        print(f"Name: {self.name} | Phone: {self.phone} | Email: {self.email}")


contacts = []


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    contacts.append(Contact(name, phone, email))
    print("Contact added successfully!")


def view_contacts():
    if not contacts:
        print("No contacts saved yet.")
        return
    for c in contacts:
        c.display()


def search_contact():
    name = input("Enter name to search: ")
    for c in contacts:
        if c.name.lower() == name.lower():
            c.display()
            return
    print("Contact not found.")


def delete_contact():
    name = input("Enter name to delete: ")
    for c in contacts:
        if c.name.lower() == name.lower():
            contacts.remove(c)
            print("Contact deleted successfully.")
            return
    print("Contact not found.")


def main():
    while True:
        print("\n--- Contact Book Manager ---")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
