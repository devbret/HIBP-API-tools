import requests

from .hashing import hash_password

def check_password(password):
    sha1password = hash_password(password)
    prefix, suffix = sha1password[:5], sha1password[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url, headers={"Add-Padding": "true"}, timeout=20)

    if response.status_code != 200:
        print(f"Error fetching data from HIBP API (HTTP {response.status_code}).")
        return

    for line in response.text.splitlines():
        h, _, count = line.partition(":")
        if h == suffix and int(count) > 0:
            print(f"Password has been breached! It has appeared in {count} breaches.")
            return

    print("Your password has not appeared in any breach.")
