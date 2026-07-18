from dataclasses import dataclass


@dataclass
class Hop:
    hop: int

    ip: str

    rtt1: float | None
    rtt2: float | None
    rtt3: float | None

    avg_rtt: float | None = None

    hostname: str | None = None

    asn: str | None = None
    organization: str | None = None

    country: str | None = None
    city: str | None = None
    isp: str | None = None

    latitude: float | None = None
    longitude: float | None = None
    timezone: str | None = None

    classification: str = "Unknown"

    is_private: bool = False