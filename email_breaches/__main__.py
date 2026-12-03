from hibp import get_api_key, get_input

from .checker import check_email

if __name__ == "__main__":
    email = get_input("HIBP_EMAIL", "Enter your email address to check for breaches: ")
    api_key = get_api_key(prompt=True)
    check_email(email, api_key)
