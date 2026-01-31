"""
CYBERDUDEBIVASH® DOMAIN-BREACH-BEAST – Breach API Helpers
Handles HIBP domain/email queries + dark web fallback stubs

Version: 1.0.0
"""

import requests
import logging
from typing import List, Dict

logger = logging.getLogger("domain-breach-beast")

def check_domain_breaches(domain: str, api_key: str = None) -> List[str]:
    """
    Query HIBP for all breached emails under a domain.
    Requires paid HIBP Enterprise API key for domain search.
    """
    url = f"https://haveibeenpwned.com/api/v3/breacheddomain/{domain}"
    headers = {
        "hibp-api-key": api_key,
        "User-Agent": "CYBERDUDEBIVASH-DomainBreachBeast/1.0"
    } if api_key else {"User-Agent": "CYBERDUDEBIVASH-DomainBreachBeast/1.0"}
    
    try:
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code == 200:
            return response.json()
        if response.status_code == 404:
            logger.info(f"No breaches found for domain: {domain}")
            return []
        logger.warning(f"HIBP returned {response.status_code} for domain {domain}")
        return []
    except Exception as e:
        logger.error(f"HIBP domain query failed for {domain}: {e}")
        return []

def check_email_breaches(email: str, api_key: str = None) -> List[Dict]:
    """
    Query HIBP for breaches associated with a single email.
    """
    url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}?truncateResponse=false"
    headers = {
        "hibp-api-key": api_key,
        "User-Agent": "CYBERDUDEBIVASH-DomainBreachBeast/1.0"
    } if api_key else {"User-Agent": "CYBERDUDEBIVASH-DomainBreachBeast/1.0"}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        if response.status_code == 404:
            return []
        logger.warning(f"HIBP returned {response.status_code} for email {email}")
        return []
    except Exception as e:
        logger.error(f"HIBP email query failed for {email}: {e}")
        return []