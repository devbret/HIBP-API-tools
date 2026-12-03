import re

from hibp import get_setting

def collect_emails(cli_emails):
    if cli_emails:
        emails = cli_emails
    else:
        emails = re.split(r"[\s,]+", get_setting("HIBP_EMAILS") or "")

    return list(dict.fromkeys(e for e in emails if e))
