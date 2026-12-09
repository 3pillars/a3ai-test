# IPO Top-Signal Monitor — State

Last run: 2026-12-09 (Wed) 07:05 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-09: NO ALERT — nothing met rule (a)/(b)/(c). Anthropic already trading (since 11-19); no new price range/firm date/final valuation. OpenAI still no public S-1. SpaceX: Dec 8 lockup expiry passed, no extreme move (+0.36%).

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- Trading 2026-12-09 ~07:05 PT: $135.61, +0.36% (recovered back to ~IPO price $135). No extreme move → no rule (c).
- LOCKUP: main 180-day expired after close 2026-12-08 (first fully-unlocked session 12-09). ~800M shares / ~$105.8B freed. Already flagged 12-07 → not new. Musk tranche 2027-06-12.
- EDGAR: NO new filings since 8-K 2026-12-07 (0001628280-26-077534, Tesla merger discontinued). Latest: 8-K 12-04 (Apollo GPU lease ~$51.3B), 13G/A 11-16.
- No Q4/FY2026 earnings date announced yet (Q3 print was 2026-10-20; ABC article on "first-ever earnings report" is retrospective). Watch for earnings-date announcement.

## Anthropic (ANT, Nasdaq) — CIK 2130357
- Already trading since 2026-11-19 (priced 11-18 @ $83.00, ~$8.1B/$81B raise). 2026-12-09: $117.92, +0.96% (~+42% vs $83). Near all-time area; Barron's "Why Anthropic Stock Could Hit Some Trouble Above $120".
- Dec 21 Nasdaq-100 inclusion still on track; five-state push to delay (Reuters exclusive 12-08) unresolved — affects index timing, not an IPO date/price → no rule (b).
- Dec 14 referenced repeatedly in media ("Should You Buy ANT Before Dec. 14?") — appears to be a lock-up/dates milestone, NOT a new IPO date/price/valuation → no trigger.
- Headline "$1.7 Trillion Value" = current market cap at $118, not a new final IPO valuation → no trigger.
- EDGAR: last filing 2026-12-01 (Form 4); then 8-K 11-25, 424B4/FWP 11-19. No new S-1/424B amendments.
- Other: Claude encryption curbs announcement (small headline); CFO sold $75M stock; $1B California income tax boost; $107B "raised" references = IPO proceeds recap.

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). 12-08/09: WSJ revenue misses internal targets, ~$50B revenue wall, funding target cut to ~$20B, valuation ~$1.25T, IPO delayed to 2027; Brockman: 2027 "most likely"; AI/neocloud/chip stocks sold off on the revenue-miss report. No firm date, no public filing → no rule (a)/(b).

## Market / melt-up context (2026-12-09 ~07:05 PT / pre-market-open quotes)
- SPCX 135.61 (+0.36%); ANT 117.92 (+0.96%); TSLA 357.40 (-2.00%); NVDA 131.89 (+1.56%); SMH 430.87 (+1.88%); QQQ 653.93 (+0.65%); SPY 726.89 (+0.35%).
- Still NOT a melt-up extension: SMH ~-36% off 52wH (~672), QQQ/SPY flat. Broad tape remains de-risking/drawdown phase → framing stays "distribution", not euphoria extension.
- Positioning reminder: defensive (trim, tighten stops, raise cash); do NOT chase.

## Notes / tooling
- 2026-12-09: web_search (DuckDuckGo) provider_error on ALL 3 queries (7th consecutive day) → fell back to Google News RSS (14d/7d/5d/3d/1d windows) + SEC EDGAR submissions API (CIK 1181412, CIK 2130357).
- WORKING quote source: Nasdaq REST api "https://api.nasdaq.com/api/quote/<SYM>/info?assetclass=stocks|etf" with browser UA (keyStats.52wH field empty → use lastSalePrice + percentageChange).
- Yahoo v8 chart 429; stooq 404; stockanalysis 400; CNBC blocked.
- Google News RSS redirect links do NOT resolve via curl (empty body) → use headlines/titles + EDGAR + Nasdaq API.
