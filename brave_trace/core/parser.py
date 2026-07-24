"""
Traceroute output parsing engine.

Supports single-line streaming parsing for Windows tracert and Linux traceroute outputs
with IPv4 and IPv6 compatibility.
"""

import ipaddress
import re
from typing import List, Optional
from brave_trace.models.hop import Hop
from brave_trace.utils.network import get_ip_type

LATENCY_REGEX = re.compile(r"<?\s*(\d+(?:\.\d+)?)\s*ms")


def extract_ip_from_line(line: str) -> str:
    """Extract valid IPv4 or IPv6 address string from line tokens."""
    tokens = line.replace("(", " ").replace(")", " ").replace("[", " ").replace("]", " ").split()
    for token in tokens:
        token_clean = token.strip(",;")
        if "." in token_clean or ":" in token_clean:
            try:
                ip_obj = ipaddress.ip_address(token_clean)
                return str(ip_obj)
            except ValueError:
                continue
    return "*"


def parse_latency(value: str) -> Optional[float]:
    """Parse string latency value to float ms."""
    if not value or "*" in value:
        return None
    cleaned = value.replace("ms", "").replace("<", "").strip()
    try:
        val = float(cleaned)
        return val if val >= 0 else None
    except ValueError:
        return None


def parse_line(line: str) -> Optional[Hop]:
    """
    Parse a single raw traceroute output line into a Hop object.

    Args:
        line: Raw line string from traceroute process stdout.

    Returns:
        Hop object if line represents a hop line, otherwise None.
    """
    stripped = line.strip()
    if not stripped:
        return None

    # Line must start with hop number (digits)
    tokens = stripped.split(maxsplit=1)
    if not tokens or not tokens[0].isdigit():
        return None

    try:
        hop_num = int(tokens[0])
    except ValueError:
        return None

    # Extract IP address
    ip_str = extract_ip_from_line(stripped)

    # Extract all latency instances
    rtt_matches = LATENCY_REGEX.findall(stripped)
    
    rtt1 = float(rtt_matches[0]) if len(rtt_matches) > 0 else None
    rtt2 = float(rtt_matches[1]) if len(rtt_matches) > 1 else None
    rtt3 = float(rtt_matches[2]) if len(rtt_matches) > 2 else None

    # Classify IP network type
    ip_type, is_private, is_cgnat = get_ip_type(ip_str)

    hop = Hop(
        hop=hop_num,
        ip=ip_str,
        rtt1=rtt1,
        rtt2=rtt2,
        rtt3=rtt3,
        ip_type=ip_type,
        is_private=is_private,
        is_cgnat=is_cgnat,
        status="pending" if ip_str != "*" else "complete"
    )
    hop.compute_avg_rtt()
    return hop


def parse(raw_output: str) -> List[Hop]:
    """
    Parse full raw traceroute text output (for batch/backward compatibility).

    Args:
        raw_output: Multi-line traceroute stdout text.

    Returns:
        List of parsed Hop objects.
    """
    hops = []
    for line in raw_output.splitlines():
        hop = parse_line(line)
        if hop:
            hops.append(hop)
    return hops