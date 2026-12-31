#!/usr/bin/env python3
import json
d = json.load(open("/Users/changjieyang/.openclaw/workspace/tmp/btc_mkt.json"))
print("=== TICKERS ===")
for k in ["okx_btc","okx_eth","okx_sol","okx_xrp","cb_spot"]:
    print(k, json.dumps(d.get(k))[:400])
print("=== OKX 1D (last 10) ===")
for c in d.get("okx_1d", [])[-10:]:
    print(c["t"], "O", c["o"], "H", c["h"], "L", c["l"], "C", c["c"], "vol", c["vol"], "conf", c["confirm"])
print("=== OKX 1H (last 24) ===")
for c in d.get("okx_1h", [])[-24:]:
    print(c["t"], "O", c["o"], "H", c["h"], "L", c["l"], "C", c["c"], "vol", c["vol"])
print("=== CB 1D (last 6) ===")
for c in d.get("cb_1d", [])[-6:]:
    print(c["t"], "O", c["o"], "H", c["h"], "L", c["l"], "C", c["c"], "vol", c["vol"])
print("=== CB 1H (last 10) ===")
for c in d.get("cb_1h", [])[-10:]:
    print(c["t"], "O", c["o"], "H", c["h"], "L", c["l"], "C", c["c"], "vol", c["vol"])
print("=== OI/FUNDING/FG/GLOBAL ===")
print("oi", json.dumps(d.get("okx_oi")))
print("funding", json.dumps(d.get("okx_funding")))
print("fg", json.dumps(d.get("fear_greed"))[:700])
print("global", json.dumps(d.get("cg_global")))