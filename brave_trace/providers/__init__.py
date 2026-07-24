"""
Pluggable provider framework initialization.
"""

from brave_trace.providers.asn_provider import IPWhoisASNProvider
from brave_trace.providers.base import BaseProvider, ProviderResult, ProviderType
from brave_trace.providers.dns_provider import SocketDNSProvider
from brave_trace.providers.geo_provider import IPAPIGeoProvider
from brave_trace.providers.registry import ProviderRegistry, default_registry

# Register standard default providers
default_registry.register(SocketDNSProvider())
default_registry.register(IPAPIGeoProvider())
default_registry.register(IPWhoisASNProvider())

__all__ = [
    "BaseProvider",
    "ProviderResult",
    "ProviderType",
    "ProviderRegistry",
    "default_registry",
    "SocketDNSProvider",
    "IPAPIGeoProvider",
    "IPWhoisASNProvider",
]
