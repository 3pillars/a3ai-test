# IPO Top-Signal Monitor — State

Last run: 2026-12-09 (Wed) 09:35 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-09 09:35: NO ALERT — nothing met rule (a)/(b)/(c). Anthropic already trading (since 2026-11-19); no new price range / firm date / final valuation. OpenAI still no public S-1; 12-09 headlines = Brockman "2027 most likely", revenue/North Star memos, funding cut to ~$20B — no firm date. SpaceX: Dec 8 lockup expiry passed, +1.16% intraday = no extreme move, no new 8-K (latest 8-K 2026-12-07).

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- Trading 2026-12-09 ~09:35 PT: $136.70, +1.16%. Above IPO price $135. No extreme move → no rule (c).
- LOCKUP: main 180-day expired after close 2026-12-08; ~797.6M shares / ~$105.8B freed. Already flagged 12-07 → not new. Musk tranche 2027-06-12. No follow-on unlock inside 14d RSS window.
- No FY2026 earnings date announced. No new EDGAR filing since 8-K 2026-12-07 (merger termination).
- Only new headline tier: "Key Information You Need to Know About SpaceX Stock Lockup Expiry" (12-09), GuruFocus/ Motley Fool lockup explainers — commentary, not a new catalyst.

## Anthropic (ANT, Nasdaq) — CIK 2130357
- Trading 2026-12-09 ~09:35 PT: $120.05, +2.78%. Priced 11-18 @ $83.00 (424B4 11-19), ~$8.1B raise, trading since 11-19.
- No new EDGAR filings since 2026-12-01 Form 4 (last IPO-related: 424B4 / FWP / S-1/A 11-18-19).
- Dec 21 Nasdaq-100 inclusion (fast-entry rules) — index mechanics, not an IPO date/price/valuation → no trigger. Five-state push to delay unresolved.
- Dec 14 = post-IPO lockup/secondary milestone ("moment of truth nears as waiting period ends", 12-09) — NOT a new IPO date/price/valuation → no trigger.
- "$1.7T value" / "valuation ceiling above $120" = current market cap & strategist commentary, not new final IPO valuation → no trigger.

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). 12-09: Fortune / Startup Fortune — Greg Brockman says 2027 is "most likely" IPO year. Other 12-04→12-09 items: revenue as "North Star" (Bloomberg), telling staff to "lean into the pressures" of being public (CNBC), CFO on trust/monetization (Axios), Q4 revenue miss → AI/chip/neocloud sell-off (WSJ/CNBC/Guardian), funding target cut to ~$20B at ~$1.25T valuation (FT), Barron's "IPOs to watch in 2027". No public filing, no firm date → no rule (a)/(b).

## Market / melt-up context (2026-12-09 ~09:35 PT)
- SPCX 136.70 (+1.16%); ANT 120.05 (+2.78%); SMH 430.42 (+1.78%); QQQ 651.18 (+0.22%).
- Still NOT a melt-up extension: SMH ~-36% off 52wH (~672); broad tape in distribution phase, not euphoria extension. Framing stays "distribution", not euphoria extension.
- Positioning reminder: defensive (trim, tighten stops, raise cash); do NOT chase.

## Notes / tooling
- 2026-12-09 09:35: web_search (DuckDuckGo) still unreliable → used Google News RSS (14d, 3 queries: Anthropic IPO / OpenAI IPO / SpaceX lockup expiry) + Nasdaq REST quote API + SEC EDGAR submissions API (CIK 1181412, 2130357) + EDGAR company search for OpenAI S-1. All in 5 tool calls.
- WORKING quote source: Nasdaq REST api "https://api.nasdaq.com/api/quote/<SYM>/info?assetclass=stocks" (ETFs: assetclass=etf). keyStats.52wH empty → use lastSalePrice + percentageChange.
- Google News RSS redirect links do NOT resolve via curl → use headlines/titles + EDGAR + Nasdaq API.
