from getpass import getpass

from .checker import check_password

if __name__ == "__main__":
    password = getpass("Enter the password to check: ")
    check_password(password)
