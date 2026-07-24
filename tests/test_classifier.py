"""
Unit tests for classification engine.
"""

import unittest
from brave_trace.core.classifier import classify_hop, classify_route
from brave_trace.models.hop import Hop


class TestClassifier(unittest.TestCase):

    def test_classify_local_gateway(self):
        hop = Hop(hop=1, ip="192.168.1.1", is_private=True)
        classify_hop(hop)
        self.assertEqual(hop.classification, "Local Gateway")

    def test_classify_cgnat(self):
        hop = Hop(hop=2, ip="100.64.1.1", is_private=True, is_cgnat=True)
        classify_hop(hop)
        self.assertEqual(hop.classification, "CGNAT Router")

    def test_classify_cloudflare(self):
        hop = Hop(hop=5, ip="1.1.1.1", organization="Cloudflare, Inc.")
        classify_hop(hop)
        self.assertEqual(hop.classification, "Cloudflare Edge")

    def test_classify_destination(self):
        hops = [
            Hop(hop=1, ip="192.168.1.1", is_private=True),
            Hop(hop=2, ip="8.8.8.8", organization="Google LLC")
        ]
        classify_route(hops)
        self.assertEqual(hops[1].classification, "Destination")


if __name__ == "__main__":
    unittest.main()
