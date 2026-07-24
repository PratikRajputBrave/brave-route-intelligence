"""
Geo IP lookup module with connection pooling, retries, and fallback endpoints.
"""

import time
from typing import Dict, Optional, Tuple
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from brave_trace.config.settings import default_settings
from brave_trace.lookups.cache import lookup_cache
from brave_trace.logging.logger import logger
from brave_trace.metrics.collector import metrics_collector


class GeoLookupService:
    """Service managing Geo IP HTTP connections and lookup logic."""

    def __init__(self):
        self.session = requests.Session()
        retry_strategy = Retry(
            total=default_settings.MAX_HTTP_RETRIES,
            backoff_factor=0.1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(
            max_retries=retry_strategy,
            pool_connections=15,
            pool_maxsize=20,
        )
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        self.session.headers.update({"User-Agent": default_settings.USER_AGENT})

    def lookup_geo(
        self, ip: str
    ) -> Tuple[
        Optional[str],
        Optional[str],
        Optional[str],
        Optional[str],
        Optional[float],
        Optional[float],
        Optional[str],
    ]:
        """
        Lookup geographic and network details for an IP address.

        Returns:
            Tuple of (country, country_code, city, isp, lat, lon, timezone)
        """
        if not ip or ip == "*":
            return None, None, None, None, None, None, None

        # Check cache (handles both positive and negative entries)
        cached, data = lookup_cache.get_geo(ip)
        if cached and data:
            metrics_collector.record_geo_hit()
            return data

        start_time = time.perf_counter()

        # Primary Endpoint: ip-api.com
        try:
            url = default_settings.GEO_IP_PRIMARY_URL.format(ip=ip)
            resp = self.session.get(url, timeout=default_settings.HTTP_TIMEOUT_SEC)
            if resp.status_code == 200:
                payload = resp.json()
                if payload.get("status") == "success":
                    result = (
                        payload.get("country"),
                        payload.get("countryCode"),
                        payload.get("city"),
                        payload.get("isp"),
                        payload.get("lat"),
                        payload.get("lon"),
                        payload.get("timezone"),
                    )
                    lookup_cache.set_geo(ip, result)
                    duration = time.perf_counter() - start_time
                    metrics_collector.record_geo_miss(duration)
                    return result
        except Exception as e:
            logger.debug(f"Primary Geo IP lookup failed for {ip}: {e}")

        # Fallback Endpoint: ipapi.co
        try:
            url = default_settings.GEO_IP_BACKUP_URL.format(ip=ip)
            resp = self.session.get(url, timeout=default_settings.HTTP_TIMEOUT_SEC)
            if resp.status_code == 200:
                payload = resp.json()
                if not payload.get("error"):
                    result = (
                        payload.get("country_name"),
                        payload.get("country_code"),
                        payload.get("city"),
                        payload.get("org") or payload.get("asn"),
                        payload.get("latitude"),
                        payload.get("longitude"),
                        payload.get("timezone"),
                    )
                    lookup_cache.set_geo(ip, result)
                    duration = time.perf_counter() - start_time
                    metrics_collector.record_geo_miss(duration)
                    return result
        except Exception as e:
            logger.debug(f"Backup Geo IP lookup failed for {ip}: {e}")

        empty_result = (None, None, None, None, None, None, None)
        lookup_cache.set_geo(ip, empty_result)
        duration = time.perf_counter() - start_time
        metrics_collector.record_geo_miss(duration)
        return empty_result


# Shared singleton instance
_geo_service = GeoLookupService()


def lookup_geo(ip: str):
    """Function interface for Geo IP lookup."""
    return _geo_service.lookup_geo(ip)
