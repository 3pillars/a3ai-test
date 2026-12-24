#!/usr/bin/env python3
"""Market data fetch for daily mindset report. Sources: Coinbase, CoinGecko, OKX, Alternative.me, Google News RSS."""
import json, urllib.request, urllib.error, ssl, time, datetime, sys

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0 Safari/537.36"
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def get(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            return r.read().decode("utf-8", "replace")
    except Exception as e:
        return "ERR: %s" % e

out = {}

# 1. Coinbase daily candles BTC-USD (last 300 days available)
cb = get("https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400")
if cb.startswith("ERR"):
    out["coinbase_err"] = cb
else:
    try:
        rows = json.loads(cb)
        # each: [time, low, high, open, close, volume]
        rows = sorted(rows, key=lambda r: r[0])
        out["cb_candles"] = [[int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5])] for r in rows[-45:]]
    except Exception as e:
        out["coinbase_err"] = "parse %s :: %s" % (e, cb[:200])

# 2. CoinGecko simple price
cgp = get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd&include_24hr_change=true&include_24hr_vol=true&include_market_cap=true")
out["coingecko"] = cgp[:1200] if not cgp.startswith("ERR") else cgp

# 3. CoinGecko global
cgg = get("https://api.coingecko.com/api/v3/global")
if not cgg.startswith("ERR"):
    try:
        g = json.loads(cgg)["data"]
        out["global"] = {
            "total_mcap_usd": g.get("total_market_cap", {}).get("usd"),
            "total_vol_usd": g.get("total_volume", {}).get("usd"),
            "mcap_change_24h": g.get("market_cap_change_percentage_24h_usd"),
            "btc_dom": g.get("market_cap_percentage", {}).get("btc"),
            "eth_dom": g.get("market_cap_percentage", {}).get("eth"),
            "eth_mcap": g.get("market_cap_percentage", {}).get("eth"),
        }
    except Exception as e:
        out["global_err"] = str(e) + " :: " + cgg[:200]
else:
    out["global_err"] = cgg

# 4. Fear & Greed
fg = get("https://api.alternative.me/fng/?limit=8")
if not fg.startswith("ERR"):
    try:
        d = json.loads(fg)["data"]
        out["fng"] = [{"v": x["value"], "c": x["value_classification"], "t": x["timestamp"]} for x in d]
    except Exception as e:
        out["fng_err"] = str(e)
else:
    out["fng_err"] = fg

# 5. OKX funding + OI
for name, url in [
    ("okx_funding", "https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USDT-SWAP"),
    ("okx_oi", "https://www.okx.com/api/v5/public/open-interest?instType=SWAP&instId=BTC-USDT-SWAP"),
    ("okx_tick", "https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT-SWAP"),
]:
    raw = get(url)
    try:
        out[name] = json.loads(raw)["data"]
    except Exception:
        out[name] = raw[:300]

# 6. Google News RSS
rss = get("https://news.google.com/rss/search?q=bitcoin+OR+crypto+when:1d&hl=en-US&gl=US&ceid=US:EN")
items = []
try:
    import re
    for m in re.findall(r"<item>(.*?)</item>", rss, re.S)[:14]:
        t = re.search(r"<title>(.*?)</title>", m, re.S)
        pd = re.search(r"<pubDate>(.*?)</pubDate>", m, re.S)
        src = re.search(r"<source[^>]*>(.*?)</source>", m, re.S)
        items.append({"t": (t.group(1) if t else "")[:180], "src": (src.group(1) if src else ""), "d": (pd.group(1) if pd else "")})
    out["news"] = items
except Exception as e:
    out["news_err"] = str(e) + " :: " + rss[:200]

print(json.dumps(out, indent=1))
