"""
Traceroute execution module using non-blocking subprocess streaming.
"""

import platform
import subprocess
from typing import Iterator, List, Optional
from brave_trace.config.settings import default_settings
from brave_trace.logging.logger import logger


def build_command(
    target: str,
    max_hops: int = default_settings.DEFAULT_MAX_HOPS,
    timeout_ms: int = default_settings.DEFAULT_TIMEOUT_MS,
    use_ipv6: bool = False
) -> List[str]:
    """
    Construct platform-specific traceroute command arguments.

    Args:
        target: Target hostname or IP address.
        max_hops: Maximum number of network hops.
        timeout_ms: Probe response timeout in milliseconds.
        use_ipv6: Force IPv6 traceroute.

    Returns:
        List of command tokens.
    """
    system = platform.system()
    timeout_sec = round(timeout_ms / 1000.0, 2)

    if system == "Windows":
        cmd = [
            "tracert",
            "-d",
            "-w", str(timeout_ms),
            "-h", str(max_hops)
        ]
        if use_ipv6:
            cmd.insert(1, "-6")
        cmd.append(target)
        return cmd
    else:
        cmd = [
            "traceroute",
            "-n",
            "-q", str(default_settings.DEFAULT_PROBES),
            "-w", str(timeout_sec),
            "-m", str(max_hops)
        ]
        if use_ipv6:
            cmd.insert(1, "-6")
        cmd.append(target)
        return cmd


def traceroute(
    target: str,
    max_hops: int = default_settings.DEFAULT_MAX_HOPS,
    timeout_ms: int = default_settings.DEFAULT_TIMEOUT_MS,
    use_ipv6: bool = False
) -> Iterator[str]:
    """
    Stream traceroute command stdout line-by-line as a generator.

    Args:
        target: Destination hostname or IP address.
        max_hops: Max hop limit.
        timeout_ms: Probe timeout in ms.
        use_ipv6: IPv6 flag.

    Yields:
        Lines of stdout from traceroute process.
    """
    cmd = build_command(target, max_hops=max_hops, timeout_ms=timeout_ms, use_ipv6=use_ipv6)
    logger.debug(f"Executing command: {' '.join(cmd)}")

    try:
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True,
        )

        if process.stdout:
            for line in process.stdout:
                yield line.rstrip()

        process.wait()
    except Exception as e:
        logger.error(f"Error executing traceroute process: {e}")
        raise RuntimeError(f"Failed to run traceroute binary: {e}") from e