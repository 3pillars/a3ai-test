#!/usr/bin/env python3
"""
brave_search.py - key-free general web search via Brave's HTML endpoint.

WHY THIS EXISTS
  OpenClaw's built-in `web_search` tool is backed by DuckDuckGo, which has been
  hard-down (HTTP 202 anomaly/challenge page on every route: html GET, html POST,
  lite.duckduckgo.com, api.duckduckgo.com). A single web_search call aborts an
  entire cron run. As of 2026-12-09 this script is the working replacement.

  Brave's HTML endpoint is reachable from this machine and serves results
  server-rendered inside <div data-type="web"> blocks, so no browser is needed.
  No API key, no account, no cost.

USAGE
  python3 brave_search.py "query one" ["query two" ...] [--limit N] [--json] [--news]

  --news   use the Google News RSS route instead of Brave (news headlines only;
           this is the more reliable route for recent-news questions, and it is
           the route the daily automations should prefer for news).

OUTPUT
  default: human-readable lines "1. <title>\n   <url>\n   <snippet>"
  --json : JSON array of {title, url, snippet}

NOTES
  - Brave result links are /go/v1/<token> redirects; the real destination is
    resolved by fetching the interstitial, which carries the target as a plain
    href. That is fast (~0.1s) and is done concurrently with a thread pool.
  - Brave returns HTTP 429 when rate-limited; the script retries with backoff.
  - Exit codes: 0 = results found, 1 = no results / all routes failed.
"""

import argparse
import concurrent.futures
import html
import json
import re
import shutil
import subprocess
import sys
import time
import urllib.parse

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
BRAVE = "https://search.brave.com/search?q="
GNEWS = "https://news.google.com/rss/search?q="

TIMEOUT = 25
MAX_REDIRECT_RESOLVE = 12
RATE_LIMIT_WAIT = 20  # Brave 429s quickly when hit repeatedly; wait it out.


def fetch(url, retries=3, backoff=3.0):
    """
    GET a URL via curl. Retries on 429/5xx.

    NOTE: curl is mandatory here, not a preference. Brave fingerprints the
    client HTTP stack and returns HTTP 429 to Python's urllib for identical
    requests that curl answers with HTTP 200. Do not "simplify" this back to
    urllib -- it will silently return zero results.
    """
    if not shutil.which("curl"):
        return ""
    for attempt in range(retries):
        try:
            proc = subprocess.run(
                [
                    "curl", "-sS", "--compressed", "--max-time", str(TIMEOUT),
                    "-A", UA,
                    "-H", "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                    "-H", "Accept-Language: en-US,en;q=0.9",
                    "-w", "\\n__HTTP__%{http_code}",
                    url,
                ],
                capture_output=True, text=True, timeout=TIMEOUT + 5,
            )
        except Exception:  # noqa: BLE001
            if attempt < retries - 1:
                time.sleep(backoff * (attempt + 1))
                continue
            return ""

        out = proc.stdout or ""
        code = 0
        m = re.search(r"__HTTP__(\d{3})\s*$", out)
        if m:
            code = int(m.group(1))
            out = out[: m.start()]
        if code and code != 200:
            if code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                wait = RATE_LIMIT_WAIT if code == 429 else backoff * (attempt + 1)
                time.sleep(wait)
                continue
            return ""
        if out:
            return out
        if attempt < retries - 1:
            time.sleep(backoff * (attempt + 1))
    return ""


def _clean(fragment):
    text = html.unescape(re.sub(r"<[^>]+>", " ", fragment or ""))
    return " ".join(text.split())


def _resolve(token_link):
    """Resolve a Brave /go/v1/<token> redirect to its real destination."""
    if not token_link:
        return ""
    page = fetch("https://search.brave.com" + token_link, retries=1)
    for u in re.findall(r'href="(https?://[^"]+)"', page):
        if "brave.com" not in u and "bravecdn" not in u:
            return html.unescape(u)
    return ""


