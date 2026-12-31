#!/usr/bin/env python3
import json, urllib.request, datetime
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/136.0 Safari/537.36"}
def get(url, headers=None, timeout=25):
    h = dict(UA)
    if headers: h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")
out = {}
def safe(key, fn):
    try:
        out[key] = fn()
    except Exception as e:
        out[key] = {"error": str(e)}
def okx_ticker(inst="BTC-USDT"):
    d = json.loads(get("https://www.okx.com/api/v5/market/ticker?instId=" + inst))
    t = d["data"][0]
    return {"last": float(t["last"]), "open24h": float(t["open24h"]), "high24h": float(t["high24h"]),
            "low24h": float(t["low24h"]), "vol24h": float(t["vol24h"]), "ts": int(t["ts"]),
            "time": datetime.datetime.utcfromtimestamp(int(t["ts"])/1000).strftime("%Y-%m-%d %H:%M:%SZ")}
safe("okx_btc", okx_ticker)
safe("okx_eth", lambda: okx_ticker("ETH-USDT"))
safe("okx_sol", lambda: okx_ticker("SOL-USDT"))
safe("okx_xrp", lambda: okx_ticker("XRP-USDT"))
def okx_candles(bar="1D", limit="60"):
    url = "https://www.okx.com/api/v5/market/candles?instId=BTC-USDT&bar=" + bar + "&limit=" + limit
    d = json.loads(get(url))
    rows = []
    for c in d["data"]:
        rows.append({"ts": int(c[0]), "t": datetime.datetime.utcfromtimestamp(int(c[0])/1000).strftime("%Y-%m-%d %H:%M"),
                     "o": float(c[1]), "h": float(c[2]), "l": float(c[3]), "c": float(c[4]),
                     "vol": float(c[5]), "volCcy": float(c[6]), "confirm": c[8]})
    rows.sort(key=lambda x: x["ts"])
    return rows
safe("okx_1d", lambda: okx_candles("1D", "60"))
safe("okx_1h", lambda: okx_candles("1H", "24"))
def okx_oi():
    d = json.loads(get("https://www.okx.com/api/v5/public/open-interest?instType=SWAP&instId=BTC-USDT-SWAP"))
    r = d["data"][0]
    return {"oi_btc": float(r["oi"]), "oi_usd": float(r["oiUsd"]), "ts": int(r["ts"])}
safe("okx_oi", okx_oi)
def okx_funding():
    d = json.loads(get("https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USDT-SWAP"))
    r = d["data"][0]
    fr = float(r["fundingRate"])
    return {"funding_rate": fr, "annualized_pct": round(fr*3*365*100, 2), "next_funding": r["nextFundingTime"],
            "time": datetime.datetime.utcfromtimestamp(int(r["ts"])/1000).strftime("%Y-%m-%d %H:%M:%SZ")}
safe("okx_funding", okx_funding)
safe("fear_greed", lambda: json.loads(get("https://api.alternative.me/fng/?limit=7"))["data"])
def cg_global():
    d = json.loads(get("https://api.coingecko.com/api/v3/global"))
    dd = d["data"]
    return {"total_mcap_usd": dd["total_market_cap"]["usd"], "vol24h_usd": dd["total_volume"]["usd"],
            "mcap_chg24h_pct": round(dd["market_cap_change_percentage_24h_usd"], 2),
            "btc_dominance": round(dd["market_cap_percentage"]["btc"], 2),
            "eth_dominance": round(dd["market_cap_percentage"]["eth"], 2)}
safe("cg_global", cg_global)
def cb_candles(gran=86400):
    d = json.loads(get("https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=" + str(gran)))
    rows = []
    for c in d:
        rows.append({"ts": c[0], "t": datetime.datetime.utcfromtimestamp(c[0]).strftime("%Y-%m-%d %H:%M:%SZ"),
                     "l": c[1], "h": c[2], "o": c[3], "c": c[4], "vol": c[5]})
    rows.sort(key=lambda x: x["ts"])
    return rows
safe("cb_1d", lambda: cb_candles(86400))
safe("cb_1h", lambda: cb_candles(3600))
safe("cb_spot", lambda: json.loads(get("https://api.exchange.coinbase.com/products/BTC-USD/ticker")))
print(json.dumps(out))