import sys

from hibp import get_api_key

from .emails import collect_emails
from .runner import check_emails

if __name__ == "__main__":
    emails = collect_emails(sys.argv[1:])
    if not emails:
        print("Usage: python -m multiple_emails_in_breaches <email1> <email2> ... (or set HIBP_EMAILS in .env)")
        raise SystemExit(1)

    api_key = get_api_key()
    if not api_key:
        print("Error: set the HIBP_API_KEY environment variable.", file=sys.stderr)
        raise SystemExit(2)

    check_emails(emails, api_key)
