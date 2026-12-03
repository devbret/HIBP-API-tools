import sys

from hibp import get_input

from .checker import check_breaches

if __name__ == "__main__":
    domain = get_input("HIBP_DOMAIN", "Enter the domain to check for breaches: ")
    if not domain:
        print("Error: no domain provided.", file=sys.stderr)
        raise SystemExit(1)
    check_breaches(domain)
