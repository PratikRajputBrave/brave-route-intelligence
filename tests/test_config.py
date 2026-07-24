"""
Unit tests for settings loader and configuration parsing.
"""

import unittest
from brave_trace.config.loader import apply_config
from brave_trace.config.settings import Settings


class TestConfig(unittest.TestCase):

    def test_apply_config(self):
        s = Settings()
        cfg = {
            "workers": 25,
            "timeout": 3,
            "max_hops": 15,
            "dns": {"timeout": 1.5}
        }
        apply_config(s, cfg)
        self.assertEqual(s.MAX_WORKER_THREADS, 25)
        self.assertEqual(s.DEFAULT_TIMEOUT_MS, 3000)
        self.assertEqual(s.DEFAULT_MAX_HOPS, 15)
        self.assertEqual(s.DNS_TIMEOUT_SEC, 1.5)


if __name__ == "__main__":
    unittest.main()
