"""
Route and Hop classification engine.

Classifies hops into categories such as Local Gateway, Private Backbone, ISP Edge,
Cloud Provider, CDN Edge, DNS Server, or Destination.
"""

from typing import List
from brave_trace.models.hop import Hop
from brave_trace.utils.network import detect_provider_features


def classify_hop(hop: Hop, is_last_hop: bool = False) -> str:
    """
    Classify a single hop based on its properties and position.

    Args:
        hop: Hop model instance.
        is_last_hop: Boolean indicating if this is the final target hop.

    Returns:
        Classification string category name.
    """
    # Local Gateway & Private IP
    if hop.hop == 1 and hop.is_private:
        hop.classification = "Local Gateway"
        return hop.classification

    if hop.is_cgnat:
        hop.classification = "CGNAT Router"
        return hop.classification

    if hop.is_private:
        hop.classification = "Private Backbone"
        return hop.classification

    # Target Destination
    if is_last_hop:
        hop.classification = "Destination"
        return hop.classification

    org = (hop.organization or hop.isp or "").lower()
    host = (hop.hostname or "").lower()

    # Cloud & CDN Detection
    is_cloud, is_cdn, matched_provider = detect_provider_features(org, host)
    if is_cdn and matched_provider:
        hop.is_cdn = True
        hop.classification = matched_provider
        return hop.classification

    if is_cloud and matched_provider:
        hop.is_cloud = True
        hop.classification = matched_provider
        return hop.classification

    # Google / Cloudflare / AWS Specific Labels
    if "google" in org:
        hop.is_cloud = True
        hop.classification = "Google Network"
        return hop.classification

    if "cloudflare" in org:
        hop.is_cdn = True
        hop.classification = "Cloudflare Edge"
        return hop.classification

    if "dns" in host or "resolver" in host:
        hop.classification = "DNS Infrastructure"
        return hop.classification

    if hop.hop <= 3:
        hop.classification = "ISP Edge"
    else:
        hop.classification = "Transit / Core"

    return hop.classification


def classify_route(hops: List[Hop]) -> None:
    """
    Classify all hops in a complete route path.

    Args:
        hops: List of Hop instances.
    """
    total = len(hops)
    for i, hop in enumerate(hops):
        is_last = (i == total - 1)
        classify_hop(hop, is_last_hop=is_last)