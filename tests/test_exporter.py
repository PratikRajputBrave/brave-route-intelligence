"""
Unit tests for export modules.
"""

import json
import unittest
from brave_trace.models.hop import Hop
from brave_trace.models.stats import RouteStats
from brave_trace.utils.helpers import export_csv, export_html, export_json, export_yaml


class TestExporter(unittest.TestCase):

    def setUp(self):
        self.hops = [
            Hop(hop=1, ip="192.168.1.1", avg_rtt=1.0, is_private=True, classification="Local Gateway"),
            Hop(hop=2, ip="8.8.8.8", avg_rtt=15.2, organization="Google LLC", classification="Destination"),
        ]
        self.stats = RouteStats.calculate("8.8.8.8", self.hops)

    def test_export_json(self):
        output = export_json(self.hops, self.stats)
        parsed = json.loads(output)
        self.assertEqual(len(parsed["hops"]), 2)
        self.assertEqual(parsed["stats"]["target"], "8.8.8.8")

    def test_export_csv(self):
        output = export_csv(self.hops)
        self.assertIn("hop,ip,avg_rtt", output)
        self.assertIn("192.168.1.1", output)

    def test_export_yaml(self):
        output = export_yaml(self.hops, self.stats)
        self.assertIn("8.8.8.8", output)

    def test_export_html(self):
        output = export_html("8.8.8.8", self.hops, self.stats)
        self.assertIn("Brave Route Intelligence Report", output)
        self.assertIn("192.168.1.1", output)


if __name__ == "__main__":
    unittest.main()
