# Paper Trading Account

## Account Summary
- **Starting Capital:** $1,000.00
- **Current Equity:** $984.40 (FLAT - 0 open positions)
- **Realized P&L:** -$15.60 | **Unrealized:** $0.00 | **Total P&L:** -$15.60
- **P&L %:** -1.56%
- **Trades:** 2 (0 wins, 2 stopped out, 0 open)
- **Last Updated:** 2026-12-28

## Thesis
Macro thesis based on Professor Jiang's interview:
- Dollar decline (Ponzi scheme)
- Currency debasement → Gold
- De-industrialization → US manufacturing
- 1930s-style fragmentation
- Time horizon: 4-5 years

## Open Positions

| # | Opened | Symbol | Direction | Entry | Size | Stop | T1 | T2 | Risk | Unrealized | Status |
|---|--------|--------|-----------|-------|------|------|----|----|------|------------|--------|
| 2 | 2026-12-26 | BTC-USD | Long | $48,740 (worst-case fill inside the $48,500-48,740 zone; Coinbase low $48,619.65 traded the zone) | 0.006669 BTC ($325 notional) | $47,900 | $50,437 | $51,134 | $5.60 = 0.56% of equity | CLOSED 2026-12-28 - STOPPED OUT at $47,900 (see Trade History) |

**Position #2 management:** at T1 $50,437 take half off (~$5.66), move stop to breakeven $48,740, runner to T2 $51,134. Stop $47,900 sits under the Dec 22 body base / Dec 23 shelf. Exit early if a 00:00Z close prints below $48,085 (higher-low chain broken), regardless of the stop.

**Status 2026-12-28 16:06Z:** Trade #2 is CLOSED - the hard stop $47,900 was hit in the 07:00Z hour (day low $47,646.46) as the US strike on Cuba flushed risk assets. Exit at the stop = $47,900, P&L -$5.60. Equity $984.40, total -$15.60 (-1.56%). The account is FLAT. RE-ARM RULE: no new long until a daily close back above EMA20 $48,710.71 AND a retest that holds 48,500; then buy the 48,500-48,740 zone with the stop under the 47,646 low (e.g. 47,500 -> $8.27 risk = 0.84% of equity, R:R 2.19:1 to T1 / 3.27:1 to T2).

## Pending Orders

| # | Date | Symbol | Direction | Entry Zone | Stop | Target 1 | Target 2 | Size | Risk | Status |
|---|------|--------|-----------|------------|------|----------|----------|------|------|--------|
| 1 | 2026-12-24 | BTC-USD | Long (limit) | $48,500-48,740 (tightened 12-25) | $47,900 | $50,437 | $51,134 | $325 notional (0.00668 BTC) | $5.00 = 0.50% of equity | FILLED 2026-12-26 -> STOPPED OUT 2026-12-28 @ $47,900 (see Trade History) |

**Order #1 logic:** Buy the retest of the post-close EMA20 (~$48,640) + Dec 23 high ($48,085) shelf after a +5.25% day. Stop under the Dec 22 breakout close ($47,976). R:R 2.4:1 to T1, 3.3:1 to T2. Half size because funding is capped and OI is +4.27%.
**Cancel if:** the 00:00Z close prints below $48,085 (tightened 12-25 from $47,976 - loss of the higher-low chain) or BTC breaks $51,134 first (missed the retest = accept it).

## Trade History

| Date | Symbol | Direction | Entry Price | Exit Price | Qty | P&L | Notes |
|------|--------|-----------|-------------|------------|-----|-----|-------|
| 2026-12-22 → 23 | BTC-USD | Long | $47,976.41 | $46,435.00 | 0.006492 | -$10.00 | Volume-backed close > $47.6K trigger FIRED on the Dec 22 UTC close (1.53x 5d avg volume). SL $46,435 (prior lower-high shelf), TP $48,624 (EMA20). Stopped out Dec 23 when the day low $46,073 undercut the shelf. Risk was $10.00 = exactly 1% of equity. Notional $311.50. Reason: "Volume-backed close above $47.6K with 1.3x volume = long trigger." |
| 2026-12-26 → 28 | BTC-USD | Long | $48,740 | $47,900 (stop) | 0.006669 | -$5.60 | Pending Order #1 filled 2026-12-26 at the worst-case zone top ($48,740) after the Dec 26 low $48,619.65 traded the $48,500-48,740 zone. Stopped out 2026-12-28 07:00Z when the US strike on Cuba flushed BTC to $47,646.46, breaking the $48,085 shelf. Risk $5.60 = 0.56% of equity. R:R 2.02:1 to T1 / 2.85:1 to T2 (Rules v2(b) satisfied). Peak +$7.87 (1.40R) at the Dec 27 close; T1 $50,437 never hit (Dec 27 high $50,352.34 = $84.66 short). Reason: "Buy the retest of the post-close EMA20 + the Dec 23 high shelf." Lesson: bank the gain at 1.4R -> RULES v2(d). |

