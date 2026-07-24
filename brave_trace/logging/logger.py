"""
Logging module for Brave Trace.

Provides structured logging with support for quiet, verbose, and debug output levels.
"""

import sys
import logging
from typing import Optional


class TraceLogger:
    """Configurable logger for console and file output."""

    def __init__(self, name: str = "brave_trace", level: int = logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        self._handler: Optional[logging.Handler] = None
        self._configure_handler()

    def _configure_handler(self) -> None:
        """Set up standard output formatting."""
        if not self.logger.handlers:
            self._handler = logging.StreamHandler(sys.stderr)
            formatter = logging.Formatter(
                fmt="[%(levelname)s] %(asctime)s - %(message)s",
                datefmt="%H:%M:%S"
            )
            self._handler.setFormatter(formatter)
            self.logger.addHandler(self._handler)

    def set_level(self, verbose: bool = False, quiet: bool = False, debug: bool = False) -> None:
        """Set log level based on CLI flags."""
        if quiet:
            self.logger.setLevel(logging.ERROR)
        elif debug:
            self.logger.setLevel(logging.DEBUG)
        elif verbose:
            self.logger.setLevel(logging.INFO)
        else:
            self.logger.setLevel(logging.WARNING)

    def debug(self, msg: str) -> None:
        """Log debug message."""
        self.logger.debug(msg)

    def info(self, msg: str) -> None:
        """Log info message."""
        self.logger.info(msg)

    def warning(self, msg: str) -> None:
        """Log warning message."""
        self.logger.warning(msg)

    def error(self, msg: str) -> None:
        """Log error message."""
        self.logger.error(msg)


# Global default logger instance
logger = TraceLogger()
