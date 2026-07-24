"""
Unit tests for runtime performance metrics collector.
"""

import unittest
from brave_trace.metrics.collector import MetricsCollector


class TestMetrics(unittest.TestCase):

    def test_metrics_collection(self):
        collector = MetricsCollector()
        collector.record_dns_hit()
        collector.record_dns_miss()
        collector.record_geo_hit()
        collector.record_asn_miss()

        m = collector.finish()
        self.assertEqual(m.dns_cache_hits, 1)
        self.assertEqual(m.dns_cache_misses, 1)
        self.assertEqual(m.geo_cache_hits, 1)
        self.assertEqual(m.asn_cache_misses, 1)
        self.assertEqual(m.total_cache_hits(), 2)
        self.assertEqual(m.total_cache_misses(), 2)
        self.assertEqual(m.cache_hit_ratio_percent(), 50.0)


if __name__ == "__main__":
    unittest.main()
