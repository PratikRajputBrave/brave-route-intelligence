"""
Network utilities for IP classification, address type identification, and provider matching.
"""

import ipaddress
from typing import Optional, Tuple, Union


# CGNAT Subnet: 100.64.0.0/10
CGNAT_NETWORK = ipaddress.ip_network("100.64.0.0/10")

# Known Cloud Providers keywords
CLOUD_PROVIDERS = {
    "aws": "AWS Cloud",
    "amazon": "AWS Cloud",
    "azure": "Microsoft Azure",
    "microsoft": "Microsoft Azure",
    "google": "Google Cloud",
    "gcp": "Google Cloud",
    "digitalocean": "DigitalOcean",
    "hetzner": "Hetzner",
    "linode": "Linode / Akamai",
    "ovh": "OVHcloud",
    "oracle": "Oracle Cloud",
}

# Known CDN Networks keywords
CDN_PROVIDERS = {
    "cloudflare": "Cloudflare Edge",
    "akamai": "Akamai CDN",
    "fastly": "Fastly CDN",
    "cloudfront": "Amazon CloudFront",
    "incapsula": "Imperva Incapsula",
    "edgio": "Edgio / Limelight",
    "cdn77": "CDN77",
}


def parse_ip(ip_str: str) -> Optional[Union[ipaddress.IPv4Address, ipaddress.IPv6Address]]:
    """Parse string into IPv4 or IPv6 object safely."""
    if not ip_str or ip_str == "*":
        return None
    try:
        return ipaddress.ip_address(ip_str.strip())
    except ValueError:
        return None


def get_ip_type(ip_str: str) -> Tuple[str, bool, bool]:
    """
    Determine IP address category.

    Returns:
        Tuple of (category_name, is_private, is_cgnat)
    """
    ip_obj = parse_ip(ip_str)
    if not ip_obj:
        return "Unknown", False, False

    if ip_obj.is_loopback:
        return "Loopback", True, False

    if ip_obj.is_private:
        return "Private", True, False

    if isinstance(ip_obj, ipaddress.IPv4Address) and ip_obj in CGNAT_NETWORK:
        return "CGNAT", True, True

    if ip_obj.is_reserved:
        return "Reserved", True, False

    if ip_obj.is_link_local:
        return "Link-Local", True, False

    if ip_obj.is_multicast:
        return "Multicast", False, False

    return "Public", False, False


def detect_provider_features(org_name: Optional[str] = None, hostname: Optional[str] = None) -> Tuple[bool, bool, Optional[str]]:
    """
    Detect whether an organization or hostname belongs to Cloud, CDN, or specific infra provider.

    Returns:
        Tuple of (is_cloud, is_cdn, matched_provider_name)
    """
    search_text = f"{org_name or ''} {hostname or ''}".lower()
    if not search_text.strip():
        return False, False, None

    for key, name in CDN_PROVIDERS.items():
        if key in search_text:
            return False, True, name

    for key, name in CLOUD_PROVIDERS.items():
        if key in search_text:
            return True, False, name

    return False, False, None
