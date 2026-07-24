"""
Console printing and summary panel rendering module.
"""

from typing import List, Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from brave_trace.models.hop import Hop
from brave_trace.models.stats import RouteStats

console = Console()


def print_hops(hops: List[Hop]) -> None:
    """
    Print hops in table format for legacy console callers.

    Args:
        hops: List of Hop instances.
    """
    table = Table(title="Brave Route Intelligence", border_style="cyan")

    table.add_column("Hop", justify="center", style="cyan")
    table.add_column("IP", style="green")
    table.add_column("Device / Classification", style="yellow")
    table.add_column("Vendor / Org", style="magenta")
    table.add_column("ASN", style="cyan")

    for hop in hops:
        vendor = hop.organization or hop.isp or "-"
        if len(vendor) > 30:
            vendor = vendor[:27] + "..."

        table.add_row(
            str(hop.hop),
            hop.ip,
            hop.classification,
            vendor,
            f"AS{hop.asn}" if hop.asn else "-"
        )

    console.print(table)


def print_summary(stats: RouteStats) -> None:
    """
    Print a summary panel of route telemetry and metrics.

    Args:
        stats: Computed RouteStats dataclass.
    """
    summary_table = Table.grid(padding=(0, 2))
    summary_table.add_column(style="bold cyan", justify="right")
    summary_table.add_column(style="white")

    summary_table.add_row("Target Destination:", stats.target)
    summary_table.add_row("Total Hops:", str(stats.total_hops))
    summary_table.add_row("Responsive Hops:", str(stats.responsive_hops))
    summary_table.add_row("Packet Loss Est.:", f"{stats.packet_loss_percent}%")

    if stats.min_latency_ms is not None:
        summary_table.add_row("Min Latency:", f"{stats.min_latency_ms} ms")
    if stats.max_latency_ms is not None:
        summary_table.add_row("Max Latency:", f"{stats.max_latency_ms} ms")
    if stats.avg_latency_ms is not None:
        summary_table.add_row("Average Latency:", f"{stats.avg_latency_ms} ms")

    if stats.countries_visited:
        summary_table.add_row("Countries Visited:", ", ".join(stats.countries_visited))
    if stats.isps_traversed:
        summary_table.add_row("ISPs Traversed:", ", ".join(stats.isps_traversed[:5]))

    panel = Panel(
        summary_table,
        title="[bold green]Route Intelligence Summary[/bold green]",
        border_style="green",
        expand=False
    )
    console.print(panel)