
from getpass import getpass

from app.admin_manager import create_admin


def setup_admin():

    print("\n===== ADMIN ACCOUNT SETUP =====")

    username = input("Enter admin username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return

    password = getpass("Enter admin password: ")
    confirm_password = getpass("Confirm admin password: ")

    if len(password) < 12:
        print("Password must contain at least 12 characters.")
        return

    if password != confirm_password:
        print("Passwords do not match.")
        return

    created = create_admin(username, password)

    if created:
        print("\nAdmin account created successfully!")
    else:
        print("\nCould not create admin account.")
        print("The username may already exist.")


if __name__ == "__main__":
    setup_admin()
