import json
import os
from datetime import datetime
from getpass import getpass


class PasswordManager:
    def __init__(self, filename="passwords.json"):
        self.filename = filename
        self.passwords = self.load_passwords()

    # Load passwords from file
    def load_passwords(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    return json.load(file)
            except (json.JSONDecodeError, FileNotFoundError):
                return {}
        return {}

    # Save passwords to file
    def save_passwords(self):
        with open(self.filename, "w") as file:
            json.dump(self.passwords, file, indent=4)

    # Add new password
    def add_password(self):
        website = input("Enter website/app name: ").strip()

        if website in self.passwords:
            print("Password already exists!")
            return

        username = input("Enter username/email: ")
        password = getpass("Enter password: ")

        self.passwords[website] = {
            "username": username,
            "password": password,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.save_passwords()
        print("Password added successfully.")

    # View all passwords
    def view_passwords(self):
        if not self.passwords:
            print("No passwords stored.")
            return

        print("\nSaved Passwords:")
        print("-" * 50)

        for website, details in self.passwords.items():
            print(f"Website : {website}")
            print(f"Username: {details['username']}")
            print(f"Password: {details['password']}")
            print(f"Created : {details['created']}")
            print("-" * 50)

    # Search password
    def search_password(self):
        website = input("Enter website to search: ")

        if website in self.passwords:
            details = self.passwords[website]
            print("\nPassword Found:")
            print(f"Website : {website}")
            print(f"Username: {details['username']}")
            print(f"Password: {details['password']}")
            print(f"Created : {details['created']}")
        else:
            print("Password not found.")

    # Update password
    def update_password(self):
        website = input("Enter website to update: ")

        if website in self.passwords:
            username = input("Enter new username/email: ")
            password = getpass("Enter new password: ")

            self.passwords[website]["username"] = username
            self.passwords[website]["password"] = password
            self.passwords[website]["updated"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            self.save_passwords()
            print("Password updated successfully.")
        else:
            print("Website not found.")

    # Delete password
    def delete_password(self):
        website = input("Enter website to delete: ")

        if website in self.passwords:
            del self.passwords[website]
            self.save_passwords()
            print("Password deleted successfully.")
        else:
            print("Website not found.")

    # Count passwords
    def count_passwords(self):
        print(f"Total saved passwords: {len(self.passwords)}")


def main():
    manager = PasswordManager()

    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Search Password")
        print("4. Update Password")
        print("5. Delete Password")
        print("6. Count Passwords")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            manager.add_password()

        elif choice == "2":
            manager.view_passwords()

        elif choice == "3":
            manager.search_password()

        elif choice == "4":
            manager.update_password()

        elif choice == "5":
            manager.delete_password()

        elif choice == "6":
            manager.count_passwords()

        elif choice == "7":
            print("Thank you for using Password Manager.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()