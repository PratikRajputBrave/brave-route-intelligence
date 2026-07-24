"""
Brave Trace Configuration Settings.

Centralized configuration for timeouts, retries, worker thread limits,
network endpoints, and UI styling parameters.
"""

import os
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Settings:
    """Application settings and configuration parameters."""

    # Traceroute Defaults
    DEFAULT_MAX_HOPS: int = 20
    DEFAULT_TIMEOUT_MS: int = 500
    DEFAULT_PROBES: int = 1

    # Platform Command Templates
    WINDOWS_CMD: List[str] = field(
        default_factory=lambda: ["tracert", "-d", "-w", "{timeout}", "-h", "{max_hops}"]
    )
    LINUX_CMD: List[str] = field(
        default_factory=lambda: ["traceroute", "-n", "-q", "1", "-w", "{timeout_sec}", "-m", "{max_hops}"]
    )

    # Concurrency Settings
    MAX_WORKER_THREADS: int = 15
    DNS_TIMEOUT_SEC: float = 1.0       # Tightened from 2.0s for fast DNS resolution
    HTTP_TIMEOUT_SEC: float = 2.0      # Tightened from 3.5s to prevent HTTP stalls
    MAX_HTTP_RETRIES: int = 1         # Reduced retries for speed

    # HTTP Endpoints (Configurable)
    GEO_IP_PRIMARY_URL: str = "http://ip-api.com/json/{ip}"
    GEO_IP_BACKUP_URL: str = "https://ipapi.co/{ip}/json/"
    RDAP_BOOTSTRAP_URL: str = "https://rdap.arin.net/registry/ip/{ip}"

    # Cache Settings
    DNS_CACHE_SIZE: int = 1024
    GEO_CACHE_SIZE: int = 1024
    ASN_CACHE_SIZE: int = 1024

    # Latency Thresholds (in ms) for Color Grading
    LATENCY_FAST_MS: float = 50.0
    LATENCY_MEDIUM_MS: float = 150.0

    # User Agent
    USER_AGENT: str = "BraveTraceNetworkIntelligence/2.5"


# Global default settings instance
default_settings = Settings()
