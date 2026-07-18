"""
Brave Route Intelligence
Route Classification Engine
"""

from typing import List
from brave_trace.models.hop import Hop


def classify_route(hops: List[Hop]) -> None:
    """
    Classify each hop based on IP type, ASN,
    organization and hop position.
    """

    total_hops = len(hops)

    for hop in hops:

        org = (hop.organization or "").lower()
        hostname = (hop.hostname or "").lower()

        # -------------------------
        # Local Network
        # -------------------------

        if hop.hop == 1 and hop.is_private:
            hop.classification = "Local Gateway"
            continue

        if hop.is_private:
            hop.classification = "Private Backbone"
            continue

        # -------------------------
        # Google
        # -------------------------

        if "google" in org:

            if hop.hop == total_hops:
                hop.classification = "Destination"

            elif hop.hop >= total_hops - 1:
                hop.classification = "Google Backbone"

            else:
                hop.classification = "Google Edge"

            continue

        # -------------------------
        # Cloudflare
        # -------------------------

        if "cloudflare" in org:
            hop.classification = "Cloudflare Edge"
            continue

        # -------------------------
        # Amazon AWS
        # -------------------------

        if "amazon" in org or "aws" in org:
            hop.classification = "AWS"
            continue

        # -------------------------
        # Microsoft Azure
        # -------------------------

        if "microsoft" in org or "azure" in org:
            hop.classification = "Azure"
            continue

        # -------------------------
        # Akamai
        # -------------------------

        if "akamai" in org:
            hop.classification = "Akamai CDN"
            continue

        # -------------------------
        # Fastly
        # -------------------------

        if "fastly" in org:
            hop.classification = "Fastly CDN"
            continue

        # -------------------------
        # ISP Detection
        # -------------------------

        if "zess" in org:

            if hop.hop == 2:
                hop.classification = "ISP Edge"

            else:
                hop.classification = "ISP Core"

            continue

        # -------------------------
        # DNS
        # -------------------------

        if "dns" in hostname:
            hop.classification = "DNS Server"
            continue

        # -------------------------
        # Default
        # -------------------------

        hop.classification = "Unknown"