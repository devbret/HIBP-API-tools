from __future__ import annotations

from typing import Any
from urllib.parse import quote

import requests

from hibp import hibp_get

def handle_common(resp: requests.Response) -> dict[str, Any]:
    if resp.status_code == 200:
        return {"ok": True, "data": resp.json()}
    if resp.status_code == 404:
        return {"ok": True, "data": None, "note": "No stealer log entries found."}
    if resp.status_code in (401, 403):
        return {"ok": False, "error": f"{resp.status_code} {resp.text.strip()}"}
    return {"ok": False, "error": f"Unexpected response: {resp.status_code} {resp.text.strip()}"}

def stealer_by_email(email: str, api_key: str, user_agent: str) -> dict[str, Any]:
    enc = quote(email.strip(), safe="")
    resp = hibp_get(f"/stealerlogsbyemail/{enc}", user_agent, api_key=api_key)
    out = handle_common(resp)
    out["query"] = {"type": "email", "value": email}
    return out

def stealer_by_website_domain(domain: str, api_key: str, user_agent: str) -> dict[str, Any]:
    enc = quote(domain.strip(), safe="")
    resp = hibp_get(f"/stealerlogsbywebsitedomain/{enc}", user_agent, api_key=api_key)
    out = handle_common(resp)
    out["query"] = {"type": "website_domain", "value": domain}
    return out

def stealer_by_email_domain(domain: str, api_key: str, user_agent: str) -> dict[str, Any]:
    enc = quote(domain.strip(), safe="")
    resp = hibp_get(f"/stealerlogsbyemaildomain/{enc}", user_agent, api_key=api_key)
    out = handle_common(resp)
    out["query"] = {"type": "email_domain", "value": domain}
    return out
