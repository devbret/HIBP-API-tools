from __future__ import annotations

import argparse

from .commands import cmd_email, cmd_email_domain, cmd_website

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python3 -m stealer_scan", description="HIBP Stealer Logs CLI")
    p.add_argument("--api-key", help="HIBP API key")
    p.add_argument("--user-agent", default="StealerScanCLI", help="User-Agent header value")
    p.add_argument("--json", action="store_true", help="Print raw JSON result")

    sub = p.add_subparsers(dest="cmd", required=True)

    email = sub.add_parser("email", help="Get stealer log website domains for an email address")
    email.add_argument("email", nargs="?", help="Full email address, e.g. jane@example.com (defaults to HIBP_EMAIL from .env)")
    email.set_defaults(func=cmd_email)

    website = sub.add_parser("website-domain", help="Get stealer log email addresses for a website domain")
    website.add_argument("domain", nargs="?", help="Website domain, e.g. netflix.com (defaults to HIBP_DOMAIN from .env)")
    website.set_defaults(func=cmd_website)

    ed = sub.add_parser("email-domain", help="Get stealer log email aliases for an email domain")
    ed.add_argument("domain", nargs="?", help="Email domain, e.g. example.com (defaults to HIBP_DOMAIN from .env)")
    ed.set_defaults(func=cmd_email_domain)

    return p

def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)
