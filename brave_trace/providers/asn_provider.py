"""
Pluggable ASN provider implementation.
"""

import time
from brave_trace.lookups.asn import lookup_asn
from brave_trace.providers.base import BaseProvider, ProviderResult, ProviderType


class IPWhoisASNProvider(BaseProvider):
    """ASN and Organization provider using IPWhois RDAP."""

    def __init__(self, name: str = "ipwhois-rdap", enabled: bool = True):
        super().__init__(name=name, provider_type=ProviderType.ASN, enabled=enabled)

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

        asn, org = lookup_asn(ip)
        duration = time.perf_counter() - start_time
        success = asn is not None or org is not None

        return ProviderResult(
            provider_name=self.name,
            provider_type=self.provider_type,
            ip=ip,
            success=success,
            data={"asn": asn, "organization": org},
            duration_sec=duration
        )
