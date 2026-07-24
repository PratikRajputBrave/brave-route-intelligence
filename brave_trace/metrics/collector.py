"""
Runtime telemetry metrics collector module with detailed timing instrumentation.

Tracks traceroute execution duration, lookup latencies, cache hit/miss rates,
HTTP request counts, UI update counts, and component performance breakdowns.
"""

import threading
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table


@dataclass
class PerformanceMetrics:
    """Runtime performance metrics envelope."""

    start_time: float = field(default_factory=time.perf_counter)
    end_time: Optional[float] = None
    
    traceroute_duration_sec: float = 0.0
    
    dns_cache_hits: int = 0
    dns_cache_misses: int = 0
    dns_total_time_sec: float = 0.0
    
    geo_cache_hits: int = 0
    geo_cache_misses: int = 0
    geo_total_time_sec: float = 0.0
    
    asn_cache_hits: int = 0
    asn_cache_misses: int = 0
    asn_total_time_sec: float = 0.0
    
    http_requests_made: int = 0
    http_requests_saved: int = 0
    
    ui_update_count: int = 0
    ui_total_time_sec: float = 0.0
    
    total_lookups_executed: int = 0
    worker_exceptions_count: int = 0

    def total_duration_sec(self) -> float:
        """Return total elapsed execution time in seconds."""
        end = self.end_time or time.perf_counter()
        return round(end - self.start_time, 3)

    def total_cache_hits(self) -> int:
        """Total cache hits across all lookup types."""
        return self.dns_cache_hits + self.geo_cache_hits + self.asn_cache_hits

    def total_cache_misses(self) -> int:
        """Total cache misses across all lookup types."""
        return self.dns_cache_misses + self.geo_cache_misses + self.asn_cache_misses

    def cache_hit_ratio_percent(self) -> float:
        """Percentage of lookups resolved from cache."""
        total = self.total_cache_hits() + self.total_cache_misses()
        if total == 0:
            return 0.0
        return round((self.total_cache_hits() / total) * 100, 1)


class MetricsCollector:
    """Thread-safe collector updating runtime performance telemetry."""

    def __init__(self):
        self._lock = threading.Lock()
        self.metrics = PerformanceMetrics()

    def reset(self) -> None:
        """Reset collector metrics for a new trace run."""
        with self._lock:
            self.metrics = PerformanceMetrics()

    def record_traceroute_duration(self, duration_sec: float = 0.0) -> None:
        with self._lock:
            self.metrics.traceroute_duration_sec = duration_sec

    def record_dns_hit(self) -> None:
        with self._lock:
            self.metrics.dns_cache_hits += 1

    def record_dns_miss(self, duration_sec: float = 0.0) -> None:
        with self._lock:
            self.metrics.dns_cache_misses += 1
            self.metrics.dns_total_time_sec += duration_sec
            self.metrics.total_lookups_executed += 1

    def record_geo_hit(self) -> None:
        with self._lock:
            self.metrics.geo_cache_hits += 1
            self.metrics.http_requests_saved += 1

    def record_geo_miss(self, duration_sec: float = 0.0) -> None:
        with self._lock:
            self.metrics.geo_cache_misses += 1
            self.metrics.geo_total_time_sec += duration_sec
            self.metrics.http_requests_made += 1
            self.metrics.total_lookups_executed += 1

    def record_asn_hit(self) -> None:
        with self._lock:
            self.metrics.asn_cache_hits += 1
            self.metrics.http_requests_saved += 1

    def record_asn_miss(self, duration_sec: float = 0.0) -> None:
        with self._lock:
            self.metrics.asn_cache_misses += 1
            self.metrics.asn_total_time_sec += duration_sec
            self.metrics.http_requests_made += 1
            self.metrics.total_lookups_executed += 1

    def record_ui_update(self, duration_sec: float = 0.0) -> None:
        with self._lock:
            self.metrics.ui_update_count += 1
            self.metrics.ui_total_time_sec += duration_sec

    def record_worker_exception(self) -> None:
        with self._lock:
            self.metrics.worker_exceptions_count += 1

    def finish(self) -> PerformanceMetrics:
        with self._lock:
            self.metrics.end_time = time.perf_counter()
            return self.metrics

    def print_summary_panel(self, console: Optional[Console] = None) -> None:
        """Render a Rich Table displaying detailed component performance breakdown."""
        con = console or Console()
        m = self.metrics

        table = Table(
            title="Performance Telemetry Breakdown",
            header_style="bold magenta",
            border_style="magenta",
            expand=True
        )

        table.add_column("Component / Operation", style="cyan", min_width=24)
        table.add_column("Total Time", justify="right", style="bold yellow", width=12)
        table.add_column("Calls / Hits", justify="center", style="white", width=14)
        table.add_column("Avg Latency / Hit Rate", justify="right", style="bold green", min_width=18)

        # 1. Subprocess Traceroute Stream
        table.add_row(
            "Traceroute Subprocess",
            f"{m.traceroute_duration_sec:.2f} s",
            "1 Stream",
            "Continuous Stream"
        )

        # 2. Reverse DNS Lookups
        dns_total_calls = m.dns_cache_hits + m.dns_cache_misses
        dns_avg = (m.dns_total_time_sec / m.dns_cache_misses * 1000.0) if m.dns_cache_misses > 0 else 0.0
        table.add_row(
            "Reverse DNS PTR Lookups",
            f"{m.dns_total_time_sec:.2f} s",
            f"{m.dns_cache_hits} Hits / {m.dns_cache_misses} Miss",
            f"{dns_avg:.1f} ms / call"
        )

        # 3. Geo IP Lookups
        geo_total_calls = m.geo_cache_hits + m.geo_cache_misses
        geo_avg = (m.geo_total_time_sec / m.geo_cache_misses * 1000.0) if m.geo_cache_misses > 0 else 0.0
        table.add_row(
            "Geo IP HTTP Lookups",
            f"{m.geo_total_time_sec:.2f} s",
            f"{m.geo_cache_hits} Hits / {m.geo_cache_misses} Miss",
            f"{geo_avg:.1f} ms / call"
        )

        # 4. ASN RDAP Lookups
        asn_total_calls = m.asn_cache_hits + m.asn_cache_misses
        asn_avg = (m.asn_total_time_sec / m.asn_cache_misses * 1000.0) if m.asn_cache_misses > 0 else 0.0
        table.add_row(
            "ASN RDAP Whois Lookups",
            f"{m.asn_total_time_sec:.2f} s",
            f"{m.asn_cache_hits} Hits / {m.asn_cache_misses} Miss",
            f"{asn_avg:.1f} ms / call"
        )

        # 5. UI Render Updates
        ui_avg = (m.ui_total_time_sec / m.ui_update_count * 1000.0) if m.ui_update_count > 0 else 0.0
        table.add_row(
            "Rich Live UI Refresh",
            f"{m.ui_total_time_sec:.2f} s",
            f"{m.ui_update_count} Redraws",
            f"{ui_avg:.1f} ms / frame"
        )

        con.print(table)


# Global metrics collector instance
metrics_collector = MetricsCollector()
