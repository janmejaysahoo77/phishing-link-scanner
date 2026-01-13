# config.py
SUSPICIOUS_TLDS = {
    '.tk', '.ml', '.ga', '.cf', '.gq', '.xyz', '.top', '.buzz', '.club', '.link',
    '.online', '.site', '.shop', '.digital', '.monster', '.cn', '.ru', '.pw'
}

SUSPICIOUS_KEYWORDS = [
    'login', 'signin', 'verify', 'account', 'update', 'secure', 'bank', 'paypal',
    'appleid', 'amazon', 'netflix', 'support', 'customer', 'service', 'helpdesk',
    'recovery', 'unlock', 'reset', 'confirm', 'auth', 'session', 'wallet', 'crypto',
    'bitco', 'ether', 'metamask', 'phantom', 'trustwallet'
]

# Very small demo blacklist - in real project you would use external API
BLACKLIST_DOMAINS = {
    'paypa1.com', 'faceb00k-login.net', 'coinbas-login.org',
    'binance-support.center', 'metamask-recovery.live'
}

# Scoring weights (higher = more suspicious)
SCORING = {
    'blacklisted':              100,
    'suspicious_tld':            35,
    'suspicious_keywords':       25,
    'no_https':                  30,
    'very_young_domain':         40,   # < 90 days
    'young_domain':              20,   # 90–365 days
    'homograph_attack':          60,
    'too_many_subdomains':       25,
    'url_too_long':              15,
}