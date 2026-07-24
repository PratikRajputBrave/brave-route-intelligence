"""
Thread-safe lookup caching module with support for positive and negative caching.

Stores both successful lookup results and negative results (e.g. missing PTR or missing Geo)
to prevent duplicate blocking network operations.
"""

import threading
from typing import Dict, Optional, Tuple
from brave_trace.config.settings import default_settings


class LookupCache:
    """Thread-safe generic cache manager for network intelligence lookups."""

    def __init__(self):
        self._lock = threading.Lock()
        self._dns_cache: Dict[str, Optional[str]] = {}
        self._geo_cache: Dict[str, Tuple[Optional[str], Optional[str], Optional[str], Optional[str], Optional[float], Optional[float], Optional[str]]] = {}
        self._asn_cache: Dict[str, Tuple[Optional[str], Optional[str]]] = {}

    def get_dns(self, ip: str) -> Tuple[bool, Optional[str]]:
        """
        Get cached reverse DNS hostname.

        Returns:
            Tuple of (is_in_cache, cached_value)
        """
        with self._lock:
            if ip in self._dns_cache:
                return True, self._dns_cache[ip]
            return False, None

    def set_dns(self, ip: str, hostname: Optional[str]) -> None:
        """Store reverse DNS hostname (or None for negative caching) in cache."""
        with self._lock:
            if len(self._dns_cache) >= default_settings.DNS_CACHE_SIZE:
                first_key = next(iter(self._dns_cache))
                del self._dns_cache[first_key]
            self._dns_cache[ip] = hostname

    def get_geo(self, ip: str) -> Tuple[bool, Optional[Tuple]]:
        """Get cached Geo IP details."""
        with self._lock:
            if ip in self._geo_cache:
                return True, self._geo_cache[ip]
            return False, None

    def set_geo(self, ip: str, data: Tuple) -> None:
        """Store Geo IP details (or empty tuple for negative caching) in cache."""
        with self._lock:
            if len(self._geo_cache) >= default_settings.GEO_CACHE_SIZE:
                first_key = next(iter(self._geo_cache))
                del self._geo_cache[first_key]
            self._geo_cache[ip] = data

    def get_asn(self, ip: str) -> Tuple[bool, Optional[Tuple]]:
        """Get cached ASN details."""
        with self._lock:
            if ip in self._asn_cache:
                return True, self._asn_cache[ip]
            return False, None

    def set_asn(self, ip: str, data: Tuple) -> None:
        """Store ASN details (or empty tuple for negative caching) in cache."""
        with self._lock:
            if len(self._asn_cache) >= default_settings.ASN_CACHE_SIZE:
                first_key = next(iter(self._asn_cache))
                del self._asn_cache[first_key]
            self._asn_cache[ip] = data

    def clear(self) -> None:
        """Clear all in-memory caches."""
        with self._lock:
            self._dns_cache.clear()
            self._geo_cache.clear()
            self._asn_cache.clear()


# Global shared cache instance
lookup_cache = LookupCache()
