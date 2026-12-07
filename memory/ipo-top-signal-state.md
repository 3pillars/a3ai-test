# IPO Top-Signal Monitor — State

Last run: 2026-12-07 (Mon) 07:05 PST
Last alert sent: 2026-12-07 (SpaceX/Tesla merger terminated via 8-K + Dec 8 lockup expiry imminent)
Result 2026-12-07: ALERT (rule c) — SpaceX major post-listing catalyst newly confirmed.

## SpaceX (SPCX, Nasdaq) — CIK 1181412
- NEW 2026-12-07: 8-K (acc 0001628280-26-077534, Item 8.01, signed by CFO Bret Johnsen): Tesla merger evaluation DISCONTINUED — parties could not reach agreement on price/terms; special committee dissolved; SpaceX stays standalone. Confirmed by Reuters/WSJ/NYT/CNBC/Bloomberg 12-07. This upgrades the prior "unsigned merger chatter" (previously treated as rumor, not a catalyst) into a confirmed, material post-listing event. Note: the merger was rumored as the largest merger in history.
- Lock-up: main 180-day STILL expires after close Tue 2026-12-08 (Dec 9 = first fully unlocked session). ~$105.8B of shares value affected (BigGo Finance 12-07). Musk tranche 2027-06-12. Pre-flagged, but now imminent + stacked on the merger collapse.
- 8-K 2026-12-04 (acc 0001628280-26-077444, Item 2.03): definitive Master Equipment Lease with Apollo-affiliated lessor — up to ~$51.3B GPU pods, ~8.28% weighted rate, ~$43.6B rent over terms, ~$7.7B upfront initial rent payments. Big off-balance-sheet AI-datacenter financing obligation.
- Q3 earnings already released 2026-10-20 (8-K 2.02) + 10-Q 10-22. ABC 12-05 "boosted revenue but isn't profitable, first-ever earnings report" = recycled coverage of that Oct 20 print, NOT a new earnings event. Q4/FY earnings date still unknown.
- Price: 12-04 close 132.01; 12-07 intraday ~131.3 (-0.5% vs Fri). 52wH 225.64 / 52wL 104.83 (-42% off high, ~-3% vs $135 IPO).
- Other noise: "Average rental price per GPU rising" (TIKR 12-07); Trump Accounts share giveaway; Cathe Wood thesis; 3GW buildout; SemiAnalysis GPU rents -10%.

## Anthropic (ANT, Nasdaq)
- Already trading since 2026-11-19; priced 11-18 @ $83.00 (largest IPO in history). No new price range / firm date / valuation → no rule (a)/(b).
- Price: 12-04 close 126.00 (post-IPO high zone, 52wH 128.27); 12-07 intraday ~119.1 (-5.5% vs Fri, ~-7% off the high) but still +43% over the $83 IPO price.
- Known: lock-up expiry ~12/21; Nasdaq-100 inclusion ~12/21 (~$12B passive demand; Reuters 12-04 "secures Nasdaq 100 spot"). Inclusion timing is not an (a)/(b) trigger.
- Noise: CFO sold $75M (12-02); "new SEC disclosure rule" (12-04); Fortune "AI is now a two-horse race" (12-04). Raise size still conflicting (~$64.4B vs ~$81B).

## OpenAI
- STILL NO PUBLIC S-1 (confidential draft 2026-06-08). 12-04/05: WSJ revenue miss vs internal targets, annualized revenue ~$50B "wall", funding target cut to ~$20B, valuation ~$1.25T, IPO delayed to 2027, prediction markets pushing later into 2027. No firm date → no rule (a)/(b).

## Market / melt-up context (Mon 2026-12-07 intraday vs Fri 12-04 close)
- TSLA 362 (-11.8%) on merger collapse; NVDA 129.9 (-6.5%); SMH 421.3 (-4.4%, 52wH 671.83 → -37% off high); QQQ 645.8 (-1.3%); SPY 723.4 (-0.6%); BTC ~$47.2k (+1.9%, 52wL 40,863).
- IMPORTANT correction to prior runs: the Yahoo 5-min chart "prevClose" is stale (points to 12-03), producing false -10%/-13% daily prints. Use the 1d series close of 12-04 as the true prior close.
- SMH/QQQ/SPY are NOT stretched — they are in a broad drawdown (SMH -37% off high). The one stretched thing is ANT mega-IPO paper (+43% vs IPO) and the mega-IPO/merger narrative itself. This is distribution/de-risking, not melt-up extension → stays defensive (trim, tighten stops, raise cash).

## Notes / tooling
- 2026-12-07: web_search (DuckDuckGo) provider_error on ALL 3 queries (5th consecutive day) → fell back to Google News RSS (Anthropic 14d, OpenAI 14d, SpaceX lockup 14d, SpaceX earnings 7d, SpaceX/Tesla merger 2d) + SEC EDGAR submissions API for CIK 1181412 + Yahoo v8 chart (1d and 5m).
- Google News RSS redirect links do NOT resolve via curl (empty body). Instead: use SEC EDGAR (data.sec.gov/submissions/CIK##########.json works; Archives/*.htm text works) and Yahoo v8 chart.
- Yahoo quoteSummary/quoteSearch need a crumb → blocked. stockanalysis.com → 403. CNBC quote API blocked.
