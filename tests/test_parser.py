"""
Unit tests for traceroute line parser module.
"""

import unittest
from brave_trace.core.parser import parse_line, parse_latency, parse


class TestParser(unittest.TestCase):

    def test_parse_latency_valid(self):
        self.assertEqual(parse_latency("15 ms"), 15.0)
        self.assertEqual(parse_latency("<1 ms"), 1.0)
        self.assertEqual(parse_latency("  0.5 ms "), 0.5)
        self.assertIsNone(parse_latency("*"))

    def test_parse_windows_line(self):
        line = "  1    <1 ms    1 ms    2 ms  192.168.1.1"
        hop = parse_line(line)
        self.assertIsNotNone(hop)
        self.assertEqual(hop.hop, 1)
        self.assertEqual(hop.ip, "192.168.1.1")
        self.assertEqual(hop.rtt1, 1.0)
        self.assertEqual(hop.rtt2, 1.0)
        self.assertEqual(hop.rtt3, 2.0)
        self.assertTrue(hop.is_private)

    def test_parse_linux_line(self):
        line = " 2  10.0.0.1 (10.0.0.1)  2.110 ms"
        hop = parse_line(line)
        self.assertIsNotNone(hop)
        self.assertEqual(hop.hop, 2)
        self.assertEqual(hop.ip, "10.0.0.1")
        self.assertEqual(hop.rtt1, 2.11)

    def test_parse_ipv6_line(self):
        line = "  3    15 ms   14 ms   16 ms  2001:4860:4860::8888"
        hop = parse_line(line)
        self.assertIsNotNone(hop)
        self.assertEqual(hop.hop, 3)
        self.assertEqual(hop.ip, "2001:4860:4860::8888")

    def test_parse_timed_out_line(self):
        line = "  4     *        *        *     Request timed out."
        hop = parse_line(line)
        self.assertIsNotNone(hop)
        self.assertEqual(hop.hop, 4)
        self.assertEqual(hop.ip, "*")
        self.assertTrue(hop.is_timed_out())


if __name__ == "__main__":
    unittest.main()
