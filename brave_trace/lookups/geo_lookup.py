"""
Backward compatibility wrapper for Geo lookup module.
"""

from typing import Optional, Tuple
from brave_trace.lookups.geo import lookup_geo as _geo_full


def lookup_geo(ip: str) -> Tuple[Optional[str], Optional[str], Optional[str], Optional[float], Optional[float], Optional[str]]:
    """
    Lookup geographic information returning legacy 6-element tuple:
    (country, city, isp, latitude, longitude, timezone)
    """
    country, country_code, city, isp, lat, lon, tz = _geo_full(ip)
    return country, city, isp, lat, lon, tz


__all__ = ["lookup_geo"]