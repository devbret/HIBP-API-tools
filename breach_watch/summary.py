from __future__ import annotations

from typing import Any, Dict

def summarize_domain_results(domain: str, results: Dict[str, Any]) -> str:
    alias_count = len(results)
    breach_hits = sum(len(v) for v in results.values())
    unique_breaches = sorted({b for v in results.values() for b in v})
    return (
        f"{domain}: {alias_count} aliases breached, {breach_hits} breach hits, "
        f"{len(unique_breaches)} unique breaches"
    )
