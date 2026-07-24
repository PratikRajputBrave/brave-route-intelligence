"""
Live Rich terminal table rendering engine.

Provides real-time interactive UI updates with status spinners, colorized latency,
country flag indicators, and responsive row updating.
"""

from typing import List, Optional
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from brave_trace.config.settings import default_settings
from brave_trace.models.hop import Hop


def country_flag_emoji(country_code: Optional[str]) -> str:
    """Convert 2-letter ISO country code to regional indicator flag emoji."""
    if not country_code or len(country_code) != 2:
        return ""
    try:
        code = country_code.upper()
        return chr(ord(code[0]) + 127397) + chr(ord(code[1]) + 127397)
    except Exception:
        return ""


def format_latency(rtt: Optional[float]) -> Text:
    """Format latency with color coding based on threshold levels."""
    if rtt is None:
        return Text("*", style="dim white")
    
    val_str = f"{rtt:.1f} ms"
    if rtt <= default_settings.LATENCY_FAST_MS:
        return Text(val_str, style="bold green")
    elif rtt <= default_settings.LATENCY_MEDIUM_MS:
        return Text(val_str, style="bold yellow")
    else:
        return Text(val_str, style="bold red")


class LiveTraceTable:
    """
    Renders live streaming table of hops with dynamic asynchronous cell updates.
    """

    def __init__(self, target: str, console: Optional[Console] = None):
        self.target = target
        self.console = console or Console()
        self.hops: List[Hop] = []
        self._live: Optional[Live] = None

    def generate_table(self) -> Table:
        """Construct the Rich Table structure."""
        table = Table(
            title=f"Brave Route Intelligence | Target: [bold cyan]{self.target}[/bold cyan]",
            show_header=True,
            header_style="bold magenta",
            expand=True,
            border_style="blue",
        )

        table.add_column("Hop", justify="center", style="cyan", width=5)
        table.add_column("IP Address", style="bold green", min_width=15)
        table.add_column("Latency", justify="right", min_width=10)
        table.add_column("Hostname", style="dim cyan", min_width=20)
        table.add_column("ASN", style="yellow", width=10)
        table.add_column("Organization", style="bright_blue", min_width=20)
        table.add_column("Country", justify="center", min_width=12)
        table.add_column("City", style="dim white", min_width=12)
        table.add_column("ISP", style="white", min_width=18)
        table.add_column("Status", justify="center", min_width=10)

        for hop in self.hops:
            if hop.is_timed_out():
                table.add_row(
                    str(hop.hop),
                    "[dim]* * *[/dim]",
                    format_latency(None),
                    "[dim]Request timed out[/dim]",
                    "-",
                    "-",
                    "-",
                    "-",
                    "-",
                    "[dim red]Timed Out[/dim red]"
                )
                continue

            flag = country_flag_emoji(hop.country_code)
            country_display = f"{flag} {hop.country}" if hop.country else "-"
            if len(country_display) > 18:
                country_display = country_display[:15] + "..."

            org_display = hop.organization or "-"
            if len(org_display) > 25:
                org_display = org_display[:22] + "..."

            isp_display = hop.isp or "-"
            if len(isp_display) > 22:
                isp_display = isp_display[:19] + "..."

            host_display = hop.hostname or "-"
            if len(host_display) > 30:
                host_display = host_display[:27] + "..."

            status_display: Text
            if hop.status == "resolving":
                status_display = Text("↻ Enriching", style="bold yellow")
            elif hop.status == "complete":
                status_display = Text("✓ Ready", style="bold green")
            else:
                status_display = Text("⌛ Pending", style="dim white")

            asn_str = f"AS{hop.asn}" if hop.asn else "-"

            table.add_row(
                str(hop.hop),
                hop.ip,
                format_latency(hop.avg_rtt),
                host_display,
                asn_str,
                org_display,
                country_display,
                hop.city or "-",
                isp_display,
                status_display
            )

        return table

    def start(self) -> Live:
        """Start Live terminal rendering context."""
        self._live = Live(self.generate_table(), console=self.console, refresh_per_second=8, auto_refresh=True)
        self._live.start()
        return self._live

    def update_hop(self, hop: Hop) -> None:
        """Update or add a hop and refresh UI display."""
        existing_indices = [i for i, h in enumerate(self.hops) if h.hop == hop.hop]
        if existing_indices:
            self.hops[existing_indices[0]] = hop
        else:
            self.hops.append(hop)
            self.hops.sort(key=lambda h: h.hop)

        if self._live:
            self._live.update(self.generate_table())

    def stop(self) -> None:
        """Stop Live display context."""
        if self._live:
            self._live.stop()
            self._live = None
