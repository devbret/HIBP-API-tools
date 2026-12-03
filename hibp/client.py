from __future__ import annotations

import random
import time
from typing import Any

import requests

HIBP_BASE = "https://haveibeenpwned.com/api/v3"

BASE_RETRY_WAIT_S = 2
MAX_RETRY_WAIT_S = 60

def hibp_get(
    path: str,
    user_agent: str,
    api_key: str | None = None,
    params: dict[str, Any] | None = None,
    timeout: int = 20,
    max_retries: int = 3,
) -> requests.Response:
    url = f"{HIBP_BASE}{path}"
    headers = {"User-Agent": user_agent}
    if api_key:
        headers["hibp-api-key"] = api_key

    resp = requests.get(url, headers=headers, params=params, timeout=timeout)
    for attempt in range(max_retries):
        if resp.status_code != 429:
            break
        retry_after = resp.headers.get("retry-after")
        if retry_after and retry_after.isdigit():
            wait_s = float(retry_after)
        else:
            backoff = BASE_RETRY_WAIT_S * (2 ** attempt)
            wait_s = backoff + random.uniform(0, backoff / 2)
        time.sleep(min(wait_s, MAX_RETRY_WAIT_S))
        resp = requests.get(url, headers=headers, params=params, timeout=timeout)
    return resp

def error_message(resp: requests.Response) -> str:
    body = resp.text.strip()
    return f"HTTP {resp.status_code}" + (f": {body}" if body else "")
