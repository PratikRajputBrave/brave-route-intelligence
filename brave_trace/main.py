"""
Main CLI entry point for Brave Trace network intelligence tool.
"""

import argparse
import sys
from typing import List, Optional

from brave_trace.config.settings import default_settings
from brave_trace.core.engine import run_trace
from brave_trace.logging.logger import logger


def build_arg_parser() -> argparse.ArgumentParser:
    """Build command line argument parser."""
    parser = argparse.ArgumentParser(
        prog="brave-trace",
        description="High-performance streaming traceroute and real-time network intelligence CLI.",
    )

    parser.add_argument(
        "target",
        nargs="?",
        help="Target domain or IP address (e.g., google.com or 8.8.8.8)",
    )
    parser.add_argument(
        "legacy_command",
        nargs="?",
        default=None,
        help="Optional sub-command ('trace') for backward compatibility.",
    )
    parser.add_argument(
        "-c", "--config",
        help="Path to custom config.toml file",
    )
    parser.add_argument(
        "-m", "--max-hops",
        type=int,
        default=default_settings.DEFAULT_MAX_HOPS,
        help=f"Maximum number of hops (default: {default_settings.DEFAULT_MAX_HOPS})",
    )
    parser.add_argument(
        "-w", "--timeout",
        type=int,
        default=default_settings.DEFAULT_TIMEOUT_MS,
        help=f"Probe timeout in milliseconds (default: {default_settings.DEFAULT_TIMEOUT_MS})",
    )
    parser.add_argument(
        "-6", "--ipv6",
        action="store_true",
        help="Force IPv6 mode for traceroute",
    )
    parser.add_argument(
        "-f", "--format",
        choices=["json", "csv", "yaml", "html", "md", "markdown"],
        help="Export results to structured file format",
    )
    parser.add_argument(
        "-o", "--output",
        help="Output filepath destination for exports",
    )
    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Disable interactive live UI rendering",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output logging",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug mode",
    )

    return parser


def main(args: Optional[List[str]] = None) -> int:
    """CLI execution entrypoint."""
    raw_args = args if args is not None else sys.argv[1:]
    
    # Handle legacy syntax: `brave-trace trace google.com`
    if len(raw_args) >= 2 and raw_args[0].lower() == "trace":
        raw_args = raw_args[1:]

    parser = build_arg_parser()
    parsed = parser.parse_args(raw_args)

    if not parsed.target:
        parser.print_help()
        return 1

    # Configure logger level
    logger.set_level(verbose=parsed.verbose, quiet=parsed.quiet, debug=parsed.debug)

    try:
        run_trace(
            target=parsed.target,
            max_hops=parsed.max_hops,
            timeout_ms=parsed.timeout,
            use_ipv6=parsed.ipv6,
            quiet=parsed.quiet,
            config_file=parsed.config,
            export_format=parsed.format,
            export_file=parsed.output,
        )
        return 0
    except Exception as e:
        logger.error(f"Execution failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())