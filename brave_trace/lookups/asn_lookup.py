from ipwhois import IPWhois


def lookup_asn(ip: str):
    """
    Lookup ASN and Organization using RDAP.
    Returns:
        (asn, organization)
    """

    try:
        result = IPWhois(ip).lookup_rdap(depth=1)

        asn = result.get("asn")
        organization = result.get("asn_description")

        return asn, organization

    except Exception as e:
        print(f"[ASN ERROR] {ip}: {e}")
        return None, None