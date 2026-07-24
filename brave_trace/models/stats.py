"""
Route Statistics data model for aggregating metrics across a traceroute session.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
from brave_trace.models.hop import Hop


@dataclass
class RouteStats:
    """Aggregated route statistics and summary telemetry."""

    target: str
    total_hops: int = 0
    responsive_hops: int = 0
    unresponsive_hops: int = 0
    
    fastest_hop: Optional[Hop] = None
    slowest_hop: Optional[Hop] = None
    min_latency_ms: Optional[float] = None
    max_latency_ms: Optional[float] = None
    avg_latency_ms: Optional[float] = None
    
    packet_loss_percent: float = 0.0
    
    countries_visited: List[str] = field(default_factory=list)
    isps_traversed: List[str] = field(default_factory=list)
    asns_traversed: List[str] = field(default_factory=list)
    
    classification_counts: Dict[str, int] = field(default_factory=dict)

    @classmethod
    def calculate(cls, target: str, hops: List[Hop]) -> "RouteStats":
        """Compute aggregate statistics from a list of completed hops."""
        stats = cls(target=target, total_hops=len(hops))
        
        valid_latencies: List[float] = []
        responsive_count = 0
        unresponsive_count = 0
        countries = set()
        isps = set()
        asns = set()
        classifications: Dict[str, int] = {}
        
        for hop in hops:
            classifications[hop.classification] = classifications.get(hop.classification, 0) + 1
            
            if hop.is_timed_out():
                unresponsive_count += 1
                continue
                
            responsive_count += 1
            
            if hop.avg_rtt is not None:
                valid_latencies.append(hop.avg_rtt)
                if stats.min_latency_ms is None or hop.avg_rtt < stats.min_latency_ms:
                    stats.min_latency_ms = hop.avg_rtt
                    stats.fastest_hop = hop
                    
                if stats.max_latency_ms is None or hop.avg_rtt > stats.max_latency_ms:
                    stats.max_latency_ms = hop.avg_rtt
                    stats.slowest_hop = hop
            
            if hop.country:
                countries.add(hop.country)
            if hop.isp:
                isps.add(hop.isp)
            if hop.asn:
                asns.add(str(hop.asn))
                
        stats.responsive_hops = responsive_count
        stats.unresponsive_hops = unresponsive_count
        
        if stats.total_hops > 0:
            stats.packet_loss_percent = round((unresponsive_count / stats.total_hops) * 100, 1)
            
        if valid_latencies:
            stats.avg_latency_ms = round(sum(valid_latencies) / len(valid_latencies), 2)
            
        stats.countries_visited = sorted(list(countries))
        stats.isps_traversed = sorted(list(isps))
        stats.asns_traversed = sorted(list(asns))
        stats.classification_counts = classifications
        
        return stats
