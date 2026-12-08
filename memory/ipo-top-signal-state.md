# IPO Top-Signal Monitor — State

Last run: 2026-12-08 (Tue) 07:05 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-08: NO ALERT — nothing met rule (a)/(b)/(c). New but non-qualifying item: Reuters exclusive 12-08 (five US state leaders want to delay Anthropic's index entry, citing SpaceX volatility) — affects index inclusion timing, NOT an IPO date/price/valuation, so no trigger.

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- Still trading. Price 2026-12-08 ~10:04 ET: $130.745, +1.99% vs 12-07 close. No extreme move (not a rule-c trigger).
- 8-K 2026-12-07 (acc 0001628280-26-077534, Item 8.01, CFO Bret Johnsen): Tesla merger evaluation DISCONTINUED — no agreement on price/terms, special committee dissolved, SpaceX stays standalone (Reuters/WSJ/NYT/CNBC/Bloomberg 12-07). Already alerted 12-07 — do not re-alert.
- LOCKUP: main 180-day expires AFTER CLOSE TODAY Tue 2026-12-08 → Wed 12-09 is the first fully-unlocked session. ~800M shares freed (Yahoo Finance 12-07 "SpaceX IPO Lockup Ends Dec. 8, Freeing Nearly 800 Million Shares"); ~$105.8B of value affected. Musk tranche 2027-06-12. Already flagged 12-07 → not new. Next watch: actual unlock supply hitting tape + Q4/FY earnings date (still unknown; Q3 print was 2026-10-20).
- 8-K 2026-12-04 (acc 0001628280-26-077444, Item 2.03): Master Equipment Lease w/ Apollo-affiliated lessor — up to ~$51.3B GPU pods, ~$43.6B rent, ~$7.7B upfront. Off-balance-sheet AI-datacenter obligation.
- NO new EDGAR filings since 12-07 8-K (checked submissions API 12-08 07:05).
- Other noise: Barron's "How SpaceX Stock Still Can Add $30 After Merger Terminated" (12-08); Tesla -10.4% post-deal-collapse selloff (Inc 12-08); Trump Accounts free-share push (Fortune/Motley Fool 12-08).

## Anthropic (ANT, Nasdaq) — CIK 2130357
- Already trading since 2026-11-19; priced 11-18 @ $83.00. No new price range / firm date / final valuation → no rule (a)/(b).
- Price 2026-12-08 ~10:04 ET: $111.57, -3.55% vs 12-07 close (~119.1) — still ~+34% over the $83 IPO price, off the 52wH ~128.27.
- NEW 12-08: Reuters exclusive — five US state leaders want to DELAY Anthropic's index entry, citing SpaceX volatility (also The Defiant 12-08 "Five States Seek Delay in Anthropic's Index Additions"). Affects the ~12/21 Nasdaq-100 inclusion (~$12B passive demand) and is a mild negative for the mega-IPO complex — but it is NOT a firm IPO date/price/valuation, so it does NOT satisfy rule (b). Watch for a decision (delay vs proceed) and the actual inclusion date.
- Other 12-08 coverage (retrospective/noise): Trefis "Why Anthropic's IPO Hasn't Lifted Amazon Stock"; Yahoo "Anthropic stock may be nearing a valuation ceiling" (strategist); Nasdaq "Largest IPO in History — what happened to earlier investors"; Motley Fool "up 40% since IPO"; MoneyLion "mega-IPO history"; Digg "IPO guided toward top of range, ~$1T chatter" (retrospective recap of the Nov 18 pricing, not a new valuation).
- Known: lock-up expiry ~12/21; Nasdaq-100 inclusion ~12/21. EDGAR: last filing 12-01 (Form 4); no new filings 12-08.

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). 12-07/08: WSJ — revenue misses internal targets, annualized revenue ~$50B wall, funding target cut to ~$20B, valuation ~$1.25T, IPO delayed to 2027; prediction markets pushing later into 2027 (CNBC 12-08); Barron's "OpenAI and Other IPOs to Watch in 2027"; SoftBank's $64.6B OpenAI stake structure (Yahoo 12-08); prediction market giving Altman 13% odds on super-voting shares (Crypto Briefing 12-08). No firm date → no rule (a)/(b).

## Market / melt-up context (Tue 2026-12-08 ~10:04 ET)
- SPCX 130.75 (+1.99%); ANT 111.57 (-3.55%); TSLA 356.54 (-3.15%); NVDA 130.97 (+0.08%); SMH 423.64 (+0.08%); QQQ 647.19 (+0.47%); SPY 722.80 (+0.23%); BTC ~$46.7k (-0.9% 24h).
- Still NOT a melt-up extension: SMH -37% off its 52wH (~672), QQQ/SPY flat-to-down. Broad tape is a de-risking/drawdown phase, so the top-signal framing stays "distribution" not "euphoria extension". The only stretched things remain ANT paper (+34% vs $83 IPO) and the mega-IPO narrative itself.
- Positioning reminder: stay defensive (trim, tighten stops, raise cash); do NOT chase.

## Notes / tooling
- 2026-12-08: web_search (DuckDuckGo) provider_error on ALL 3 queries (6th consecutive day) → fell back to Google News RSS (14d + 2d windows for Anthropic/OpenAI/SpaceX) + SEC EDGAR submissions API (CIK 1181412 SpaceX, CIK 2130357 Anthropic).
- Yahoo v8 chart now returns HTTP 429 "Too Many Requests" (was working 12-07); stooq q/l path now 404s; stockanalysis.com /api/quotes → 400; CNBC quote API blocked.
- WORKING quote source today: Nasdaq REST api "https://api.nasdaq.com/api/quote/<SYM>/info?assetclass=stocks" (or =etf for SMH/QQQ/SPY) with browser UA. Also Coinbase: api.coingecko.com simple/price for BTC.
- Google News RSS redirect links do NOT resolve via curl (empty body). Use headlines/titles + EDGAR + Nasdaq API.
