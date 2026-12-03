from __future__ import annotations

import argparse

from .commands import cmd_run, cmd_show_state

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python3 -m breach_watch", description="HIBP Domain Breach Monitor")
    p.add_argument("--api-key", help="HIBP API key")
    p.add_argument("--user-agent", default="BreachWatchCLI", help="User-Agent header value")
    p.add_argument(
        "--state-file",
        default="~/.hibp_breachwatch.json",
        help="Path to persistent state JSON file",
    )

    sub = p.add_subparsers(dest="cmd", required=True)

    run = sub.add_parser("run", help="Check latest breach and query subscribed domains if changed")
    run.add_argument("--force", action="store_true", help="Query domains even if latest breach is unchanged")
    run.add_argument("--print-latest", action="store_true", help="Print latest breach name and AddedDate")
    run.add_argument("--list-domains", action="store_true", help="Print subscribed domains before querying")
    run.add_argument("--verbose", action="store_true", help="Print per-alias breakdown when results exist")
    run.add_argument("--json-out", help="Write this run's record to a JSON file")
    run.add_argument("--keep-history", type=int, default=25, help="Number of historical runs to keep in state file")
    run.set_defaults(func=cmd_run)

    show = sub.add_parser("show-state", help="Print the current stored state JSON")
    show.set_defaults(func=cmd_show_state)

    return p

def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)
