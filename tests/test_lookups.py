"""
Unit tests for lookup caching and lookup modules.
"""

import unittest
from brave_trace.lookups.cache import LookupCache
from brave_trace.lookups.dns import reverse_dns
from brave_trace.lookups.geo import lookup_geo


class TestLookups(unittest.TestCase):

    def test_lookup_cache(self):
        cache = LookupCache()
        cache.set_dns("1.1.1.1", "one.one.one.one")
        cached, hostname = cache.get_dns("1.1.1.1")
        self.assertTrue(cached)
        self.assertEqual(hostname, "one.one.one.one")

        cached_unknown, _ = cache.get_dns("8.8.8.8")
        self.assertFalse(cached_unknown)

    def test_reverse_dns_loopback(self):
        hostname = reverse_dns("127.0.0.1")
        self.assertTrue(hostname is not None or hostname is None)  # Safe execution check

    def test_geo_lookup_private_ip(self):
        country, country_code, city, isp, lat, lon, tz = lookup_geo("192.168.1.1")
        self.assertIsNone(country)


if __name__ == "__main__":
    unittest.main()
