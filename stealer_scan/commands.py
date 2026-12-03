from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Callable

from hibp import get_api_key, get_setting

from .api import stealer_by_email, stealer_by_email_domain, stealer_by_website_domain

def run_command(
    args: argparse.Namespace,
    fetch: Callable[[str], dict[str, Any]],
    render: Callable[[Any], None],
) -> int:
    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: Provide --api-key or set HIBP_API_KEY.", file=sys.stderr)
        return 2

    res = fetch(api_key)
    if not res["ok"]:
        print(f"Error: {res['error']}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    data = res.get("data")
    if data is None:
        print(f"{res['query']['value']}: no stealer log entries found.")
        return 0

    render(data)
    return 0

def cmd_email(args: argparse.Namespace) -> int:
    email = args.email or get_setting("HIBP_EMAIL")
    if not email:
        print("Error: provide an email argument or set HIBP_EMAIL.", file=sys.stderr)
        return 2

    def render(data: Any) -> None:
        print(f"Stealer log domains for {email}:")
        for d in data:
            print(f" - {d}")

    return run_command(args, lambda key: stealer_by_email(email, key, args.user_agent), render)

def cmd_website(args: argparse.Namespace) -> int:
    domain = args.domain or get_setting("HIBP_DOMAIN")
    if not domain:
        print("Error: provide a domain argument or set HIBP_DOMAIN.", file=sys.stderr)
        return 2

    def render(data: Any) -> None:
        print(f"Stealer log email addresses seen against {domain}:")
        for e in data:
            print(f" - {e}")

    return run_command(args, lambda key: stealer_by_website_domain(domain, key, args.user_agent), render)

def cmd_email_domain(args: argparse.Namespace) -> int:
    domain = args.domain or get_setting("HIBP_DOMAIN")
    if not domain:
        print("Error: provide a domain argument or set HIBP_DOMAIN.", file=sys.stderr)
        return 2

    def render(data: Any) -> None:
        print(f"Stealer log aliases for email domain {domain}:")
        for alias, websites in sorted(data.items()):
            print(f" - {alias}@{domain}: {', '.join(websites)}")

    return run_command(args, lambda key: stealer_by_email_domain(domain, key, args.user_agent), render)
