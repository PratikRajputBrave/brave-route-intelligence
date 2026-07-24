"""
ASN and Organization lookup module using IPWhois and RDAP services with caching.
"""

import time
from typing import Optional, Tuple
from ipwhois import IPWhois

from brave_trace.config.settings import default_settings
from brave_trace.lookups.cache import lookup_cache
from brave_trace.logging.logger import logger
from brave_trace.metrics.collector import metrics_collector


def lookup_asn(ip: str) -> Tuple[Optional[str], Optional[str]]:
    """
    Lookup ASN and Organization for an IP address using fast non-recursive RDAP (depth=0).

    Args:
        ip: Target IP address.

    Returns:
        Tuple of (asn_number, organization_name)
    """
    if not ip or ip == "*":
        return None, None

    # Check cache (handles both positive and negative entries)
    cached, data = lookup_cache.get_asn(ip)
    if cached and data:
        metrics_collector.record_asn_hit()
        return data

    start_time = time.perf_counter()

    try:
        # Fast non-recursive RDAP query (depth=0 avoids 10+ second RIR WHOIS referral chains)
        obj = IPWhois(ip, timeout=default_settings.HTTP_TIMEOUT_SEC)
        res = obj.lookup_rdap(depth=0)
        
        asn = res.get("asn")
        org = res.get("asn_description") or res.get("network", {}).get("name")
        
        # Clean ASN prefix if needed
        if asn and str(asn).startswith("AS"):
            asn = str(asn)[2:]
            
        result = (str(asn) if asn else None, str(org) if org else None)
        lookup_cache.set_asn(ip, result)
        duration = time.perf_counter() - start_time
        metrics_collector.record_asn_miss(duration)
        return result
    except Exception as e:
        logger.debug(f"ASN RDAP lookup failed for {ip}: {e}")
        lookup_cache.set_asn(ip, (None, None))  # Negative caching
        duration = time.perf_counter() - start_time
        metrics_collector.record_asn_miss(duration)
        return None, None
