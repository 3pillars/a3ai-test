# IPO Top-Signal Monitor — State

Last run: 2026-12-16 (Wed) 07:00 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-16 07:00: NO ALERT — nothing met rule (a)/(b)/(c). No Telegram message sent.

## 2026-12-16 findings (from Google News RSS, 14d window)
- Anthropic: ALREADY TRADING since 2026-11-19 (priced 11-18 @ $83.00, ~$8.1B raise). Only new item today: "New Unicorns Hit A 2026 Low In November As Anthropic's IPO Took Nearly $1T Off The Leaderboard" (Crunchbase News, 12-16 04:00 PT) = commentary on private-company valuation rankings, NOT an IPO date/price/valuation event.
  New since the 12-15 07:00 run, all non-trigger: "Anthropic stock jumps to record intraday high as more analysts set lofty targets" (Yahoo 12-15 09:55 PT); IBD "Anthropic Stock Climbs As First IPO Lockup Period Expires" (12-15 13:11 PT) — the 303M-share lockup expiry was ALREADY recorded in the 12-11 state, NOT re-alerted; MarketWatch 12-14 "post-IPO quiet period is over… how Wall Street banks are valuing the AI giant" (no new price range); analyst initiations (BMO $150, Jefferies/Thill $165 top pick) already logged 12-14; Nasdaq-100 inclusion effective ~12-21 already logged 12-03; Reuters 12-14 "Anthropic rises as bullish Wall St calls help offset lockup expiry concerns".
  No new prospectus/amendment on EDGAR (see verification block) → no new price range, no firm date, no new final valuation. NO TRIGGER.
- OpenAI: STILL NO PUBLIC S-1, no firm date. New since last run: "Direxion Files for a Pre-IPO OpenAI ETF Using Futures" (12-15 15:34 PT); ProShares weighing pre-IPO ETFs tied to OpenAI (12-14); "OpenAI IPO Tops Wall Street's Wish List After Blockbuster Year" (Bloomberg Law 12-14) = pipeline ranking, not a date; "OpenAI Reportedly Eyes IPO In First Half Of 2027" (12-11) = already-known H1 2027 window, unchanged; $1.25T figure (21Shares 12-15) = already-known valuation, not a new confirmation; 21Shares OpenAI Pre-IPO ETP (12-15). NO TRIGGER.
- SpaceX: no new catalyst. TradingView weekly recap 12-14: SpaceX "ends Tesla merger talks and closes $44 billion Nvidia processor deal" — the $44B Nvidia deal was ALREADY in the state (watching for a confirming 8-K; only Form 4 so far). Zacks 12-14 "SpaceX Shows Relative Strength as Lockup Pressure Subsides" = not an extreme move. Main 180-day lockup already expired 12-08 (flagged 12-07); Musk tranche 2027-06-12; no further unlock inside window. No earnings-date 8-K (see verification block). NO TRIGGER.

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- Trading since 2026-06-12 @ $135 IPO price. Last known close 2026-12-15: $148.65 (+1.16%). Fresh quote in verification block below.
- LOCKUP: main 180-day expired after close 2026-12-08 (~797.6M shares). Flagged 2026-12-07 → NOT new. Musk tranche 2027-06-12. No further unlock inside window.
- Tesla merger talks terminated (8-K 12-07) → alerted 12-07. $44B Nvidia processor deal = Form 4 only so far, still watching for a confirming 8-K.
- Rule (c) status 2026-12-16: no extreme move, no new lockup, no earnings date. Nothing new.

## Anthropic (ANT, Nasdaq) — CIK 2130357
- ALREADY TRADING since 2026-11-19, priced 11-18 @ $83.00 (424B4 11-19), ~$8.1B raise. Last known close 2026-12-15: $128.495 (+4.29%). Fresh quote in verification block below.
- EDGAR latest as of 12-15: 2026-12-01 4 (0002158002-26-000003), 2026-11-25 8-K (0001628280-26-075973), several 2026-11-23 Form 4s. No new prospectus/amendment → no new price range or final valuation.
- 303M-share lockup expiry occurred 2026-12-15 — recorded since the 12-11 state, NOT re-alerted.
- Carried forward (already logged): analyst initiations, Russell reshuffle 12-11, Amodei risk piece 12-11, $60B cash-burn forecast 12-14, Nasdaq-100 inclusion effective ~12-21, post-IPO quiet period ended 12-14, "valuation ceiling" strategist piece 12-08, Reuters exclusive on 5 US state leaders wanting to delay ANT index entry 12-08, NY $7.5B windfall (Fortune 12-14), Anthropic IPO $1B California tax boost (Bloomberg 12-04), Anthropic vs SpaceX "which IPO to own" (Nasdaq 12-15).

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). No firm date. H1 2027 remains the reported window (BI 12-11, Yahoo 12-12, Incrypted 12-14) — unchanged.
- Carried forward: funding target cut to ~$20B at ~$1.25T (FT/Reuters 12-01); Nov revenue ~20% short of internal targets (WSJ/CNBC/Guardian 12-04); "North Star" revenue memo (Bloomberg 12-04); CFO Friar trust/monetization (Axios 12-04); IPO staffing roles at $325K salaries (BI 12-10); Brockman: IPO most likely 2027 (12-10); search for a Sam Altman replacement (12-10); DeepSeek $250B Shanghai IPO (12-10); Nscale pushed IPO to 2027 (Bloomberg 12-03); Chinese ad agencies for ChatGPT overseas ads (NYT/24-7 Wall St/Proactive 12-15); named CMO Georgie Jeffreys (AI Weekly 12-11); Microsoft stock as OpenAI-IPO proxy (12-15); "AI IPO boom fading?" (12-15).

## Market / melt-up context
- Latest close 2026-12-15: SPCX $148.65 (+1.16%); ANT $128.495 (+4.29%); SMH $416.44 (+0.38%). Fresh quotes in verification block below.
- Still NOT a melt-up extension: SMH far below ~$672 52wH; tape in distribution phase, not euphoria extension. Framing stays "distribution".
- Positioning reminder: defensive (trim, tighten stops, raise cash); do NOT chase.

## Notes / tooling
- 2026-12-16 07:00: Google News RSS only for the news step (14d; 3 queries in one exec: Anthropic IPO / OpenAI IPO / SpaceX lockup expiry). Item counts: 100 / 100 / 47. No 429.
- web_search (DuckDuckGo) still unreliable → not used.
- WORKING quote source: Nasdaq REST api "https://api.nasdaq.com/api/quote/<SYM>/info?assetclass=stocks" (ETFs: assetclass=etf).
- EDGAR: "https://data.sec.gov/submissions/CIK##########.json" with browser UA; latest filings list gives quick new-filing check.
- Note: an early code-mode call in this run failed ("tools is not defined" in the guest sandbox) and one native exec call failed schema validation (required "code" arg) before the tool surface was understood; no work was lost.


--- VERIFICATION RAW (2026-12-16 07:00 PT) ---
QUOTE SPCX:
last= $148.6351 chg= -0.41% status= U.S. Trading Session
QUOTE ANT:
last= $132.75 chg= +2.73% status= U.S. Trading Session
QUOTE SMH:
last= $424.96 chg= +3.76% status= U.S. Trading Session
EDGAR SPCX CIK1181412:
2026-12-11 4 0001104659-26-136663 xslF345X06/tm2631805-1_4seq1.xml
(filings since 2026-12-10: 1 )
EDGAR ANT CIK2130357:
(filings since 2026-12-10: 0 )
EDGAR COMPANY-SEARCH openai:
