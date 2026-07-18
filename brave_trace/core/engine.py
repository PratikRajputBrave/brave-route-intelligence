from brave_trace.models import hop
from brave_trace.core.parser import parse
from brave_trace.core.traceroute import traceroute
from brave_trace.lookups.dns_lookup import reverse_dns
from brave_trace.lookups.asn_lookup import lookup_asn
from brave_trace.output.console import print_hops
from brave_trace.lookups.geo_lookup import lookup_geo
from brave_trace.core.classifier import classify_route

def run_trace(target):
    raw = traceroute(target)

    hops = parse(raw)

    for hop in hops:
        if hop.is_private:
            continue

        hop.hostname = reverse_dns(hop.ip)

        asn, org = lookup_asn(hop.ip)
        hop.asn = asn
        hop.organization = org
        
        country, city, isp, lat, lon, tz = lookup_geo(hop.ip)
        hop.country = country
        hop.city = city
        hop.isp = isp
        hop.latitude = lat
        hop.longitude = lon
        hop.timezone = tz
    
    classify_route(hops)
    print_hops(hops)