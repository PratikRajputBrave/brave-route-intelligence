"""
Reverse DNS lookup module with socket timeout protection and caching.
"""

import socket
import time
from typing import Optional
from brave_trace.config.settings import default_settings
from brave_trace.lookups.cache import lookup_cache
from brave_trace.logging.logger import logger
from brave_trace.metrics.collector import metrics_collector


def reverse_dns(ip: str, timeout: float = default_settings.DNS_TIMEOUT_SEC) -> Optional[str]:
    """
    Perform a reverse DNS PTR lookup for the given IP address.

    Args:
        ip: IP address string (IPv4 or IPv6).
        timeout: Socket timeout in seconds.

    Returns:
        Hostname string if PTR record exists, otherwise None.
    """
    if not ip or ip == "*":
        return None

    # Check cache first (handles both positive and negative cached entries)
    cached, hostname = lookup_cache.get_dns(ip)
    if cached:
        metrics_collector.record_dns_hit()
        return hostname

    start_time = time.perf_counter()
    old_timeout = socket.getdefaulttimeout()

    try:
        socket.setdefaulttimeout(timeout)
        hostname = socket.gethostbyaddr(ip)[0]
        lookup_cache.set_dns(ip, hostname)
        return hostname
    except Exception as e:
        logger.debug(f"DNS lookup failed for {ip}: {e}")
        lookup_cache.set_dns(ip, None)  # Negative caching
        return None
    finally:
        socket.setdefaulttimeout(old_timeout)
        duration = time.perf_counter() - start_time
        metrics_collector.record_dns_miss(duration)