## Pending Watchlist

| Symbol | Type | Target Price | Thesis | Status |
|--------|------|--------------|--------|--------|
| GLD | ETF | $250-300 | Gold - currency debasement hedge | Watching |
| IAU | ETF | $45-55 | Gold - cheaper alternative to GLD | Watching |
| XLE | ETF | $85-95 | Energy - oil geopolitical risk | Watching |
| TLT | ETF | $90-100 | Long bonds - safety, Fed pivot | Watching |
| UUP | ETF | $22-25 | Dollar bear thesis | Watching |
| FXE | ETF | $42-48 | Euro - short EUR/USD | Watching |
| IWM | ETF | $180-220 | Russell 2000 - US small caps | Watching |
| BTC | Crypto | $60-80K | Bitcoin - liquidity beta, policy rescue (Visser thesis) | Watching |
| SOL | Crypto | $120-180 | Solana - high-beta crypto, risk-on asset | Watching |

## Rules
1. Max 1% risk per trade ($10 on $1000)
2. Always set SL before entry
3. One-sentence reason for every trade
4. Paper trade first (minimum 10 trades before going live)
5. Journal every trade
6. **RULES v2 (2026-12-24):** (a) never enter at a signal-bar close already >+3% on the day - mark the level and wait for a retest; (b) minimum **R:R 2:1** to the first objective - if the stop must sit >2% away, the first objective must be >4% away or skip; (c) if a target is inside 1R, take a partial there and move the stop to breakeven
7. **RULES v2(d) (2026-12-28, prospective):** once a position reaches **>= 1.4R** and the first target has NOT printed, move the stop to **breakeven (entry)**. Past 1.4R the trade must stop costing money; the marginal odds of the full target are worth less than a banked 1.4R. (Added after Trade #2 gave back 1.40R -> -1.00R; it does not rewrite that trade, it applies to the next entry.)

## Journal
*Trades will be logged here with entry rationale*

### 2026-12-23 — Trade #1 (BTC-USD Long, stopped out)
- **Signal:** Daily close above $47,600 on >=1.3x 5-day average volume. Fired on the Dec 22 UTC close ($47,976.41, 16,996 BTC = 1.53x 5d avg). Catalyst: Anthropic research easing Bitcoin quantum fears -> squeeze to $49,500 (CNBC / Yahoo Finance / FXStreet).
- **Entry:** $47,976.41 (signal bar close, Dec 22)
- **Stop:** $46,435 (-3.21%) | **Target:** $48,624 (EMA20)
- **Size:** $311.50 notional (0.006492 BTC) = $10.00 risk = 1% of equity
- **Exit:** Stopped out $46,435 on Dec 23 (day low $46,073.10). P&L **-$10.00 (-1.00%)**
- **Lesson:** The seatbelt worked exactly as designed. Missing a leg cost 0%; taking the trade with a 1% stop cost 1%. The target sequence (48,624 / 49,500) printed BEFORE the entry bar, so the entry-bar trade never had room — next time, consider a retest entry or a partial at the first target rather than a full-size signal-bar fill.

### 2026-12-24 — No fill. Pending Order #1 armed (BTC-USD Long limit $48,500-48,800)
- **Context:** BTC closed the Dec 24 UTC day so far at ~$49,457 (+5.25%), breaking the 4-day lower-high chain (high $49,873.86 vs Dec 22's $49,500) and closing above EMA20 ($48,414) for the first time in weeks. The Dec 22 signal bar (47,976.41) is now +3.95% in the money.
- **Why no fill:** the move already happened. A market entry at 49,457 offers only ~1.1:1 to $50,437 with the stop under EMA20 — under Rules v2 that fails the 2:1 test. The retest does.
- **Order:** LIMIT $48,500-48,800, SL $47,900, T1 $50,437 (Dec 10 high), T2 $51,134 (Dec 9 high). $325 notional (0.00668 BTC) = $5.00 risk = 0.5% of equity (half size: funding capped at +0.0001, OI +4.27%). R:R 2.4:1 / 3.3:1. At T1 take half off, stop to breakeven, runner to T2.
- **Cancel if:** the 00:00Z close prints below $47,976 (breakout base failed).
- **Honest scoreboard:** the Dec 22 signal was RIGHT (+3.95% so far); trade #1 still stands at -$10. The flaw was R:R 0.42:1 (target 48,624 was +1.35% from entry with a -3.21% stop), not the seatbelt. Counterfactual had the stop not been hit: +$9.61 (+0.96% of equity) at today's high.

### 2026-12-25 — No fill. Order #1 zone tightened (48,800 -> 48,740). Still FLAT.
- **Context:** BTC closed Dec 24 at $49,181.35 (+4.63%) on 16,672 BTC = 1.31x 5d avg (volume-backed). Dec 25 so far: O 49,181.35 H 50,681.33 L 49,053.90 C 49,357.50 = +0.36% on the UTC day, rolling 24h -0.04%, pace vol 10,944 = 0.86x 5d avg = the push to $50K is happening on DECLINING volume. Price is below Kraken's VWAP (49,956 today / 49,688 24h). Headlines shout "Bitcoin zooms above $50,000 in Christmas rally" (CoinDesk) - the UTC day closed +0.36% after fading from 50,681. Classic headline-vs-candle trap, same shape as Dec 23's "+2.44%".
- **Structure:** higher-high/higher-low chain intact both axes - highs 49,500 -> 49,926 -> 50,681; lows 44,586.90 -> 46,850 -> 49,053.90. Price reclaimed EMA20 (48,487). Funding reset off the cap and briefly NEGATIVE on OKX (-0.000022 at 08:00Z) = leverage flushed, healthier tape. F&G 15 (from 10 on Dec 23), still Extreme Fear. But OI +6.8% in 2 days (35,087 BTC) while price stalls near 50K = fresh leverage = flush setup if 48,800/EMA20 breaks.
- **Why no fill:** the retest never came. Dec 25 low was 49,053.90, well above the 48,500-48,800 zone. **T1 $50,437 was actually EXCEEDED (high 50,681.33)** - the second missed leg in three sessions.
- **Tightening (Rules v2b):** at the old zone top 48,800, R:R to T1 was 1.82R - below the 2:1 minimum. Zone cut to **48,500-48,740** (at 48,740: 2.02R to T1, 3.18R to T2). Stop unchanged at 47,900 (under the Dec 22 body base / Dec 23 shelf).
- **Cancel level tightened:** 00:00Z close below **48,085** (was 47,976). 47,976 is no longer the line that matters - price reclaimed EMA20 and the higher-low chain now sits on 48,085. Losing 48,085 breaks the chain; losing 47,976 just breaks the old base.
- **No new trade:** a chase at 49,357 fails R:R v2(b) - stop 47,900 is 2.9% away, T1 50,681 = 1.3R, T2 51,134 = 1.2R. Flat is the correct answer when the R:R is bad, not when you're tired.
- **Honest scoreboard:** two legs missed in three sessions (Dec 23 -$10 stop on a signal that kept going to 50,681; Dec 24-25 T1 50,437 printed without a fill). Missed legs cost 0% by rule; taking the trade with a 1% stop cost 1%. FOMO is the actual bleed, not drawdown.
- **Plan if it fills:** half off at T1 50,437, stop to breakeven, runner to T2 51,134. Cancel if a 00:00Z close prints below 48,085, or if BTC breaks 51,134 first (accept the miss and stand down).

### 2026-12-26 — TRADE #2 FILLED. BTC long $48,740. OPEN, +$4.00.
- **Fill:** Pending Order #1 (armed Dec 24, zone tightened to 48,500-48,740 on Dec 25) filled today. Coinbase Dec 26 low was **$48,619.65** — inside the zone, the first touch since arming (Dec 25 low 49,053.90 missed it; Dec 24 low 46,850 happened before the order existed). Accounted at the **worst-case buy price $48,740** (zone top). Size 0.006669 BTC = $325 notional.
- **Levels:** SL $47,900 | T1 $50,437 | T2 $51,134. From the actual fill: risk $840 = $5.60 (0.56% of $994 equity), T1 +$11.32 = **2.02R**, T2 +$15.97 = **2.85R**. Both clear the Rules v2(b) 2:1 minimum.
- **Status at 16:02Z:** price $49,339.45, unrealized **+$4.00 (+0.40%)**. T1 NOT hit (day high $50,105.52). No partial taken.
- **Why the retest worked:** the pullback tagged **EMA20 ($48,619) to the dollar** and the Dec 23 high shelf ($48,085) held. Entry is 1.6% HIGHER than the Dec 22 signal bar ($47,976) but the stop is half as wide (-1.72% vs -3.21%). R:R went from 0.42:1 (trade #1) to 2.02:1. The lesson is not "buy lower" — it is "buy the level where the stop makes the math work."
- **Structural warning:** today broke the 4-session higher-high/higher-low chain on BOTH axes (high 50,105.52 < 50,681.33; low 48,619.65 < 49,053.90). Range is now 48,619-50,681, price mid-range at 49,339. Treat the higher-low chain as BROKEN, not intact.
- **Context:** volume pace 5,721 = **0.43x 5d avg** (0.37x 20d) = dead weekend/holiday tape. Funding OKX +0.0000128 (briefly -0.000011 at 08:00Z) = no crowded leverage. OKX OI 35,202 BTC = +0.33% d/d while price fell 1.07% = mild deleveraging, NOT new longs stacking. F&G 15 (unchanged) = still Extreme Fear with BTC at $49K.
- **Macro risk:** Fed minutes dominate the holiday-shortened week (AP); "persistent inflation keeps Fed on track for further rate HIKES in 2027" (Anadolu); Fed expected to RAISE in Jan and Mar; Trump-Fed confrontation in 2027 (The Hill); CME firms must fund weekend trades by New Year's Eve (CryptoSlate) = year-end liquidity tightening.
- **Plan:** T1 $50,437 → take half, stop to breakeven $48,740, runner to T2 $51,134. Hard stop $47,900. Exit early on a 00:00Z close below $48,085. NO new order, no add, no chase.
- **Equity:** $990.00 realized → **$994.00 mark-to-market**. Total -$6.00 = -0.60%.

### 2026-12-27 — Trade #2 still open. +$7.87 (1.40R). T1 NOT hit. NO new order.
- **Mark:** $49,919.74 = **+$7.87 (+0.79% of equity) = 1.40R** (risk was $5.60). Equity $990.00 realized -> **$997.87** mark-to-market; total **-$2.13 = -0.21%**.
- **T1 $50,437 NOT hit:** Dec 27 high $50,185.00 (Coinbase), Kraken 24h high $50,162.30. T1 is +1.04% away; T2 $51,134 +2.43%; hard stop $47,900 -4.05%. No partial taken, no add, no chase.
- **Day (Dec 27 UTC, 16h/24h elapsed):** O 49,303.85 H 50,185.00 L 49,100.04 C 49,919.74 = **+1.25%**. Vol 4,688 -> pace 7,032 = **0.58x 5d avg** (12,143); yesterday finished at 0.45x. Thin but not dead. Price **+0.62% above today's VWAP $49,612.97**.
- **Structure:** higher low (49,100.04 > 48,619.65) but a LOWER high (50,185.00 < 50,681.33). Range contracting inside 48,619-50,681 = **a coil, not a breakout**. Third consecutive rejection of the 50.1-50.7 ceiling. The 13:00Z hour was the day's volume (1,093 BTC, 23%) and it washed out to 49,242 then closed back at 49,811 — the dip got bought hard.
- **Positioning:** OKX funding +0.0000216 (00:00Z) -> +0.0000349 (08:00Z) -> **-0.0000299 (16:00Z)** = the first negative 16:00Z print since Dec 25 (shorts leaning in into the close). Magnitude trivial. OI 35,279 BTC vs 35,202 = **+0.22%** with price +1.25% = flat leverage + spot/short-covering, **no fresh longs stacking**. Healthy.
- **Macro (the week ahead):** (1) **Fed minutes from the Dec 9 meeting due this week** — the main event; (2) **Jan 27 FOMC hike odds ~85%** (Fed at 4.00-4.25% after the Dec 9 +25bp, Nov PCE 3.8% headline / 3.4% core, 68 months above 2%); (3) **China PMI + Trump's chip-act signing deadline (Dec 31)**. NOTE: the Dec 26 "Fed raises rates" headlines are RECAPS of the Dec 9 hike, not a new decision — do not misread them as fresh shock.
- **Flows:** Grayscale BTC ETFs traded at **premiums above 2%** on Christmas Eve (creation squeeze = real demand); M2 hit a record $23.6T. Bear-leaning: Burniske's "late-2022 comparison" (the FTX bottom), "hidden volatility warning under the holiday calm", "first back-to-back losing years" (Dec MTD -16.16%, YTD -42.95%; BTC needs a $87,509 NYE close just to finish 2026 flat).
- **Plan (UNCHANGED):** T1 $50,437 -> half off (~$5.66), stop to breakeven $48,740, runner to T2 $51,134. Hard stop $47,900. Early exit on a 00:00Z close below $48,085 (that close lands 4pm PT today). No new order, no add, no widening.
- **ENOUGH check:** at T1 the trade stops costing money and becomes a free runner. The greedy move is to raise the target because "it should hit 50K anyway" — that is how a defined exit becomes a moving target. The coil + 0.58x volume + Fed minutes + a 0.56% risk load is exactly the setup where the seatbelt earns its keep. Plan changes only if 48,085 breaks on a close or 50,437 prints.

### 2026-12-28 — TRADE #2 STOPPED OUT at $47,900. -$5.60. Account FLAT. Total -1.56%.
- **Exit:** the hard stop **$47,900** was hit in the 07:00Z hour (day low $47,646.46) as the **US military strike on Cuba** drove a risk-off flush. Exit at the stop = $47,900. P&L **-$5.60** (840 x 0.006669) = 0.56% of equity.
- **The swing:** the trade was **+$7.87 (1.40R)** at the Dec 27 close ($49,919.74) and ended at **-1.00R**. Give-back $13.47. T1 $50,437 never hit - the Dec 27 high was **$50,352.34, $84.66 short** (3rd near-miss: Dec 25 high 50,681 printed clean through T1).
- **Why the loss was small:** the seatbelt. Rules v2(b) was satisfied (2.02R / 2.85R), so the stop sat at a logical place ($47,900, under the Dec 22 body base / Dec 23 shelf) rather than a tight arbitrary level, and the size was 0.56% of equity. A 1%-risk version of the same trade would have cost $10.
- **Why the loss was avoidable:** there was no partial rule at 1.4R. Rules v2(c) only forced a partial + breakeven when a target sat inside 1R; T1 was at 2.02R, so the plan was all-or-nothing. A breakeven stop at 1.4R would have turned -$5.60 into $0 and the account into -1.00% instead of -1.56%.
- **RULES v2(d) added (prospective):** at **>= 1.4R** with T1 not hit, move the stop to **breakeven**. Post-hoc learning from a losing trade - it does not rewrite trade #2, it applies from the next entry forward. This is the "capture ENOUGH" rule in mechanical form: past 1.4R the trade can no longer cost money.
- **Market context:** Dec 27 was a near-miss (high 50,352.34, -0.11% on the day, 0.73x volume). Dec 28 broke the coil **down**: -1.61% on the FIRST volume-backed down day of the week (pace 1.13x vs the 5 closed days' average; Dec 25 0.86x, Dec 26 0.45x, Dec 27 0.73x), low 47,646.46, price below EMA20 48,710.71 (-0.53%), RSI 45.4. Both structure axes broken (lower low 47,646 < 48,890). ETH -3.82% vs BTC -3.03% = 10th straight session of alt underperformance. F&G 13 (Extreme Fear). Global 24h volume $53.4B (up from $33.0B) = real liquidity in the flush.
- **Positioning:** OKX OI 34,633 BTC (-1.83% d/d) with price -1.61% = **longs flushing, not shorts stacking**. Funding back to +0.0000291 (tiny, 3.2%/yr). Dec MTD -18.62%, YTD -44.63% (base = Dec 31 2025 close $87,497.94).
- **Risk notes:** (1) **Coinbase was hacked on Christmas Day** (~$85-86M via a deposit-processing bug, confirmed Mon Dec 28) - our price venue. Paper trading unaffected, but it matters for any live-execution plan and for trusting one venue's data. (2) **Fed minutes from the Dec 9 meeting due this week**; Jan 27 hike odds ~85%; gold slid >1% on a strong dollar (Reuters). (3) Further Cuba escalation = unresolved event risk.
- **Plan: FLAT, no new order.** Re-arm a long only on a daily close back above EMA20 $48,710 AND a retest that holds 48,500; then buy 48,500-48,740 with the stop under the 47,646 low (e.g. 47,500 -> risk $8.27 = 0.84% of equity, R:R 2.19:1 to T1 / 3.27:1 to T2). If the flush continues below 47,646, the Dec 22 base (46,850-47,976) is the next shelf. No short (long-only account; F&G 13 is fuel, not a short signal).

### 2026-12-29 - FLAT. Re-arm step 1 met, step 2 FAILED. No trade. Total -1.56%.
- **Price:** $48,152 (OKX last) / $48,141.25 (Coinbase). UTC day O 48,964.52 H 49,240 L 47,856.40 = **-1.68%**; 24h O 48,455.9 H 49,300 L 47,858.4 = -0.63%. EMA20 **48,700.62** (price -1.15% below), EMA50 54,680, RSI14 44.5. Vol 4,109 BTC at 16h -> pace 6,124 = **0.61x 5d avg** (10,094) / 0.48x 20d. Dec MTD -19.14%; YTD -44.98%.
- **The reclaim failed:** Dec 28 was a bullish recovery bar on the week's heaviest volume (11,193 BTC = 1.11x 5d avg) that closed ABOVE EMA20 at 48,964.52 - re-arm **step 1 satisfied**. Today price broke **48,500** (the retest-hold level) down to 47,856.40 and closed below EMA20 - re-arm **step 2 FAILED**. Higher low vs Dec 28's 47,646.46, but a lower close.
- **No order.** FLAT: realized **$984.40**, total **-$15.60 = -1.56%**. 2 trades, 0 wins, 2 stopped out, 0 open, 0 pending.
- **Positioning:** OKX funding +0.0000541 (~5.9% annualized; was +0.0000291) rising while price falls. OI **34,006 BTC** (-1.83% d/d) = longs flushing, shorts leaning in.
- **Breadth:** BTC dom 54.21% (down from 55.3%), ETH +0.32% and SOL +1.22% vs BTC -0.54% = first alt-outperformance session in 11. F&G 12 (Extreme Fear). Global mcap $1.787T (-3.01%), 24h volume $51.0B.
- **Events:** FOMC minutes **Dec 30, 2pm ET / 11:00 AM PT** (Jan hike odds 87%, core PCE rising, PCE due) - no entry within 2h. Cuba escalation unresolved (Reuters 12:10Z, US aircraft still near Cuba) and the 14-15Z flush (28% of day volume) followed the headlines. CME weekend funding deadline Dec 31. Mt. Gox 34,358 BTC moved to fresh wallets, **no exchange deposit confirmed** = headline only. ETF inflows **$449M over 3 days** - the Cuba strike failed to derail ETF demand.
- **Plan:** re-arm needs a close above EMA20 (recalculate daily - EMA20 is falling) AND a retest that HOLDS 48,500; then buy **48,500-48,545 only**, stop 47,600, T1 50,437, T2 51,134. If 47,646 breaks, next shelf is the Dec 22 base 46,850-47,976. No short. Rules v2(d) from the next entry: >=1.4R with T1 not hit -> stop to breakeven.
- **ENOUGH:** buying the Dec 28 close at 48,964 would be -$5.50 (-1.1%) now - a third stop and -2.7% on the account from a textbook-looking signal. We stayed flat because the rule demanded the retest HOLD. The pullback today was not chasing a winner, it was chasing a setup to erase a loss - greed in a different costume. Missed legs cost 0%; both stops cost money.


### 2026-12-30 - FLAT. Green candle, but 48,500 broke AGAIN. Re-arm still unmet. No trade. Total -1.56%.
- **Price:** $48,921.60 (OKX) / $48,794.42 (Coinbase). Dec 30 UTC day (16.1h in): O 48,076.20 (48,029.25 CB) H 49,261.30 L 47,705.10 (47,640.41 CB) C(live) 48,921.60 (48,897.43 CB) = **+1.76%** (+1.81% CB). Dec 29: O 49,021.5 H 49,318.7 L 47,739.2 C 48,076.1 = -1.93%. EMA20 48,585.53 (OKX) / 48,709.72 (CB w/ live close); EMA50 54,675 (CB). RSI14 **66.8** (both venues agree; 44.5 yesterday). Day VWAP (OKX) 48,625.71 -> price +0.61% above. Volume: Coinbase 5,678 BTC at 16.1h -> pace 8,464 = **1.03x** 5d avg (8,252); OKX pace 4,677 = **0.71x** (6,567) - venue-divergent, thin to average either way. Dec MTD -18.04%; YTD -44.09% (base $87,497.94).
- **Structure:** higher close than Dec 29, but the LOW went lower (47,705 < 47,739 OKX; 47,640 < 47,676 CB) and the high is lower (49,261 < 49,319). Range still compressing = coil, not breakout. Volume concentrated in two OKX hours: 05:00Z (499 BTC, 48,076 -> 48,675) and 14:00Z (529 BTC, high 49,261); the 15:00Z hour faded to 48,891 on 328 BTC.
- **Re-arm: BOTH steps still unmet.** Step 1 (daily close above EMA20): Dec 29 closed 48,076.1 / 48,029.25, BELOW EMA20 -> not met. Today's close is unconfirmed until 00:00Z (4pm PT) and price sits only 0.2-0.7% above the line. Step 2 (retest holds 48,500): today's low **47,705 (47,640 CB) broke 48,500 AGAIN** - the THIRD break of that level in three sessions. **NO ORDER. FLAT.** Third session flat.
- **Positioning = deleveraging rally, not fresh demand.** OKX OI 33,217 BTC (-2.3% d/d; rubik USD OI $2.322B vs $2.354B Dec 29, $2.460B Dec 28). Price +1.76% while OI -3% = short covering. Funding 00:00Z +0.0000613 (6.7%/yr) -> 08:00Z +0.0000322 (3.5%) -> 16:00Z +0.0000391 (4.3%): **funding FELL while price rose** = no crowded longs.
- **Breadth:** F&G **10** (Extreme Fear; was 12 / 13 / 16 - fear falling as price rises). BTC dom 54.32%. 24h: ETH $1,575.68 +2.17% > BTC +1.51% > SOL $59.90 +0.72% = 2nd straight alt-outperformance session. Global 24h volume $56.8B.
- **Macro:** **FOMC minutes 2pm ET / 11:00am PT today** (Dec 9 meeting; Jan hike odds ~87%). 10y Treasury yields **above 5%**, rising a 2nd day; dollar near a **22-month high**, on track for a decade-best year (Investing.com 14:20Z / 10:53Z). ETF flows (Farside): Dec 24 +$281.7M, Dec 28 +$147.8M, Dec 29 **-$12.7M**, Dec 30 not published; 2026 net still ~-$7B with 3 sessions left; AUM $63.7B (Dec 28) vs >$100B in Oct; record monthly outflows in June and Nov (Decrypt year-end: "investors headed for the exits"). Headline: "Bitcoin edges up to $48.6k as Treasury yields, ETF outflows weigh" (Investing.com 10:34Z). CoinDesk/Decrypt: Coinbase hacker prepped **19 months**, stole **$87M** (up from $85-86M). CFTC stock-perps: judge ruled the CFTC overstepped, Kalshi/Coinbase bets halted, Chair Selig appealing, **Jan 5** deadline. Kazakhstan state crypto-reserve mining (marginal positive). Bitmine's ETH buying streak **ended after 76 weeks**. CME weekend funding deadline Dec 31 = year-end liquidity air pocket.
- **Plan for Dec 31:** re-arm = Dec 30 close above EMA20 (recompute; EMA20 still falling) **AND** a Dec 31 pullback that HOLDS 48,500. Then buy **48,500-48,520 only**, stop **47,600**, 0.00668 BTC ($325 notional) -> risk $6.15 = 0.62% of equity; T1 50,437 = **2.08R**; T2 51,134 = **2.84R**. Cancel if 47,600 breaks -> next shelf is the Dec 22 base 46,850-47,976. Rules v2(d) applies from this entry: at >=1.4R with T1 not hit, move stop to breakeven. No short (long-only). No chase. No entry within 2h of the minutes.
- **ENOUGH:** the temptation is the green candle - reclaim, RSI 66.8, ETH leading, fear at 10. But it is short covering on thin volume into a dollar at 22-month highs, and 48,500 broke for the third time this morning. We do not need this leg; we need ENOUGH of the trend, and only at a price where the stop is cheap and the math works. Missed legs cost 0%; both stops cost $15.60. A third stop costs ~$6 and only proves we do not trust our own rule. Seatbelt stays on.
