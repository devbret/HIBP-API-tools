import sys

from hibp import error_message, hibp_get, strip_html

def check_breaches(domain):
    resp = hibp_get("/breaches", user_agent="DomainBreachTool", params={"domain": domain})
    if resp.status_code == 200:
        breaches = resp.json()
        if breaches:
            print(f"Breaches found for {domain}:")
            for breach in breaches:
                print(f"- {breach['Name']}: {strip_html(breach['Description'])}")
        else:
            print(f"No breaches found for {domain}.")
    else:
        print(f"Error occurred while fetching breach information ({error_message(resp)}).", file=sys.stderr)
