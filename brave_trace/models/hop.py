"""
Hop data model for storing network hop information and enrichment state.
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Hop:
    """
    Data model representing a single hop in a traceroute path.
    """

    hop: int
    ip: str
    rtt1: Optional[float] = None
    rtt2: Optional[float] = None
    rtt3: Optional[float] = None
    avg_rtt: Optional[float] = None
    
    hostname: Optional[str] = None
    asn: Optional[str] = None
    organization: Optional[str] = None
    
    country: Optional[str] = None
    country_code: Optional[str] = None
    city: Optional[str] = None
    isp: Optional[str] = None
    
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    timezone: Optional[str] = None
    
    classification: str = "Unknown"
    ip_type: str = "Public"  # Private, Public, Loopback, CGNAT, Reserved
    
    # Advanced metadata
    is_private: bool = False
    is_cgnat: bool = False
    is_cloud: bool = False
    is_cdn: bool = False
    is_vpn: bool = False
    
    # Enrichment status: 'pending', 'resolving', 'complete', 'failed'
    status: str = "pending"

    def valid_rtts(self) -> List[float]:
        """Return list of valid non-None RTT values."""
        return [r for r in [self.rtt1, self.rtt2, self.rtt3] if r is not None]

    def compute_avg_rtt(self) -> Optional[float]:
        """Compute and set average round trip time from valid probes."""
        rtts = self.valid_rtts()
        if rtts:
            self.avg_rtt = round(sum(rtts) / len(rtts), 2)
        else:
            self.avg_rtt = None
        return self.avg_rtt

    def is_timed_out(self) -> bool:
        """Return True if no IP address was detected or all probes timed out."""
        return self.ip == "*" or not self.ip