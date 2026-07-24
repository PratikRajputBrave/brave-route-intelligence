"""
Unit tests for provider plugin framework and registry.
"""

import unittest
from brave_trace.providers.base import BaseProvider, ProviderResult, ProviderType
from brave_trace.providers.registry import ProviderRegistry
from brave_trace.providers.dns_provider import SocketDNSProvider


class MockProvider(BaseProvider):
    def __init__(self):
        super().__init__(name="mock-provider", provider_type=ProviderType.THREAT)

    def lookup(self, ip: str) -> ProviderResult:
        return ProviderResult(
            provider_name=self.name,
            provider_type=self.provider_type,
            ip=ip,
            success=True,
            data={"threat_score": 0}
        )


class TestProviders(unittest.TestCase):

    def test_provider_registration(self):
        registry = ProviderRegistry()
        mock_p = MockProvider()
        registry.register(mock_p)

        fetched = registry.get_provider("mock-provider")
        self.assertIsNotNone(fetched)
        self.assertEqual(fetched.name, "mock-provider")

        threat_providers = registry.get_providers(provider_type=ProviderType.THREAT)
        self.assertEqual(len(threat_providers), 1)

    def test_dns_provider(self):
        dns_p = SocketDNSProvider()
        res = dns_p.lookup("127.0.0.1")
        self.assertEqual(res.provider_name, "socket-dns")
        self.assertEqual(res.provider_type, ProviderType.DNS)


if __name__ == "__main__":
    unittest.main()
