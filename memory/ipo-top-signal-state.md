# IPO Top-Signal Monitor — State

Last run: 2026-12-10 (Thu) 07:05 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-10 07:05: NO ALERT — nothing met rule (a)/(b)/(c). Anthropic already trading since 2026-11-19, no new price range / firm date / final valuation (new headlines = oversubscription explainer, Nasdaq-100 spot, valuation-ceiling strategist chatter — all commentary). OpenAI still NO public S-1; 12-10 headline = "DeepSeek's $250B IPO threatens OpenAI" (different company) + 2027 talk; no firm date. SpaceX: no extreme move (12-10 headline: +2.11% after lockup expiry and halted Tesla merger talks); no new 8-K reported.

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- Trading since 2026-06-12 @ $135 IPO price. Last price seen 2026-12-09 ~09:35 PT: $136.70 (+1.16%). 12-10 headline: SPCX +2.11% after lockup expiry & halted Tesla merger talks → no extreme move → no rule (c).
- LOCKUP: main 180-day expired after close 2026-12-08 (~797.6M shares / ~$105.8B freed). Already flagged 2026-12-07 → NOT new. Musk tranche 2027-06-12. No further unlock inside window.
- No FY2026 earnings date announced. No new EDGAR filing known since 8-K 2026-12-07 (merger termination).
- RSS tier for 12-10 is all lockup-expiry commentary (GuruFocus, JournalArta, Wisevoter, StockStir) → no new catalyst.

## Anthropic (ANT, Nasdaq) — CIK 2130357
- ALREADY TRADING since 2026-11-19. Priced 11-18 @ $83.00 (424B4 11-19), ~$8.1B raise. Last price seen 2026-12-09: $120.05 (+2.78%). Dec 03 record high ~$120+.
- New 12-10 item: "Anthropic IPO six times oversubscribed: what retail investors can realistically expect" (investingLive) — retrospective, no new date/price/valuation → no trigger.
- Other recent items (already noted): Nasdaq-100 inclusion confirmed (Reuters 12-04; fast-entry effective ~12-21 — index mechanics, no trigger); "valuation ceiling above $120" strategist piece (12-08) = commentary, no trigger; Dec 14 post-IPO lockup/secondary milestone (not an IPO date/price/valuation → no trigger).
- No new IPO-related EDGAR filings known since Form 4 2026-12-01 (last IPO-related: 424B4/FWP/S-1/A 11-18/19).

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). No firm date.
- 12-10 new item: "DeepSeek's $250 Billion IPO Threatens OpenAI" (24/7 Wall St.) — competitor, not an OpenAI date/price/valuation → no trigger.
- Other 12-04→12-10 items (already noted): Brockman "2027 most likely" (Fortune, Startup Fortune 12-09); revenue North Star memo (Bloomberg); "lean into the pressures" of being public (CNBC); CFO Friar trust/monetization (Axios); Nov revenue ~20% short of internal targets → AI/chip/neocloud sell-off (WSJ/CNBC/Guardian); funding target cut to ~$20B at ~$1.25T valuation (FT/Reuters); Barron's "IPOs to watch in 2027".

## Market / melt-up context (as of 2026-12-10, quotes last pulled 12-09)
- SPCX 136.70 (+1.16%); ANT 120.05 (+2.78%); SMH 430.42 (+1.78%); QQQ 651.18 (+0.22%).
- Still NOT a melt-up extension: SMH ~-36% off 52wH (~672); tape in distribution phase, not euphoria extension. Framing stays "distribution", not euphoria extension.
- Positioning reminder: defensive (trim, tighten stops, raise cash); do NOT chase.

## Notes / tooling
- 2026-12-10 07:05: web_search (DuckDuckGo) still unreliable → used Google News RSS only (14d, 3 queries: Anthropic IPO / OpenAI IPO / SpaceX lockup expiry). Google News RSS rate-limits (HTTP 429) on rapid successive requests → fetch sequentially with retry/sleep between queries; a naive 3-curl loop in one exec can 429.
- Python urllib with a browser User-Agent worked; retries with ~8s sleep succeeded.
- Google News RSS redirect links do NOT resolve via curl → use headlines/titles; pair with Nasdaq REST quote API + SEC EDGAR submissions API (CIK 1181412, 2130357) when price/filing detail is needed.
- WORKING quote source: Nasdaq REST api "https://api.nasdaq.com/api/quote/<SYM>/info?assetclass=stocks" (ETFs: assetclass=etf). keyStats.52wH empty → use lastSalePrice + percentageChange.
