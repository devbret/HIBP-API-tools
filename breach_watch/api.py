from __future__ import annotations

from typing import Any, Dict
from urllib.parse import quote

from hibp import hibp_get

def get_subscribed_domains(api_key: str, user_agent: str) -> Dict[str, Any]:
    resp = hibp_get("/subscribeddomains", user_agent, api_key=api_key)
    if resp.status_code == 200:
        return {"ok": True, "domains": resp.json()}
    if resp.status_code in (401, 403):
        return {"ok": False, "error": f"{resp.status_code} {resp.text.strip()}"}
    return {"ok": False, "error": f"Unexpected response: {resp.status_code} {resp.text.strip()}"}

def get_latest_breach(api_key: str, user_agent: str) -> Dict[str, Any]:
    resp = hibp_get("/latestbreach", user_agent, api_key=api_key)
    if resp.status_code == 200:
        return {"ok": True, "latest": resp.json()}
    if resp.status_code in (401, 403):
        return {"ok": False, "error": f"{resp.status_code} {resp.text.strip()}"}
    return {"ok": False, "error": f"Unexpected response: {resp.status_code} {resp.text.strip()}"}

def get_breached_domain(domain: str, api_key: str, user_agent: str) -> Dict[str, Any]:
    enc_domain = quote(domain.strip(), safe="")
    resp = hibp_get(f"/breacheddomain/{enc_domain}", user_agent, api_key=api_key)

    if resp.status_code == 200:
        return {"ok": True, "domain": domain, "results": resp.json()}
    if resp.status_code == 404:
        return {"ok": True, "domain": domain, "results": {}, "note": "No breached email addresses found."}
    if resp.status_code in (401, 403):
        return {"ok": False, "domain": domain, "error": f"{resp.status_code} {resp.text.strip()}"}
    return {"ok": False, "domain": domain, "error": f"Unexpected response: {resp.status_code} {resp.text.strip()}"}
