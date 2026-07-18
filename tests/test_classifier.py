import unittest
from brave_trace.core.classifier import classify_route
from brave_trace.models.hop import Hop


class TestClassifier(unittest.TestCase):

    def test_classify_route_local_gateway(self):
        hops = [
            Hop(hop=1, ip="192.168.1.1", rtt1=1.0, rtt2=1.0, rtt3=1.0, is_private=True)
        ]
        classify_route(hops)
        self.assertEqual(hops[0].classification, "Local Gateway")

    def test_classify_route_google_backbone(self):
        hops = [
            Hop(hop=1, ip="192.168.1.1", rtt1=1.0, rtt2=1.0, rtt3=1.0, is_private=True),
            Hop(hop=2, ip="8.8.8.8", rtt1=10.0, rtt2=10.0, rtt3=10.0, is_private=False, organization="Google LLC")
        ]
        classify_route(hops)
        self.assertEqual(hops[1].classification, "Destination")

    def test_classify_route_cloudflare(self):
        hops = [
            Hop(hop=1, ip="1.1.1.1", rtt1=5.0, rtt2=5.0, rtt3=5.0, is_private=False, organization="Cloudflare, Inc.")
        ]
        classify_route(hops)
        self.assertEqual(hops[0].classification, "Cloudflare Edge")


if __name__ == "__main__":
    unittest.main()
