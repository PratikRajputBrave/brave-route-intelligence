"""
Pluggable reverse DNS provider implementation.
"""

import time
from typing import Optional
from brave_trace.lookups.dns import reverse_dns
from brave_trace.providers.base import BaseProvider, ProviderResult, ProviderType


class SocketDNSProvider(BaseProvider):
    """Socket-based reverse DNS PTR lookup provider."""

    def __init__(self, name: str = "socket-dns", enabled: bool = True):
        super().__init__(name=name, provider_type=ProviderType.DNS, enabled=enabled)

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

        hostname = reverse_dns(ip)
        duration = time.perf_counter() - start_time
        return ProviderResult(
            provider_name=self.name,
            provider_type=self.provider_type,
            ip=ip,
            success=hostname is not None,
            data={"hostname": hostname},
            duration_sec=duration
        )
