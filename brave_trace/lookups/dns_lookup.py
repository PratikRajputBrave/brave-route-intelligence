import socket


def reverse_dns(ip: str) -> str | None:
    """
    Performs a reverse DNS lookup.
    Returns None if no PTR record exists.
    """

    try:
        hostname = socket.gethostbyaddr(ip)[0]
        return hostname
    except Exception:
        return None