# IPO Top-Signal Monitor — State

Last run: 2026-12-11 (Fri) 07:05 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-11 07:05: NO ALERT — nothing met rule (a)/(b)/(c). Anthropic already trading since 2026-11-19; new headlines (Dec 14 303M-share secondary/lockup piece 12-10, Motley Fool "up 46% from IPO" 12-10, oversubscription explainer 12-11, AI Drama 12-09, valuation-ceiling strategist 12-08, Nasdaq-100 spot 12-04) are all commentary/secondary-market — no new price range, firm date, or final valuation. EDGAR 2130357 shows no new IPO-related filing since 8-K 2026-11-25 / Form 4 2026-12-01 (424B4/FWP/S-8 11-19 = final prospectus already out). OpenAI still NO public S-1; 12-10/12-11 items = Business Insider IPO staffing (payroll roles), "How Well is OpenAI Positioned for a Potential IPO in 2027?" (Yahoo 12-11), Brockman 2027 confirmation (The Next Web 12-10), "looking for replacement for Sam Altman" (12-10) — no firm date, no public filing. SpaceX: no extreme move (SPCX $138.12, -0.79% on 12-11 pull); no new EDGAR filing since 8-K 2026-12-07; lockup already flagged 12-07 and expired 12-08 — no new catalyst.

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- Trading since 2026-06-12 @ $135 IPO price. Last price seen 2026-12-11: $138.12 (-0.79%). Vol ~15.3M.
- LOCKUP: main 180-day expired after close 2026-12-08 (~797.6M shares / ~$105.8B freed). Already flagged 2026-12-07 → NOT new. Musk tranche 2027-06-12. No further unlock inside window. (Reuters-era coverage 12-08/12-10 is retrospective on the same event.)
- No FY2026 earnings date announced. No new EDGAR filing since 8-K 2026-12-07 (merger termination); 8-K 2026-12-04 also known.
- Rule (c) status: no extreme move; 12-10 headline +2.11% post-lockup = not extreme. Nothing new 12-11.

## Anthropic (ANT, Nasdaq) — CIK 2130357
- ALREADY TRADING since 2026-11-19. Priced 11-18 @ $83.00 (424B4 11-19), ~$8.1B raise. Last price seen 2026-12-11: $117.36 (+0.99%). Dec 03 record high ~$120+; up ~46% from IPO price as of 12-10.
- EDGAR 2130357 latest: Form 4 2026-12-01, 8-K 2026-11-25, 424B4/FWP/S-8 2026-11-19. No new prospectus/amendment → no new price range or final valuation.
- Dec 14 secondary/lockup milestone (~303M shares) already recorded; it is a secondary-market supply event, NOT an IPO date/price/valuation → no trigger.
- Other items (no trigger): Nasdaq-100 inclusion confirmed (Reuters 12-04, fast entry effective ~12-21), "valuation ceiling above $120" strategist (12-08), oversubscription explainer (12-11 investingLive), Motley Fool "up 46%" (12-10), Fair Observer AI Drama (12-09), Fortune two-horse race (12-04).

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). No firm date. 2027 remains the stated window (Brockman, 12-09/12-10).
- 12-10/12-11 items (no trigger): Business Insider IPO-process staffing with $325k roles (12-10); Yahoo "How Well is OpenAI Positioned for a Potential IPO in 2027?" (12-11); The Next Web Brockman 2027 (12-10); Yahoo "looking for replacement for Sam Altman" (12-10); Yahoo "leaping blind into its IPO" (12-05).
- Carried forward: funding target cut to ~$20B at ~$1.25T valuation (FT/Reuters 12-01); Nov revenue ~20% short of internal targets (WSJ/CNBC/Guardian 12-04) → AI/chip/neocloud sell-off; CFO Friar trust/monetization (Axios 12-04); "North Star" revenue memo (Bloomberg 12-04); "lean into the pressures" (CNBC 12-04); Barron's/Crunchbase 2027 watchlists (12-07/12-01); DeepSeek $250B IPO (competitor, 12-10).

## Market / melt-up context (as of 2026-12-11, quotes pulled 12-11 pre-market/last sale)
- SPCX 138.12 (-0.79%); ANT 117.36 (+0.99%); SMH 415.98 (+0.60%); QQQ 633.43 (+0.13%).
- Still NOT a melt-up extension: SMH ~-38% off 52wH (~672); tape in distribution phase, not euphoria extension. Framing stays "distribution", not euphoria extension.
- Positioning reminder: defensive (trim, tighten stops, raise cash); do NOT chase.

## Notes / tooling
- 2026-12-11 07:05: web_search (DuckDuckGo) still unreliable → used Google News RSS only (14d, 3 queries in one exec: Anthropic IPO / OpenAI IPO / SpaceX lockup expiry). All three returned usable items (100/100/45).
- Google News RSS rate-limits (HTTP 429) on rapid successive requests → fetch sequentially with sleep between queries; the 3-query loop in one exec worked this run (no 429).
- Google News RSS redirect links do NOT resolve via curl → use headlines/titles; pair with Nasdaq REST quote API + SEC EDGAR submissions API (CIK 1181412, 2130357) when price/filing detail is needed.
- WORKING quote source: Nasdaq REST api "https://api.nasdaq.com/api/quote/<SYM>/info?assetclass=stocks" (ETFs: assetclass=etf). keyStats.52wH empty → use lastSalePrice + percentageChange.
- EDGAR: "https://data.sec.gov/submissions/CIK##########.json" with browser UA; latest filings list gives quick new-filing check.
