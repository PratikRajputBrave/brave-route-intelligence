from ipwhois import IPWhois
from pprint import pprint

ip = "8.8.8.8"

result = IPWhois(ip).lookup_rdap(depth=1)

pprint(result)