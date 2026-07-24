"""
Data export and reporting utilities.

Supports exporting trace results to JSON, CSV, YAML, HTML, and Markdown report formats
with system telemetry metadata headers.
"""

import csv
import json
import platform
from datetime import datetime
from dataclasses import asdict
from typing import Dict, List, Optional

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False

from brave_trace.models.hop import Hop
from brave_trace.models.stats import RouteStats

CLI_VERSION = "0.2.5"


def get_export_metadata(target: str) -> Dict[str, str]:
    """Generate system telemetry metadata dictionary for exports."""
    return {
        "cli_version": CLI_VERSION,
        "target": target,
        "timestamp": datetime.now().isoformat(),
        "system": f"{platform.system()} {platform.release()}",
        "python_version": platform.python_version(),
    }


def export_json(hops: List[Hop], stats: Optional[RouteStats] = None, filepath: Optional[str] = None) -> str:
    """Export hops, route stats, and system metadata to JSON."""
    target = stats.target if stats else (hops[0].ip if hops else "Unknown")
    data = {
        "metadata": get_export_metadata(target),
        "stats": asdict(stats) if stats else None,
        "hops": [asdict(h) for h in hops],
    }
    content = json.dumps(data, indent=2)
    if filepath:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
    return content


def export_csv(hops: List[Hop], filepath: Optional[str] = None) -> str:
    """Export hops to CSV format."""
    fieldnames = [
        "hop", "ip", "avg_rtt", "rtt1", "rtt2", "rtt3",
        "hostname", "asn", "organization", "country", "city",
        "isp", "latitude", "longitude", "timezone", "classification", "ip_type"
    ]
    rows = []
    for h in hops:
        d = asdict(h)
        rows.append({k: d.get(k) for k in fieldnames})

    import io
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
    content = output.getvalue()

    if filepath:
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            f.write(content)

    return content


def export_yaml(hops: List[Hop], stats: Optional[RouteStats] = None, filepath: Optional[str] = None) -> str:
    """Export hops, route stats, and metadata to YAML."""
    target = stats.target if stats else (hops[0].ip if hops else "Unknown")
    data = {
        "metadata": get_export_metadata(target),
        "stats": asdict(stats) if stats else None,
        "hops": [asdict(h) for h in hops],
    }
    if HAS_YAML:
        content = yaml.dump(data, sort_keys=False)
    else:
        lines = ["metadata:"]
        meta = data["metadata"]
        for k, v in meta.items():
            lines.append(f"  {k}: \"{v}\"")
        lines.append("hops:")
        for h in data["hops"]:
            lines.append(f"  - hop: {h['hop']}")
            lines.append(f"    ip: \"{h['ip']}\"")
            lines.append(f"    avg_rtt: {h['avg_rtt']}")
            lines.append(f"    hostname: \"{h['hostname'] or ''}\"")
            lines.append(f"    asn: \"{h['asn'] or ''}\"")
            lines.append(f"    organization: \"{h['organization'] or ''}\"")
            lines.append(f"    classification: \"{h['classification']}\"")
        if data["stats"]:
            s = data["stats"]
            lines.append("stats:")
            lines.append(f"  target: \"{s['target']}\"")
            lines.append(f"  total_hops: {s['total_hops']}")
            lines.append(f"  responsive_hops: {s['responsive_hops']}")
            lines.append(f"  packet_loss_percent: {s['packet_loss_percent']}")
        content = "\n".join(lines) + "\n"

    if filepath:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
    return content


def export_markdown(target: str, hops: List[Hop], stats: Optional[RouteStats] = None, filepath: Optional[str] = None) -> str:
    """Generate Markdown report for traceroute analysis."""
    meta = get_export_metadata(target)
    rows_md = ""
    for h in hops:
        rtt_str = f"{h.avg_rtt:.1f} ms" if h.avg_rtt is not None else "*"
        asn_str = f"AS{h.asn}" if h.asn else "-"
        rows_md += f"| {h.hop} | `{h.ip}` | {rtt_str} | {h.hostname or '-'} | {asn_str} | {h.organization or '-'} | {h.country or '-'} | `{h.classification}` |\n"

    content = f"""# Brave Route Intelligence Report

- **Target Destination**: `{target}`
- **Timestamp**: `{meta['timestamp']}`
- **CLI Version**: `v{meta['cli_version']}`
- **System**: `{meta['system']}`

## Route Statistics
- **Total Hops**: {stats.total_hops if stats else len(hops)}
- **Responsive Hops**: {stats.responsive_hops if stats else '-'}
- **Packet Loss Estimate**: {stats.packet_loss_percent if stats else '0.0'}%
- **Average Latency**: {stats.avg_latency_ms if stats and stats.avg_latency_ms else '-'} ms

## Hops Details

| Hop | IP Address | Avg Latency | Hostname | ASN | Organization | Country | Classification |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: | :--- |
{rows_md}
"""

    if filepath:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
    return content


def export_html(target: str, hops: List[Hop], stats: Optional[RouteStats] = None, filepath: Optional[str] = None) -> str:
    """Generate interactive, standalone HTML report for traceroute analysis."""
    meta = get_export_metadata(target)
    hops_rows = ""
    for h in hops:
        rtt_str = f"{h.avg_rtt} ms" if h.avg_rtt is not None else "*"
        hops_rows += f"""
        <tr>
            <td>{h.hop}</td>
            <td><strong>{h.ip}</strong></td>
            <td>{rtt_str}</td>
            <td>{h.hostname or '-'}</td>
            <td>{f'AS{h.asn}' if h.asn else '-'}</td>
            <td>{h.organization or '-'}</td>
            <td>{h.country or '-'}</td>
            <td>{h.city or '-'}</td>
            <td>{h.isp or '-'}</td>
            <td><span class="badge">{h.classification}</span></td>
        </tr>
        """

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Brave Trace Report - {target}</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #0d1117; color: #c9d1d9; margin: 0; padding: 20px; }}
        h1 {{ color: #58a6ff; border-bottom: 1px solid #30363d; padding-bottom: 10px; }}
        .card {{ background-color: #161b22; border: 1px solid #30363d; border-radius: 6px; padding: 20px; margin-bottom: 20px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
        th, td {{ padding: 10px 12px; text-align: left; border-bottom: 1px solid #21262d; }}
        th {{ background-color: #21262d; color: #8b949e; font-weight: 600; }}
        tr:hover {{ background-color: #161b22; }}
        .badge {{ background-color: #1f6feb; color: #ffffff; padding: 2px 8px; border-radius: 12px; font-size: 12px; }}
    </style>
</head>
<body>
    <h1>Brave Route Intelligence Report</h1>
    <div class="card">
        <h2>Target: {target}</h2>
        <p><strong>Generated:</strong> {meta['timestamp']} | <strong>CLI Version:</strong> v{meta['cli_version']} | <strong>System:</strong> {meta['system']}</p>
        <p>Total Hops: {stats.total_hops if stats else len(hops)} | Responsive: {stats.responsive_hops if stats else '-'}</p>
    </div>
    <div class="card">
        <table>
            <thead>
                <tr>
                    <th>Hop</th>
                    <th>IP Address</th>
                    <th>Avg RTT</th>
                    <th>Hostname</th>
                    <th>ASN</th>
                    <th>Organization</th>
                    <th>Country</th>
                    <th>City</th>
                    <th>ISP</th>
                    <th>Classification</th>
                </tr>
            </thead>
            <tbody>
                {hops_rows}
            </tbody>
        </table>
    </div>
</body>
</html>
"""

    if filepath:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html_content)

    return html_content
