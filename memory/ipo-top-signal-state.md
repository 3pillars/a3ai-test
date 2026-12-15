# IPO Top-Signal Monitor — State

Last run: 2026-12-15 (Tue) 07:00 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-15 07:00: NO ALERT — nothing met rule (a)/(b)/(c).

- Anthropic: ALREADY TRADING since 2026-11-19 (priced 11-18 @ $83.00). 12-15 headlines: "Anthropic stock is 48% above its IPO price as shares unlock" (Opening Bell Daily 12-15 04:49 PT), "Banks That Underwrote Anthropic IPO Start Coverage With Buy Ratings" (12-15 05:15 PT), "SpaceX and Anthropic Mask a Tough Year for IPOs" (12-15 04:43 PT). The 303M-share lockup expiry (Tue 2026-12-15) was ALREADY recorded in the 12-11 state → not re-alerted (secondary-market supply event, not an IPO date/price/valuation). No new price range, no firm date, no new final valuation → no trigger.
- OpenAI: STILL NO PUBLIC S-1. 12-15 items: Chinese ad agencies enlisted to lift ChatGPT revenue ahead of IPO (NYT / 24-7 Wall St / Startup Fortune / Proactive, 12-15), 21Shares debuts OpenAI Pre-IPO ETP (12-15), 21Shares "OpenAI valuation: what $1.25 trillion asks investors to believe" (12-15) — the $1.25T figure is the ALREADY-KNOWN reported valuation, not a new confirmation — "Is the AI IPO Boom Fading? OpenAI and DeepSeek Will Test It in 2027" (Yahoo 12-15). Window remains H1 2027 (BI 12-11, TradingView 12-12, Incrypted 12-14). No public S-1, no firm date → no trigger.
- SpaceX: no new catalyst in the 12-15 feeds (only "SpaceX and Anthropic Mask a Tough Year for IPOs" commentary). Main 180-day lockup already expired 2026-12-08 (flagged 12-07); Musk tranche 2027-06-12. No earnings-date 8-K. Price $148.65 (+1.16%) = not an extreme move → no trigger. Still watching the $44B Nvidia processor deal for a confirming 8-K (only Form 4 so far).

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- Trading since 2026-06-12 @ $135 IPO price. Last price 2026-12-15: $148.65 (+1.16%).
- LOCKUP: main 180-day expired after close 2026-12-08 (~797.6M shares). Flagged 2026-12-07 → NOT new. Musk tranche 2027-06-12. No further unlock inside window.
- EDGAR latest: 2026-12-11 4 0001104659-26-136663
2026-12-07 8-K 0001628280-26-077534
2026-12-04 8-K 0001628280-26-077444
2026-11-16 SCHEDULE 13G/A 0001213900-26-120715
2026-11-13 SCHEDULE 13G/A 0001426012-26-000007
2026-11-06 8-K 0001628280-26-071689
- Rule (c) status: no extreme move, no new lockup, no earnings date. Nothing new.

## Anthropic (ANT, Nasdaq) — CIK 2130357
- ALREADY TRADING since 2026-11-19, priced 11-18 @ $83.00 (424B4 11-19), ~$8.1B raise. Last price 2026-12-15: $148.65 (+1.16%).
- EDGAR 2130357 latest: 2026-12-01 4 0002158002-26-000003
2026-11-25 8-K 0001628280-26-075973
2026-11-23 4 0001997244-26-000005
2026-11-23 4 0001221820-26-000005
2026-11-23 4 0002158120-26-000003
2026-11-23 4 0002157947-26-000004
- No new prospectus/amendment → no new price range or final valuation.
- 12-15 items (no trigger): lockup-expiry-day coverage (48% above IPO price), underwriting banks launch coverage with Buy ratings, "Mask a Tough Year for IPOs" piece.
- Prior items already logged: analyst initiations (BMO $150, Jefferies/Thill $165 top pick 12-14), Russell reshuffle (12-11), Amodei catastrophic-risk assessment (12-11), Tom Brown gifting shares (12-11), $60B cash-burn forecast (12-14), Nasdaq-100 inclusion effective ~12-21, quiet-period end / coverage launch, "valuation ceiling" strategist piece (12-08), Reuters exclusive: 5 US state leaders want to delay ANT index entry (12-08).

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). No firm date. H1 2027 remains the reported window.
- 12-15 items (no trigger): Chinese ad firms (3 named) for ChatGPT overseas ads ahead of IPO; 21Shares OpenAI Pre-IPO ETP + valuation note ($1.25T = already known); "Is the AI IPO Boom Fading?"; NYT on private-startup wealth effect.
- Carried forward: funding target cut to ~$20B at ~$1.25T valuation (FT/Reuters 12-01); Nov revenue ~20% short of internal targets (WSJ/CNBC/Guardian 12-04); "North Star" revenue memo (Bloomberg 12-04); CFO Friar trust/monetization (Axios 12-04); OpenAI staffing IPO roles at $325K salaries (BI 12-10); Brockman: IPO most likely 2027 (12-10); reports OpenAI looking for a replacement for Sam Altman (12-10); DeepSeek $250B Shanghai IPO (12-10); Nscale pushed IPO to 2027 (Bloomberg 12-03).

## Market / melt-up context (2026-12-15 07:00 PT pre-market)
- SPCX $148.65 (+1.16%); ANT $128.495 (+4.29%); SMH $416.44 (+0.38%).
- Still NOT a melt-up extension: SMH remains far below ~$672 52wH; tape in distribution phase, not euphoria extension. Framing stays "distribution".
- Positioning reminder: defensive (trim, tighten stops, raise cash); do NOT chase.

## Notes / tooling
- 2026-12-15 07:00: Google News RSS only (14d, 3 queries in one exec loop: Anthropic IPO / OpenAI IPO / SpaceX lockup expiry). All three returned usable items (42 / 100 / 100). No 429.
- web_search (DuckDuckGo) still unreliable → not used.
- WORKING quote source: Nasdaq REST api "https://api.nasdaq.com/api/quote/<SYM>/info?assetclass=stocks" (ETFs: assetclass=etf).
- EDGAR: "https://data.sec.gov/submissions/CIK##########.json" with browser UA; latest filings list gives quick new-filing check.
