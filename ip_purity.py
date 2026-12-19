#!/usr/bin/env python3
"""查出口IP纯净度: python3 ip_purity.py [IP]  不填查本机出口"""
import json, sys, urllib.request
ip = sys.argv[1] if len(sys.argv) > 1 else ""
url = f"http://ip-api.com/json/{ip}?fields=status,country,city,isp,org,as,proxy,hosting,query"
d = json.load(urllib.request.urlopen(url, timeout=10))
print(f"IP: {d['query']}  {d['country']} {d['city']}")
print(f"ISP: {d['isp']}  ASN: {d['as']}")
print(f"Proxy标记: {d['proxy']}  Hosting标记: {d['hosting']}")
score = 100 - (40 if d['proxy'] else 0) - (30 if d['hosting'] else 0)
print(f"纯净度粗评分: {score}/100")
