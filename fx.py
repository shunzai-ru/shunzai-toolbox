#!/usr/bin/env python3
"""汇率换算: python3 fx.py 1000 RUB CNY"""
import json, sys, urllib.request
amt, src, dst = float(sys.argv[1]), sys.argv[2].upper(), sys.argv[3].upper()
d = json.load(urllib.request.urlopen(f"https://open.er-api.com/v6/latest/{src}", timeout=10))
print(f"{amt} {src} = {amt*d['rates'][dst]:.2f} {dst} (1 {src} = {d['rates'][dst]} {dst})")
