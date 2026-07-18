from rich.console import Console
from rich.table import Table

console = Console()


def print_hops(hops):
    table = Table(title="Brave Route Intelligence")

    table.add_column("Hop", justify="center", style="cyan")
    table.add_column("IP", style="green")
    table.add_column("Device", style="yellow")
    table.add_column("Vendor", style="magenta")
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