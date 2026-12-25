# Paper Trading Account

## Account Summary
- **Starting Capital:** $1,000.00
- **Current Equity:** $990.00
- **Total P&L:** -$10.00
- **P&L %:** -1.00%
- **Trades:** 1 (0 wins, 1 stopped out)
- **Last Updated:** 2026-12-25

## Thesis
Macro thesis based on Professor Jiang's interview:
- Dollar decline (Ponzi scheme)
- Currency debasement → Gold
- De-industrialization → US manufacturing
- 1930s-style fragmentation
- Time horizon: 4-5 years

## Open Positions
*None yet*

## Pending Orders

| # | Date | Symbol | Direction | Entry Zone | Stop | Target 1 | Target 2 | Size | Risk | Status |
|---|------|--------|-----------|------------|------|----------|----------|------|------|--------|
| 1 | 2026-12-24 | BTC-USD | Long (limit) | $48,500-48,740 (tightened 12-25) | $47,900 | $50,437 | $51,134 | $325 notional (0.00668 BTC) | $5.00 = 0.50% of equity | ARMED, not filled |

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
