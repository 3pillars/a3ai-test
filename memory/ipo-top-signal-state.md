# IPO Top-Signal Monitor — State

Last run: 2026-12-14 (Mon) 16:40 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-14 16:40: NO ALERT — nothing met rule (a)/(b)/(c).
- Anthropic: already trading since 2026-11-19. 12-14 headlines = analyst initiations (BMO $150 PT, Jefferies/Brent Thill $165 top pick), "shares fall/rise ahead of Tuesday's IPO lockup expiry" (303M shares), quiet-period end / Wall Street goes all-in, Nasdaq-100/QQQ inclusion effective ~12-21, Motley Fool "Dec. 15 could be a huge day". NO new price range, NO firm date, NO new final valuation → no trigger. The 303M-share lockup event (Tue 2026-12-15) was already recorded in the 2026-12-11 state → secondary-market supply event, not an IPO date/price/valuation → no trigger.
- OpenAI: STILL no public S-1. 12-14 items = Bloomberg "OpenAI IPO Tops Wall Street's Wish List After Blockbuster Year", BI "Investors... racing for the exit", Motley Fool/Nasdaq "Could Be the Biggest IPO of 2027", The Decoder "misses nearly all November targets while still eyeing a 2027 IPO". BI 12-11 "eyes early 2027 IPO" = window, not a firm date. No trigger.
- SpaceX: SPCX $146.01 (-0.58% on 12-14), ~8% above $135 IPO price. Not an extreme move. No new lockup (main 180-day already expired 2026-12-08, flagged 12-07; Musk tranche 2027-06-12). No FY2026 earnings date announced. 12-14 "closes $44 billion Nvidia processor deal" appears in TradingView/other weekly recaps but there is NO corresponding EDGAR 8-K after 2026-12-07 (only Form 4 on 12-11) and it is not one of rule (c)'s enumerated triggers (lockup expiry / first earnings / extreme move) → not alerted; keep an eye out if an 8-K appears.

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- Trading since 2026-06-12 @ $135 IPO price. Last price 2026-12-14: $146.01 (-0.58%).
- LOCKUP: main 180-day expired after close 2026-12-08 (~797.6M shares / ~$105.8B freed). Flagged 2026-12-07 → NOT new. Musk tranche 2027-06-12. No further unlock inside window.
- EDGAR latest: Form 4 2026-12-11, 8-K 2026-12-07 (merger termination), 8-K 2026-12-04, 8-K 2026-11-06. No earnings-date 8-K yet.
- Rule (c) status: no extreme move, no new lockup, no earnings date. Nothing new.

## Anthropic (ANT, Nasdaq) — CIK 2130357
- ALREADY TRADING since 2026-11-19. Priced 11-18 @ $83.00 (424B4 11-19), ~$8.1B raise. Last price 2026-12-14: $125.54 (+1.98%) — new post-IPO highs area, ~+51% vs IPO price.
- EDGAR 2130357 latest: Form 4 2026-12-01, 8-K 2026-11-25, 424B4/FWP/S-8 2026-11-19. No new prospectus/amendment → no new price range or final valuation.
- 12-14 items (no trigger): BMO initiates at $150 PT; Jefferies (Brent Thill) top pick $165; lockup-expiry-day coverage (303M shares, expires Tue 2026-12-15 — already recorded 12-11); Wall Street coverage launch as quiet period ends; QQQ/Nasdaq-100 inclusion effective ~12-21; Business Insider "Wall Street's bullish Anthropic coverage"; Is Anthropic Overvalued (Yahoo 12-14); The Defiant "Shares Rebound Ahead of IPO Lockup Release".
- Prior 12-11/12-12 items already logged: Reuters Russell reshuffle (12-11), Reuters Amodei catastrophic-risk assessment (12-11), Tom Brown gifting shares to ~20M kids (Axios/Fortune 12-11), revenue-is-the-metric VC piece (12-13), AI model hiding reasoning (12-14).

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). No firm date. 2027 (early 2027) remains the reported window — BI 12-11, The Decoder 12-12, Brockman 12-09/12-10.
- 12-14 items (no trigger): Bloomberg "OpenAI IPO Tops Wall Street's Wish List After Blockbuster Year"; BI "Investors... racing for the exit"; Motley Fool + Nasdaq "OpenAI Could Be the Biggest IPO of 2027"; The Decoder "misses nearly all November targets while still eyeing a 2027 IPO".
- Carried forward: funding target cut to ~$20B at ~$1.25T valuation (FT/Reuters 12-01); Nov revenue ~20% short of internal targets (WSJ/CNBC/Guardian 12-04) → AI/chip/neocloud sell-off; CFO Friar trust/monetization (Axios 12-04); "North Star" revenue memo (Bloomberg 12-04); "lean into the pressures" (CNBC 12-04); Crunchbase/Barron's 2027 watchlists; DeepSeek $250B Shanghai IPO (competitor, 12-10); Nscale pushed IPO to 2027 (Bloomberg 12-03).

## Market / melt-up context (as of 2026-12-14 19:37 ET quotes)
- SPCX $146.01 (-0.58%); ANT $125.54 (+1.98%); SMH $419.75 (+1.23%).
- Still NOT a melt-up extension: SMH remains far below ~$672 52wH (~-38%); tape in distribution phase, not euphoria extension. Framing stays "distribution".
- Positioning reminder: defensive (trim, tighten stops, raise cash); do NOT chase.

## Notes / tooling
- 2026-12-14 16:40: web_search (DuckDuckGo) still unreliable → used Google News RSS only (14d, 3 queries in one exec: Anthropic IPO / OpenAI IPO / SpaceX lockup expiry). All three returned usable items.
- Google News RSS rate-limits (HTTP 429) on rapid successive requests → fetch sequentially with sleep between queries; the 3-query loop in one exec worked this run (no 429).
- Google News RSS redirect links do NOT resolve via curl → use headlines/titles; pair with Nasdaq REST quote API + SEC EDGAR submissions API (CIK 1181412, 2130357) when price/filing detail is needed.
- WORKING quote source: Nasdaq REST api "https://api.nasdaq.com/api/quote/<SYM>/info?assetclass=stocks" (ETFs: assetclass=etf). keyStats.52wH empty → use lastSalePrice + percentageChange.
- EDGAR: "https://data.sec.gov/submissions/CIK##########.json" with browser UA; latest filings list gives quick new-filing check.
