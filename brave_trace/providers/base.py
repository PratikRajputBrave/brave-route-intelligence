"""
Abstract base provider interface and data models for pluggable network intelligence lookups.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, Optional


class ProviderType(str, Enum):
    """Network intelligence provider categories."""
    DNS = "dns"
    GEO = "geo"
    ASN = "asn"
    THREAT = "threat"
    SECURITY = "security"


@dataclass
class ProviderResult:
    """Standardized lookup result envelope returned by all providers."""
    provider_name: str
    provider_type: ProviderType
    ip: str
    success: bool
    data: Dict[str, Any] = field(default_factory=dict)
    duration_sec: float = 0.0
    cached: bool = False
    error: Optional[str] = None


class BaseProvider(ABC):
    """
    Abstract base class for all pluggable network intelligence providers.
    Supports both synchronous threaded execution and future async/await compatibility.
    """

    def __init__(self, name: str, provider_type: ProviderType, enabled: bool = True):
        self.name = name
        self.provider_type = provider_type
        self.enabled = enabled

    @abstractmethod
    def lookup(self, ip: str) -> ProviderResult:
        """
        Synchronous lookup execution.

        Args:
            ip: Target IP address string.

        Returns:
            ProviderResult containing response data or error.
        """
        pass

    async def lookup_async(self, ip: str) -> ProviderResult:
        """
        Asynchronous lookup execution hook (Asyncio preparation).
        Default implementation delegates to synchronous lookup.
        """
        import asyncio
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.lookup, ip)
