import unittest
from brave_trace.core.parser import parse, parse_latency


class TestParser(unittest.TestCase):

    def test_parse_latency_valid(self):
        self.assertEqual(parse_latency(" 15 ms "), 15.0)
        self.assertEqual(parse_latency("<1 ms"), 1.0)
        self.assertIsNone(parse_latency("*"))

    def test_parse_valid_output(self):
        raw_output = """
  1    2 ms    2 ms    2 ms  192.168.1.1
  2   12 ms   11 ms   12 ms  10.0.0.1
  4   25 ms   24 ms   26 ms  8.8.8.8
"""
        hops = parse(raw_output)
        self.assertEqual(len(hops), 3)
        self.assertEqual(hops[0].hop, 1)
        self.assertEqual(hops[0].ip, "192.168.1.1")
        self.assertEqual(hops[0].rtt1, 2.0)
        self.assertEqual(hops[0].avg_rtt, 2.0)
        self.assertEqual(hops[2].hop, 4)
        self.assertEqual(hops[2].ip, "8.8.8.8")
        self.assertEqual(hops[2].rtt1, 25.0)


if __name__ == "__main__":
    unittest.main()
