from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from typing import Any, Dict

from hibp import get_api_key

from .api import get_breached_domain, get_latest_breach, get_subscribed_domains
from .state import load_state, save_state
from .summary import summarize_domain_results

def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

def cmd_run(args: argparse.Namespace) -> int:
    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: Provide --api-key or set HIBP_API_KEY.", file=sys.stderr)
        return 2

    user_agent = args.user_agent
    state_path = os.path.expanduser(args.state_file)
    state = load_state(state_path)

    latest_res = get_latest_breach(api_key, user_agent)
    if not latest_res["ok"]:
        print(f"Error fetching latest breach: {latest_res['error']}", file=sys.stderr)
        return 1

    latest = latest_res["latest"]
    latest_name = latest.get("Name")
    latest_added = latest.get("AddedDate")

    previous_latest = state.get("latestbreach", {})
    prev_name = previous_latest.get("Name")
    prev_added = previous_latest.get("AddedDate")

    changed = (latest_name != prev_name) or (latest_added != prev_added)

    if args.print_latest:
        print(f"Latest breach: {latest_name} (AddedDate: {latest_added})")

    if not changed and not args.force:
        print("No new breach since last run. (Use --force to run anyway.)")
        return 0

    subs = get_subscribed_domains(api_key, user_agent)
    if not subs["ok"]:
        print(f"Error fetching subscribed domains: {subs['error']}", file=sys.stderr)
        return 1

    domains = [d["DomainName"] for d in subs["domains"] if "DomainName" in d]
    if not domains:
        print("No subscribed domains found for this API key.")
        return 0

    if args.list_domains:
        print("Subscribed domains:")
        for d in domains:
            print(f" - {d}")

    run_record: Dict[str, Any] = {
        "ranAt": _now_iso(),
        "latestbreach": latest,
        "domainsQueried": domains,
        "domainResults": {},
    }

    for domain in domains:
        res = get_breached_domain(domain, api_key, user_agent)
        run_record["domainResults"][domain] = res

        if res.get("ok"):
            results_dict = res.get("results", {})
            print(summarize_domain_results(domain, results_dict))
            if args.verbose and results_dict:
                for alias, breaches in sorted(results_dict.items()):
                    print(f"   - {alias}@{domain}: {', '.join(breaches)}")
        else:
            print(f"{domain}: ERROR - {res.get('error')}", file=sys.stderr)

    state["latestbreach"] = latest
    history = state.get("history")
    if not isinstance(history, list):
        history = []
    history.append(run_record)
    state["history"] = history[-args.keep_history:] if args.keep_history > 0 else []

    save_state(state_path, state)

    if args.json_out:
        out_path = os.path.expanduser(args.json_out)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(run_record, f, indent=2, ensure_ascii=False)
        print(f"Wrote run output to: {out_path}")

    return 0

def cmd_show_state(args: argparse.Namespace) -> int:
    state_path = os.path.expanduser(args.state_file)
    state = load_state(state_path)
    print(json.dumps(state, indent=2, ensure_ascii=False))
    return 0
