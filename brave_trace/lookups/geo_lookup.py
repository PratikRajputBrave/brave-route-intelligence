import requests


def lookup_geo(ip: str):
    """
    Lookup geographical information using ip-api.com
    Returns:
        country, city, isp, latitude, longitude, timezone
    """

    try:
        url = f"http://ip-api.com/json/{ip}"

        response = requests.get(url, timeout=5)
        data = response.json()

        if data["status"] != "success":
            return None, None, None, None, None, None

        return (
            data.get("country"),
            data.get("city"),
            data.get("isp"),
            data.get("lat"),
            data.get("lon"),
            data.get("timezone"),
        )

    except Exception as e:
        print(f"[GEO ERROR] {ip}: {e}")
        return None, None, None, None, None, None