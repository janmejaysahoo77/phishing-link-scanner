# utils/domain_checks.py
import whois
import datetime
import re
from typing import Optional, Dict

def get_domain_age(domain: str) -> Optional[int]:
    """Returns domain age in days or None if failed"""
    try:
        w = whois.whois(domain)
        creation = getattr(w, 'creation_date', None)
        
        if isinstance(creation, list):
            creation = creation[0]
        elif not creation:
            return None
            
        if isinstance(creation, datetime.datetime):
            age_days = (datetime.datetime.now() - creation).days
            return max(0, age_days)
        return None
    except Exception:
        return None

def looks_like_homograph(domain: str) -> bool:
    """Very basic homograph/confusable character detection"""
    confusable_map = str.maketrans(
        'аɑссеоііl0',
        'aceeoiii10'
    )
    normalized = domain.translate(confusable_map)
    return normalized != domain

def has_too_many_subdomains(domain: str) -> bool:
    parts = domain.split('.')
    # Very rough heuristic
    return len(parts) > 5