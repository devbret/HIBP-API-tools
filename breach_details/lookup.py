import sys
from urllib.parse import quote

from hibp import error_message, hibp_get

from .formatting import format_breach

def get_breach_details(breach_name):
    resp = hibp_get(f"/breach/{quote(breach_name, safe='')}", user_agent="BreachDetailsTool")
    if resp.status_code == 200:
        breach = resp.json()
        print(f"Details for {breach_name}:")
        for label, value in format_breach(breach):
            print(f"- {label}: {value}")
    elif resp.status_code == 404:
        print(f"No breach found with the name {breach_name}.")
    else:
        print(f"Error occurred while fetching breach details ({error_message(resp)}).", file=sys.stderr)
