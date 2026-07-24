"""
Concurrent worker pool manager for parallel network intelligence lookups.
"""

import traceback
from concurrent.futures import ThreadPoolExecutor, Future
from typing import Callable, Optional
from brave_trace.config.settings import default_settings
from brave_trace.models.hop import Hop
from brave_trace.lookups.dns import reverse_dns
from brave_trace.lookups.geo import lookup_geo
from brave_trace.lookups.asn import lookup_asn
from brave_trace.core.classifier import classify_hop
from brave_trace.logging.logger import logger


class IntelligenceWorkerPool:
    """
    Worker pool executing parallel DNS, Geo, and ASN lookups for network hops.
    """

    def __init__(self, max_workers: int = default_settings.MAX_WORKER_THREADS):
        self.max_workers = max_workers
        self.executor = ThreadPoolExecutor(
            max_workers=max_workers,
            thread_name_prefix="BraveWorker"
        )

    def _enrich_hop(self, hop: Hop, callback: Optional[Callable[[Hop], None]] = None) -> Hop:
        """
        Worker task performing lookups directly in the assigned worker thread.

        Args:
            hop: Hop dataclass to enrich.
            callback: Optional UI callback function triggered on update.

        Returns:
            Enriched Hop instance.
        """
        hop.status = "resolving"
        if callback:
            try:
                callback(hop)
            except Exception as e:
                logger.debug(f"UI update callback error: {e}")

        # 1. Reverse DNS Lookup (Runs for non-timed-out IPs)
        if hop.ip and hop.ip != "*":
            try:
                hop.hostname = reverse_dns(hop.ip)
            except Exception as e:
                logger.error(f"DNS lookup exception for hop {hop.hop} ({hop.ip}): {e}")

        # 2. External Geo & ASN Lookups (Skip for private / timed-out IPs)
        if not hop.is_private and hop.ip and hop.ip != "*":
            # ASN RDAP Lookup
            try:
                asn, org = lookup_asn(hop.ip)
                hop.asn = asn
                hop.organization = org
            except Exception as e:
                logger.error(f"ASN lookup exception for hop {hop.hop} ({hop.ip}): {e}")

            # Geo IP Lookup
            try:
                country, country_code, city, isp, lat, lon, tz = lookup_geo(hop.ip)
                hop.country = country
                hop.country_code = country_code
                hop.city = city
                hop.isp = isp
                hop.latitude = lat
                hop.longitude = lon
                hop.timezone = tz
            except Exception as e:
                logger.error(f"Geo IP lookup exception for hop {hop.hop} ({hop.ip}): {e}")

        # 3. Final Classification & State Update
        classify_hop(hop)
        hop.status = "complete"

        if callback:
            try:
                callback(hop)
            except Exception as e:
                logger.debug(f"Final UI update callback error: {e}")

        return hop

    def submit_hop(self, hop: Hop, callback: Optional[Callable[[Hop], None]] = None) -> Future:
        """
        Submit a hop for asynchronous background enrichment.

        Args:
            hop: Target Hop.
            callback: Dynamic update callback function.

        Returns:
            Future object tracking execution.
        """
        return self.executor.submit(self._enrich_hop, hop, callback)

    def shutdown(self, wait: bool = True) -> None:
        """Shutdown executor threads cleanly."""
        self.executor.shutdown(wait=wait, cancel_futures=False)


# Global shared worker pool singleton
shared_worker_pool = IntelligenceWorkerPool()
