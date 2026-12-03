from hibp import strip_html

def format_breach(breach):
    return [
        ("Name", breach.get("Name")),
        ("Title", breach.get("Title")),
        ("Domain", breach.get("Domain")),
        ("Breach date", breach.get("BreachDate")),
        ("PwnCount", breach.get("PwnCount")),
        ("Description", strip_html(breach.get("Description"))),
        ("Data classes compromised", ", ".join(breach.get("DataClasses") or [])),
        ("Is verified", breach.get("IsVerified")),
        ("Is fabricated", breach.get("IsFabricated")),
        ("Is sensitive", breach.get("IsSensitive")),
        ("Is retired", breach.get("IsRetired")),
        ("Is spam list", breach.get("IsSpamList")),
    ]
