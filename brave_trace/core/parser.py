import ipaddress
import re

from brave_trace.models.hop import Hop

IP_REGEX = r"(?:\d{1,3}\.){3}\d{1,3}"


def parse_latency(value: str):

    value = value.replace("ms", "").replace("<", "").strip()

    try:
        return float(value)
    except ValueError:
        return None


def parse(raw_output: str):

    hops = []

    for line in raw_output.splitlines():

        line = line.strip()

        if not line:
            continue

        if not line[0].isdigit():
            continue

        ip_match = re.search(IP_REGEX, line)

        if not ip_match:
            continue

        ip = ip_match.group()

        latencies = re.findall(r"<?\d+\s*ms", line)

        while len(latencies) < 3:
            latencies.append("*")

        r1 = parse_latency(latencies[0])
        r2 = parse_latency(latencies[1])
        r3 = parse_latency(latencies[2])

        valid = [x for x in [r1, r2, r3] if x is not None]

        avg = round(sum(valid) / len(valid), 2) if valid else None

        hops.append(
            Hop(
                hop=int(line.split()[0]),
                ip=ip,
                rtt1=r1,
                rtt2=r2,
                rtt3=r3,
                avg_rtt=avg,
                is_private=ipaddress.ip_address(ip).is_private,
            )
        )

    return hops