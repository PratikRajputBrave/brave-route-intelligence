"""
Streaming execution engine for Brave Trace.

Coordinates subprocess line streaming, real-time hop parsing, parallel background lookup
enrichment, provider plugins, configuration merging, and interactive live UI updates.
"""

import signal
import sys
import time
from concurrent.futures import wait
from typing import List, Optional

from brave_trace.config.loader import apply_config, load_config_file
from brave_trace.config.settings import default_settings
from brave_trace.core.classifier import classify_route
from brave_trace.core.parser import parse_line
from brave_trace.core.traceroute import traceroute
from brave_trace.core.workers import IntelligenceWorkerPool
from brave_trace.logging.logger import logger
from brave_trace.metrics.collector import metrics_collector
from brave_trace.models.hop import Hop
from brave_trace.models.stats import RouteStats
from brave_trace.output.console import print_summary
from brave_trace.output.live_table import LiveTraceTable
from brave_trace.utils.helpers import export_csv, export_html, export_json, export_markdown, export_yaml


def run_trace(
    target: str,
    max_hops: int = default_settings.DEFAULT_MAX_HOPS,
    timeout_ms: int = default_settings.DEFAULT_TIMEOUT_MS,
    use_ipv6: bool = False,
    quiet: bool = False,
    config_file: Optional[str] = None,
    export_format: Optional[str] = None,
    export_file: Optional[str] = None,
    worker_pool: Optional[IntelligenceWorkerPool] = None,
) -> List[Hop]:
    """
    Execute streaming traceroute session with dynamic parallel lookup enrichment.

    Args:
        target: Destination IP address or hostname.
        max_hops: Maximum number of hops allowed.
        timeout_ms: Probe response timeout in ms.
        use_ipv6: Enable IPv6 mode.
        quiet: Hide live terminal UI rendering.
        config_file: Path to custom TOML config file.
        export_format: Export report format ('json', 'csv', 'yaml', 'html', 'md').
        export_file: File destination path for exported report.
        worker_pool: Custom thread worker pool (optional).

    Returns:
        List of completed Hop instances.
    """
    metrics_collector.reset()
    start_engine_time = time.perf_counter()

    # 1. Load and apply config.toml if present
    cfg_data = load_config_file(config_file)
    if cfg_data:
        apply_config(default_settings, cfg_data)

    pool = worker_pool or IntelligenceWorkerPool(max_workers=default_settings.MAX_WORKER_THREADS)
    live_table = None if quiet else LiveTraceTable(target=target)
    completed_hops: List[Hop] = []
    futures = []

    # Handle Ctrl+C gracefully
    def handle_interrupt(sig, frame):
        logger.warning("\n[!] Traceroute interrupted by user. Cleaning up...")
        if live_table:
            live_table.stop()
        pool.shutdown(wait=False)
        sys.exit(0)

    signal.signal(signal.SIGINT, handle_interrupt)

    if live_table:
        live_table.start()

    try:
        # 2. Subprocess Streaming Generator
        trace_stream_start = time.perf_counter()
        line_generator = traceroute(target, max_hops=max_hops, timeout_ms=timeout_ms, use_ipv6=use_ipv6)

        for line in line_generator:
            hop = parse_line(line)
            if not hop:
                continue

            completed_hops.append(hop)

            if live_table:
                live_table.update_hop(hop)

            # 3. Submit for background concurrent lookups
            if not hop.is_timed_out():
                fut = pool.submit_hop(
                    hop,
                    callback=lambda h: live_table.update_hop(h) if live_table else None
                )
                futures.append(fut)

        metrics_collector.record_traceroute_duration(time.perf_counter() - trace_stream_start)

        # 4. Wait for ALL worker futures to complete BEFORE finalizing UI!
        if futures:
            done, not_done = wait(futures, timeout=12.0)
            if not_done:
                logger.warning(f"{len(not_done)} enrichment tasks timed out during shutdown.")

        pool.shutdown(wait=True)

        # Ensure all hops (including destination) are marked complete
        for h in completed_hops:
            if h.status == "resolving" or h.status == "pending":
                h.status = "complete"
            if live_table:
                live_table.update_hop(h)

    except KeyboardInterrupt:
        handle_interrupt(None, None)
    finally:
        # STOP live UI ONLY AFTER all lookups are complete
        if live_table:
            live_table.stop()

    # Final Classification & Statistics calculation
    classify_route(completed_hops)
    stats = RouteStats.calculate(target, completed_hops)
    metrics_collector.finish()

    if not quiet:
        # Render static summary panel & detailed telemetry breakdown
        print_summary(stats)
        metrics_collector.print_summary_panel()

    # 5. Handle Export Files if requested
    if export_format:
        fmt = export_format.lower()
        if fmt == "json":
            export_json(completed_hops, stats, filepath=export_file)
        elif fmt == "csv":
            export_csv(completed_hops, filepath=export_file)
        elif fmt == "yaml" or fmt == "yml":
            export_yaml(completed_hops, stats, filepath=export_file)
        elif fmt == "html":
            export_html(target, completed_hops, stats, filepath=export_file)
        elif fmt == "md" or fmt == "markdown":
            export_markdown(target, completed_hops, stats, filepath=export_file)

    return completed_hops