def brave_search(query, limit=10):
    raw = fetch(BRAVE + urllib.parse.quote_plus(query))
    if not raw:
        # Brave rate-limited or blocked. News RSS is the reliable fallback.
        return news_search(query, limit=limit)

    blocks = re.findall(
        r'<div[^>]*data-type="web"[^>]*>(.*?)(?=<div[^>]*data-type="web"|</main>)',
        raw,
        re.S,
    )

    parsed = []
    for b in blocks:
        tm = re.search(r'class="title[^"]*"[^>]*>(.*?)</div>', b, re.S)
        if not tm:
            tm = re.search(r'<span class="[^"]*title[^"]*">(.*?)</span>', b, re.S)
        title = _clean(tm.group(1)) if tm else ""
        if not title:
            continue

        sm = re.search(r'class="snippet-url[^"]*"[^>]*>(.*?)</div>', b, re.S)
        display = _clean(sm.group(1)) if sm else ""

        dm = re.search(r'class="snippet-description[^"]*"[^>]*>(.*?)</div>', b, re.S)
        snippet = _clean(dm.group(1)) if dm else ""

        lm = re.search(r'href="(/go/v1/[^"]+)"', b)
        token = lm.group(1) if lm else ""

        parsed.append({"title": title, "url": "", "snippet": snippet,
                       "display": display, "token": token})

        if len(parsed) >= limit:
            break

    # Resolve the real URLs concurrently.
    to_resolve = [p for p in parsed if p["token"]][:MAX_REDIRECT_RESOLVE]
    if to_resolve:
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            resolved = list(ex.map(lambda p: _resolve(p["token"]), to_resolve))
        for p, url in zip(to_resolve, resolved):
            p["url"] = url

    out = []
    for p in parsed:
        url = p["url"] or p["display"]
        if not url:
            continue
        out.append({"title": p["title"], "url": url, "snippet": p["snippet"]})
    return out


def news_search(query, limit=10):
    raw = fetch(
        GNEWS + urllib.parse.quote_plus(query) + "&hl=en-US&gl=US&ceid=US:en"
    )
    if not raw:
        return []
    items = re.findall(r"<item>(.*?)</item>", raw, re.S)
    out = []
    for it in items[:limit]:
        tm = re.search(r"<title>(.*?)</title>", it, re.S)
        lm = re.search(r"<link>(.*?)</link>", it, re.S)
        dm = re.search(r"<pubDate>(.*?)</pubDate>", it, re.S)
        sm = re.search(r"<source[^>]*>(.*?)</source>", it, re.S)
        if not tm:
            continue
        out.append(
            {
                "title": _clean(tm.group(1)),
                "url": _clean(lm.group(1)) if lm else "",
                "snippet": (
                    ("| " + _clean(sm.group(1)) + " " + _clean(dm.group(1))).strip()
                    if sm or dm
                    else ""
                ),
            }
        )
    return out


def main():
    ap = argparse.ArgumentParser(description="Key-free web search (Brave HTML) + Google News RSS.")
    ap.add_argument("queries", nargs="+")
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--news", action="store_true", help="use Google News RSS instead of Brave")
    args = ap.parse_args()

    runner = news_search if args.news else brave_search
    all_out = {}
    any_ok = False

    for q in args.queries:
        res = runner(q, limit=args.limit)
        if res:
            any_ok = True
        all_out[q] = res

    if args.json:
        print(json.dumps(all_out, indent=2, ensure_ascii=False))
    else:
        for q, res in all_out.items():
            print(f"=== {q} ({len(res)} results) ===")
            for i, r in enumerate(res, 1):
                print(f"{i}. {r['title']}")
                print(f"   {r['url']}")
                if r.get("snippet"):
                    print(f"   {r['snippet'][:200]}")
            if not res:
                print("   (no results)")
            print()

    sys.exit(0 if any_ok else 1)


if __name__ == "__main__":
    main()
