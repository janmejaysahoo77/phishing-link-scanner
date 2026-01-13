# utils/url_analyzer.py
from config import (
    SUSPICIOUS_TLDS, SUSPICIOUS_KEYWORDS, BLACKLIST_DOMAINS,
    SCORING
)
from utils.helpers import extract_domain
from utils.domain_checks import get_domain_age, looks_like_homograph, has_too_many_subdomains

def analyze_url(url: str) -> dict:
    result = {
        "url": url,
        "domain": "",
        "clean": True,
        "score": 0,
        "max_possible": sum(SCORING.values()),
        "verdict": "Unknown",
        "verdict_class": "unknown",
        "details": []
    }

    domain = extract_domain(url)
    result["domain"] = domain

    if not domain:
        result["details"].append(("Invalid URL format", "critical"))
        result["verdict"] = "Invalid URL"
        result["verdict_class"] = "very-bad"
        return result

    # Critical checks first
    if domain in BLACKLIST_DOMAINS:
        result["score"] += SCORING["blacklisted"]
        result["details"].append(("Domain in blacklist", "critical"))
        result["clean"] = False

    # HTTPS
    if not url.lower().startswith('https://'):
        result["score"] += SCORING["no_https"]
        result["details"].append(("No HTTPS", "high"))

    # TLD
    tld = '.' + domain.split('.')[-1].lower()
    if tld in SUSPICIOUS_TLDS:
        result["score"] += SCORING["suspicious_tld"]
        result["details"].append(("Suspicious TLD", "high"))

    # Keywords
    for kw in SUSPICIOUS_KEYWORDS:
        if kw in domain.lower():
            result["score"] += SCORING["suspicious_keywords"]
            result["details"].append((f"Contains suspicious keyword: {kw}", "medium"))
            break

    # Domain age
    age = get_domain_age(domain)
    if age is not None:
        result["details"].append((f"Domain age: ≈ {age} days", "info"))
        if age < 90:
            result["score"] += SCORING["very_young_domain"]
            result["details"].append(("Very young domain (<90 days)", "high"))
        elif age < 365:
            result["score"] += SCORING["young_domain"]
            result["details"].append(("Young domain (<1 year)", "medium"))

    # Homograph / lookalike
    if looks_like_homograph(domain):
        result["score"] += SCORING["homograph_attack"]
        result["details"].append(("Possible homograph attack (confusable characters)", "high"))

    # Too many subdomains
    if has_too_many_subdomains(domain):
        result["score"] += SCORING["too_many_subdomains"]
        result["details"].append(("Unusually many subdomains", "medium"))

    # URL length (very rough)
    if len(url) > 120:
        result["score"] += SCORING["url_too_long"]
        result["details"].append(("Very long URL", "low"))

    # Final verdict
    if result["score"] >= 100:
        result["verdict"] = "DANGEROUS - Very High Risk!"
        result["verdict_class"] = "very-bad"
    elif result["score"] >= 60:
        result["verdict"] = "HIGH RISK - Probably Phishing"
        result["verdict_class"] = "bad"
    elif result["score"] >= 30:
        result["verdict"] = "Medium Risk - Be Careful"
        result["verdict_class"] = "medium"
    else:
        result["verdict"] = "Looks Relatively Safe"
        result["verdict_class"] = "good"

    return result