from collections import defaultdict
from tabulate import tabulate

SENTINEL = object()

class ContactBook:
    def __init__(self):
        self.contacts = defaultdict(dict)

    def add_contact(self, name: str, phone: str, email: str = None):
        """
        Adds new contact to contacts.
        
        :param name: Name of new contact.
        :param phone: Phone of new contact.
        :param email: Email of new contact.
        """
        if name in self.contacts:
            print("Contact already exists!")
            return
        
        self.contacts[name] = {}
        self.contacts[name]['phone'] = phone
        self.contacts[name]['email'] = email

    def view_contacts(self):
        """
        Shows contacts in a table.
        """
        if not self.contacts:
            print("No contacts found.")
            return
        
        table = []
        for name, info in self.contacts.items():
            table.append([
                name,
                info['phone'] if info['phone'] is not None else '-',
                info['email'] if info['email'] is not None else '-'
            ])

        print(tabulate(
            table,
            headers=["Name", "Phone", "Email"],
            tablefmt="fancy_grid"
        ))

    def delete_contact(self, name: str):
        """
        Deletes the contact with given name from contacts.
        
        :param name: Name of the contact to be deleted
        """
        if name in self.contacts:
            del self.contacts[name]
            print("Contact deleted.")
        else:
            print("Contact not found.")

    def update_contact(self, name: str, phone=SENTINEL, email=SENTINEL):
        """
        Edits the contact with given name from conticts
        
        :param name: Name of the contact to be edited
        :param phone: New phone
        :param email: New email
        """
        if name not in self.contacts:
            print("\nContact not found.")
            return

        if phone is not SENTINEL:
            self.contacts[name]['phone'] = phone

        if email is not SENTINEL:
            self.contacts[name]['email'] = email

        print("\nContact updated.")


if __name__ == '__main__':
    book = ContactBook()

    while True:
        print("\n\n1. Add Contact")
        print("2. Edit Contact")
        print("3. View Contacts")
        print("4. Delete Contact")
        print("5. Exit")

        user_option = input("\nPlease enter your option: ")

        if user_option == '5':
            break
        
        elif user_option == '1':
            name = input("\nEnter contact name: ")
            phone = input("Enter contact phone: ")
            email = input("Enter contact email: ")

            book.add_contact(name, phone, email)

        elif user_option == '2':
            name = input("\nEnter contact name: ")

            phone_input = input("Enter contact phone (Enter to keep, '-' to clear): ")
            email_input = input("Enter contact email (Enter to keep, '-' to clear): ")

            phone = (
                SENTINEL if phone_input == ""
                else None if phone_input == "-"
                else phone_input
            )

            email = (
                SENTINEL if email_input == ""
                else None if email_input == "-"
                else email_input
            )

            book.update_contact(name, phone, email)

        elif user_option == '3':
            print("\n\nList of contacts:")
            book.view_contacts()

        elif user_option == '4':
            name = input("\nEnter contact name: ")
            
            book.delete_contact(name)