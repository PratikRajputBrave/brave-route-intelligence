"""
Pluggable Geo IP provider implementation.
"""

import time
from brave_trace.lookups.geo import lookup_geo
from brave_trace.providers.base import BaseProvider, ProviderResult, ProviderType


class IPAPIGeoProvider(BaseProvider):
    """Geo IP lookup provider using HTTP API services."""

    def __init__(self, name: str = "ip-api", enabled: bool = True):
        super().__init__(name=name, provider_type=ProviderType.GEO, enabled=enabled)

    def lookup(self, ip: str) -> ProviderResult:
        start_time = time.perf_counter()
        if not ip or ip == "*":
            return ProviderResult(
                provider_name=self.name,
                provider_type=self.provider_type,
                ip=ip,
                success=False,
                error="Invalid IP"
            )

        country, country_code, city, isp, lat, lon, tz = lookup_geo(ip)
        duration = time.perf_counter() - start_time
        success = country is not None or city is not None
        
        return ProviderResult(
            provider_name=self.name,
            provider_type=self.provider_type,
            ip=ip,
            success=success,
            data={
                "country": country,
                "country_code": country_code,
                "city": city,
                "isp": isp,
                "latitude": lat,
                "longitude": lon,
                "timezone": tz,
            },
            duration_sec=duration
        )
