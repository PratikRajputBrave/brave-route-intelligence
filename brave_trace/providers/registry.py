"""
Provider Plugin Registry and Manager.

Allows registration of third-party network intelligence providers without modifying engine core logic.
"""

import threading
from typing import Dict, List, Optional
from brave_trace.providers.base import BaseProvider, ProviderType


class ProviderRegistry:
    """Registry maintaining active and pluggable network intelligence providers."""

    def __init__(self):
        self._lock = threading.Lock()
        self._providers: Dict[str, BaseProvider] = {}

    def register(self, provider: BaseProvider) -> None:
        """Register a new provider instance."""
        with self._lock:
            self._providers[provider.name] = provider

    def unregister(self, provider_name: str) -> None:
        """Unregister a provider by name."""
        with self._lock:
            self._providers.pop(provider_name, None)

    def get_providers(self, provider_type: Optional[ProviderType] = None, enabled_only: bool = True) -> List[BaseProvider]:
        """
        Get list of registered providers, optionally filtered by type.

        Args:
            provider_type: Category filter.
            enabled_only: If True, returns only active providers.

        Returns:
            List of matching BaseProvider instances.
        """
        with self._lock:
            result = []
            for p in self._providers.values():
                if enabled_only and not p.enabled:
                    continue
                if provider_type and p.provider_type != provider_type:
                    continue
                result.append(p)
            return result

    def get_provider(self, name: str) -> Optional[BaseProvider]:
        """Fetch registered provider by name."""
        with self._lock:
            return self._providers.get(name)


# Global singleton registry instance
default_registry = ProviderRegistry()
