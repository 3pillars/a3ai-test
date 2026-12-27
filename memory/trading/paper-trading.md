# Paper Trading Account

## Account Summary
- **Starting Capital:** $1,000.00
- **Current Equity:** $997.87 (mark-to-market, 1 position open)
- **Realized P&L:** -$10.00 | **Unrealized:** +$7.87 | **Total P&L:** -$2.13
- **P&L %:** -0.21%
- **Trades:** 2 (0 wins, 1 stopped out, 1 open)
- **Last Updated:** 2026-12-27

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
| 2 | 2026-12-26 | BTC-USD | Long | $48,740 (worst-case fill inside the $48,500-48,740 zone; Coinbase low $48,619.65 traded the zone) | 0.006669 BTC ($325 notional) | $47,900 | $50,437 | $51,134 | $5.60 = 0.56% of equity | +$7.87 (+0.79%) @ $49,919.74 = 1.40R | OPEN - T1 still not hit (Dec 27 high $50,185.00; Kraken 24h high $50,162.30) |

**Position #2 management:** at T1 $50,437 take half off (~$5.66), move stop to breakeven $48,740, runner to T2 $51,134. Stop $47,900 sits under the Dec 22 body base / Dec 23 shelf. Exit early if a 00:00Z close prints below $48,085 (higher-low chain broken), regardless of the stop.

**Status 2026-12-27 16:00Z:** mark $49,919.74 = +$7.87 (+0.79%) = 1.40R. T1 $50,437 is +1.04% away; T2 $51,134 +2.43%; hard stop $47,900 -4.05%. No partial taken, no add, no new order. Price is +0.62% above today's Coinbase VWAP ($49,612.97). Dec 27 UTC day: O 49,303.85 H 50,185.00 L 49,100.04 C 49,919.74 (+1.25%) on 0.58x 5d avg pace volume (7,032 vs 12,143). Range contracting: higher low (49,100 > 48,619) but LOWER high (50,185 < 50,681) = a coil, not a breakout.

## Pending Orders

| # | Date | Symbol | Direction | Entry Zone | Stop | Target 1 | Target 2 | Size | Risk | Status |
|---|------|--------|-----------|------------|------|----------|----------|------|------|--------|
| 1 | 2026-12-24 | BTC-USD | Long (limit) | $48,500-48,740 (tightened 12-25) | $47,900 | $50,437 | $51,134 | $325 notional (0.00668 BTC) | $5.00 = 0.50% of equity | FILLED 2026-12-26 (see Position #2) |

**Order #1 logic:** Buy the retest of the post-close EMA20 (~$48,640) + Dec 23 high ($48,085) shelf after a +5.25% day. Stop under the Dec 22 breakout close ($47,976). R:R 2.4:1 to T1, 3.3:1 to T2. Half size because funding is capped and OI is +4.27%.
**Cancel if:** the 00:00Z close prints below $48,085 (tightened 12-25 from $47,976 - loss of the higher-low chain) or BTC breaks $51,134 first (missed the retest = accept it).

## Trade History

| Date | Symbol | Direction | Entry Price | Exit Price | Qty | P&L | Notes |
|------|--------|-----------|-------------|------------|-----|-----|-------|
| 2026-12-22 → 23 | BTC-USD | Long | $47,976.41 | $46,435.00 | 0.006492 | -$10.00 | Volume-backed close > $47.6K trigger FIRED on the Dec 22 UTC close (1.53x 5d avg volume). SL $46,435 (prior lower-high shelf), TP $48,624 (EMA20). Stopped out Dec 23 when the day low $46,073 undercut the shelf. Risk was $10.00 = exactly 1% of equity. Notional $311.50. Reason: "Volume-backed close above $47.6K with 1.3x volume = long trigger." |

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
