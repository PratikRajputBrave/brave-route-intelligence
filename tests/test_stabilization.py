"""
Regression tests covering worker completion without deadlock, negative caching, and UI finalization.
"""

import time
import unittest
from unittest.mock import patch
from concurrent.futures import wait
from brave_trace.lookups.cache import LookupCache, lookup_cache
from brave_trace.models.hop import Hop
from brave_trace.core.workers import IntelligenceWorkerPool


class TestStabilization(unittest.TestCase):

    def setUp(self):
        lookup_cache.clear()

    @patch("brave_trace.core.workers.lookup_asn")
    @patch("brave_trace.core.workers.lookup_geo")
    @patch("brave_trace.core.workers.reverse_dns")
    def test_worker_completion_no_deadlock(self, mock_dns, mock_geo, mock_asn):
        mock_dns.return_value = "one.one.one.one"
        mock_geo.return_value = ("Australia", "AU", "Sydney", "Cloudflare", 0.0, 0.0, "UTC")
        mock_asn.return_value = ("13335", "CLOUDFLARENET")

        pool = IntelligenceWorkerPool(max_workers=5)
        hops = [
            Hop(hop=1, ip="192.168.1.1", is_private=True),
            Hop(hop=2, ip="1.1.1.1", is_private=False),
            Hop(hop=3, ip="8.8.8.8", is_private=False),
        ]
        futures = [pool.submit_hop(h) for h in hops]
        done, not_done = wait(futures, timeout=5.0)

        self.assertEqual(len(not_done), 0, "Deadlock detected: worker futures failed to finish.")
        for h in hops:
            self.assertEqual(h.status, "complete", f"Hop {h.hop} failed to reach status 'complete'.")

        pool.shutdown(wait=True)

    def test_negative_caching(self):
        cache = LookupCache()
        ip = "100.64.0.99"
        
        # Initial lookup: Not in cache
        cached, val = cache.get_dns(ip)
        self.assertFalse(cached)

        # Store negative result (None)
        cache.set_dns(ip, None)

        # Second lookup: In cache, returns None without network query
        cached2, val2 = cache.get_dns(ip)
        self.assertTrue(cached2)
        self.assertIsNone(val2)

    def test_positive_caching(self):
        cache = LookupCache()
        ip = "8.8.8.8"
        cache.set_dns(ip, "dns.google")

        cached, val = cache.get_dns(ip)
        self.assertTrue(cached)
        self.assertEqual(val, "dns.google")


if __name__ == "__main__":
    unittest.main()
