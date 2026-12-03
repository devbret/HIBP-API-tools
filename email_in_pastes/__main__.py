from hibp import get_api_key, get_input

from .checker import check_email_in_pastes

if __name__ == "__main__":
    email = get_input("HIBP_EMAIL", "Enter your email address to check for pastes: ")
    api_key = get_api_key(prompt=True)
    check_email_in_pastes(email, api_key)
