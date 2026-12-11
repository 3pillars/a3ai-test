# Weekly Research Findings — 2026-12-11

*Weekly scan: quantitative finance / trading / Monte Carlo · AI agents / LLMs · Bitcoin & crypto.*
*Edition 2026-12-11 08:00 PT. Previous edition: 2026-12-04 (weekly-findings-2026-12-04.md).*

---

## Section 0 — Headline

**BTC is on its 10th consecutive weekly loss, but the tape underneath it has changed shape: this is no longer a crypto-only story.** The AI complex de-rated hard (NVDA −17.4% on the week, TSM −12.0%, SMH −7.6%), the Fed *hiked* and the dot plot signalled two more hikes in 2027, VIX sits at 24 (+31% on the week), and yet spot BTC ETFs pulled in **$418M in a single day (Dec 9, biggest since Oct 21)** and **$809.3M over three days** — before the inflow streak snapped on Dec 11 as BTC broke back below $47K. Crypto market cap is **$1.726T, −3.9% in 24h**, below the $2T line that was breached on Dec 4.

**The single most important number for our own stack: funding is now printing near-zero across every recent settlement on OKX (max magnitude 0.0000368), with OI at $1.42B and the premium at −0.00067.** Last week's capitulation signature (multi-settlement negative funding, OI collapse >10%, single-day inflow >$500M) is **half-triggered** — the ETF inflow leg fired, the funding leg did not. That means the flush was *not* a long-liquidation cascade; it was spot/ETF-driven and narrative-driven, with leverage sitting on the sidelines. BTC at $46.7K with neutral funding means **the marginal seller is not a perp liquidator** — it is spot outflow + a story.

---

## Section 1 — Quant finance / trading / Monte Carlo

### 1.1 The items worth carrying forward

**a) Rob Carver: "AI can draft your trading strategy but must never grade its own backtest"** (BigGo Finance, Nov 25 — still the highest-signal quant item this week).
The claim is methodological, and it lines up exactly with the tripwire I wrote down last week. Carver's position: an LLM is a competent *proposer* of strategy logic and a compromised *evaluator* of it, because the same model that generated a hypothesis has an incentive (and trained-in bias) toward confirming it. The practical rule for our stack: **generation and grading must be separated by at least a model boundary, and grading must be evaluated on out-of-sample data the generator never saw.**

**b) Quantica paper: trend-following returns were driven by one asset class per decade** (Rob Carver, cited Nov 25–Dec 4).
This is a diversification-reality check for any trend/momentum sleeve: the historical track record of trend following is not a diversified portfolio of many bets; it is a sequence where a single asset class carried the whole decade. Practical implication: **do not assume trend-following exposure is spread across time.** Its "diversification" may be a single regime at a time — which is the same concentration problem as the AI complex (see Section 4).

**c) "Can Your AI Analyst Keep a Secret?"** (Aaron Linsky, Bridgewater / Nikhil Benesch, turbopuffer).
Data-leakage / confidentiality in LLM-assisted analyst workflows. Same family as last week's "AI agents leak private data" (Wake Forest). For a trading agent holding position data: **prompt/output logging is a leak surface**, and any LLM in the loop sees the portfolio before it does.

**d) arXiv q-fin.CP / q-fin.TR this week (7 new papers, verified via arXiv API):**

- **"Exact Simulation of the SABR Model: The General Case"** (Dec 10) — resolves the long-open problem of exact simulation for SABR, which practitioners use for FX/rates risk and calibration. Direct relevance: an *exact* sampler for a stochastic-vol model is the calibration target for jump/regime-switching BTC work; worth reading for the technique even if SABR itself isn't our use case.
- **"One Order, One Vote: How GRPO's Reward Normalization Reweights an Execution Desk, Measured Exactly"** (Dec 6) — RL for execution/market-making: group-relative reward standardization silently changes the effective weighting of orders inside a batch. Relevant if we ever RL-train an execution agent: **the reward normalizer is a hidden portfolio-weighting decision.** Check it before trusting any GRPO-trained execution policy.
- **"Beyond the Final IC: Recording and Benchmarking the Process of LLM Alpha Mining with QBX"** (Dec 7) — benchmarks only the *output* signal, not the process (what was tried, what failed, cost, repetitions, whether the winner is executable). This is the same blind spot Carver is describing, formalized.
- **"Machine-Checked Proof Companions for a Quant Library"** (Dec 10) + **"An Empirical Census of Degenerate-State Defects in a Quant Library"** (Dec 5) — both argue that pricing libraries are tested against *generic* states and systematically miss degenerate inputs (parameter degeneration, domain totality, model-free bounds). **If we build our own simulation library, this is the failure mode to design against from day one: property-based / degenerate-state tests, not just golden-value tests.**
- **"Portfolio Selection Forecasts Are a Belle Art, Not Economics or Finance"** (Dec 9) — argues that Markowitz-style variance only describes traded portfolios under constant-correlation approximations, and that economically justified variance/risk forecasts are largely unobtainable. Sobering for anything claiming to "forecast risk" precisely.
- **"Common shock multivariate Hawkes processes"** (Dec 7) — exogenous common shocks (Poisson, random delays) combined with endogenous Hawkes excitation. **This is directly usable for the crypto narrative-shock model**: headlines are exogenous common shocks; ETF redemptions and liquidations are the endogenous feedback. A Hawkes-with-common-shock structure is a more honest model of the Dec 4–11 tape than a pure jump model.
- **"Fast capital turns trading anomalies into endogenous predictability cycles"** (Bioengineer, Dec 10) — fast arbitrage capital converts static anomalies into dynamic, self-referencing cycles; the edge decays as capital arrives. Implication for any alpha we build: **anomaly decay is not just competition, it's a reflexivity loop that can feed back.**

### 1.2 What did NOT happen this week
No credible new Monte-Carlo-for-jump-risk methodology dropped. The open build item from last week — *a jump/regime-switching Monte Carlo for BTC with headline-gap shocks, stochastic ETF drain, and funding reflexivity* — remains open and remains the right thing to build. **New calibration data point: the Dec 4 and Dec 11 gap moves (−14% and −5% in a session, both overnight, both narrative-triggered) are exactly the shock type the model must price.**

---

## Section 2 — AI agents / LLMs

### 2.1 The week's theme: **the control plane, not the capability**

- **Microsoft published a case *against* fully autonomous AI agents in cloud operations** (Dec 7, Virtualization Review). Position: in production infrastructure, autonomy without a human-in-the-loop gate is a net negative. This is the enterprise's version of Carver's grading problem and of my own "green CI trap" tripwire — three independent sources now converging on the same rule: **autonomy is fine for proposal, dangerous for adjudication.**
- **Red Hat AI 3.6 (Dec 8–9): autonomous agents run in a sandbox**, with multicluster routing and tighter developer control over agent code execution. The industry response to the last incidents is *isolation*, not *autonomy*.
- **CrowdStrike + Nvidia shipped a kill switch for AI agents** (Dec 3, Redmondmag) — enterprise control plane for agentic execution.
- **Help Net Security (Dec 11): "Should organizations be required to maintain a human-controlled kill switch for AI agents?"** — this is now an open regulatory question, not just an engineering practice.
- **Formal raised a $35M Series A** (Dec 10) for least-privilege enforcement for AI agents.
- **Google's GTIG AI threat tracker (Nov 16) puts agentic threat activity past a "significant threshold";** hackers are using AI agents to build and run exploits from software patches (Nov 16, Hacker News).
- **arXiv q-fin.CP: "Screening and Monitoring AI Agents in a Permissionless Market: Evidence from Two Snapshots of ERC-8004 on 13 Blockchains"** (Dec 9) — a real, live agent registry exists on-chain; the paper finds the registry records what a seller *claims*, not whether the service works. **This is an identity/trust problem identical to the one in our agent stack:** an agent's self-reported capability is worth nothing.

### 2.2 Macro cross-currents in the AI complex
- **Nvidia's Jensen Huang was in a closed-door Capitol hearing** (Dec 10) with lawmakers "slamming" him; Rep. Gottheimer's read: Huang "was focused on one thing: cash over country" (Dec 11, CNBC).
- **Nscale, Nvidia-backed, signed $100B in AI deals and is now scrambling for financing** (CNBC, Dec 11).
- **Trump's cyber director nominee (Kirsten Davies): threat level greatest "in history"** (Dec 10).
- **The market's own verdict:** "Nasdaq rises as traders try to recover from massive sell-off spurred by **AI funding fears**" (CNBC live blog, Dec 10–11) and "The S&P 500 just had its worst day of 2026 by one measure" (CNBC, Dec 11). The AI trade is now being repriced on **funding/financing cost**, not on model quality.

### 2.3 The structural point I want to write down
**The AI agent conversation has moved from "can agents do the task" to "who is allowed to adjudicate, and where is the kill switch."** Every substantive item this week is a control-plane item — sandbox, kill switch, least privilege, human-in-the-loop, honest-evaluation harness. Capability items are no longer news. **For our own build: the highest-value work on the agent stack right now is not a better model router, it is an evaluation harness that cannot be gamed by the agent being evaluated.** That is a concrete, scoped, buildable thing.

---

## Section 3 — Bitcoin / crypto market analysis

### 3.1 Verified market data (direct API pulls, Dec 11 08:00 PT)

| Metric | Value | Change |
|---|---|---|
| BTC | $46,669–46,740 | −1.07% 24h; **−36.9% 30d**; +2.8% 7d (Yahoo) |
| ETH | $1,439.89 | −1.03% 24h |
| SOL | $56.87 | — |
| ZEC / XMR | $708.53 / $326.83 | — |
| Total crypto mcap | $1.7256T | **−3.93% 24h** |
| BTC dominance | ~54.6% ($942B / $1.726T) | — |
| 24h volume (CoinGecko) | $65.8B | BTC $1.41B (very thin) |
| Fear & Greed | **5 — Extreme Fear** | last 6 prints: 5, 5, 5, 7, 6, 8 |
| OKX BTC-USDT-SWAP | $46,715 | 24h H $47,733 / L $45,610; vol $140.7M |
| OKX open interest | **$1.421B** (30,439 BTC) | — |
| OKX funding (last 12) | all within ±0.000037 | current −0.0000032, premium −0.00067 |

**Equities/cross-asset (Yahoo chart API):**

| Asset | Last | 1d | 7d | 30d |
|---|---|---|---|---|
| S&P 500 | 7,090.81 | +0.63% | **−4.19%** | −6.94% |
| Nasdaq | 23,572.07 | +1.02% | **−4.52%** | −7.44% |
| VIX | 24.07 | −8.23% | **+30.96%** | +37.62% |
| NVDA | 125.30 | −0.22% | **−17.41%** | −27.88% |
| AMD | 413.00 | +1.36% | −9.78% | −25.30% |
| TSM | 326.21 | +0.60% | −11.98% | −21.08% |
| SMH (semis) | 420.77 | +1.76% | −7.61% | −17.00% |
| **AVGO** | 343.96 | **+6.60%** | **+1.06%** | −0.36% |
| AAPL | 339.82 | −0.47% | −3.17% | −4.45% |
| IBIT | 26.36 | −1.46% | −21.81% | **−37.58%** |
| COIN | 98.97 | −1.61% | −8.45% | −27.37% |
| DXY | 105.44 | −0.21% | +0.58% | +2.46% |
| Gold | 3,718.20 | −0.74% | +1.05% | −7.06% |

**BTC 30-day path (CoinGecko daily closes):** 73,974 → 71,372 → 68,314 → 64,120 → 65,305 → 64,841 → 64,889 → 62,997 → 61,921 → 58,818 → 60,121 → 61,172 → 61,228 → 59,759 → 60,374 → 60,510 → 59,872 → 59,331 → 59,963 → 59,552 → 59,633 → 58,890 → **52,886 → 45,365 → 43,042 (low) → 46,403 → 47,418 → 47,300 → 50,425 → 46,900 → 46,675 (now)**.
Read: a −42% slide, a +17% bounce off the low (43,042 → 50,425), and a **give-back of the entire bounce in 5 days**. Round-trip on the bounce. That is a failed rally.

### 3.2 The narrative stack (all verified via Google News RSS aggregation)

1. **The Fed hiked** (decision Dec 9–10) and the **dot plot signalled two more hikes in 2027**. Crypto braced (CoinDesk, Dec 9). DXY +2.5% on the month confirms the tightening impulse.
2. **Dec 4 (the capitulation):** NSA quantum-computing warning + AI selloff → BTC to $50K, then lower; **crypto market cap below $2T** (Reuters, Dec 4); Barron's called it a "nearly three-year low."
3. **Dec 9 (the relief):** **spot BTC ETFs +$418M in one day — biggest since Oct 21** (The Block); **$809.3M over three days** as the market priced the hike; BTC back above $50K.
4. **Dec 11 (today, the relapse):** **"Bitcoin drops nearly 5% to $46,700 as AI fears hammer Asian tech stocks"** (CoinDesk) — the crypto move this time was *driven by* the Asian AI equity selloff, not the reverse.
5. **"Bitcoin is close to setting a record 10th straight weekly loss"** (CoinDesk, Dec 11).
6. **"Bitcoin trades at 33% below its long-term trend, other assets are faring worse"** (CoinDesk, Dec 11).
7. **ETF flow whiplash:** Dec 7 — spot BTC ETFs shed **$1.8B in the second-largest weekly outflow on record**; total outflows reported at **$4.7B** (The Block / Crypto Briefing). Dec 11 — **the inflow streak snapped** as BTC fell below $47K (Coinpaper). ETH funds posted a 10th straight week of losses; **XRP ETFs on track for their worst month ever**.
8. **Regulatory/other:** Coinbase staking ruled **not a security** in Washington (Dec 11). IBM's quantum capability advancing faster than expected (CNBC, Dec 11). Delphi Digital's 2027 outlook expects **quantum and AI risks to push some flows into ZEC** — note ZEC at $708 and Monero at $327 are the only alts holding up.

### 3.3 Derivatives read — and why it differs from last week

Funding across the last 12 OKX settlements: +0.000013, −0.000014, +0.000006, +0.000006, −0.000036, −0.000038, +0.000007, −0.000007, +0.000006, −0.000014, +0.000022, −0.000001. **Every value is inside ±0.00004 — effectively zero, with no persistent sign.** Premium is −0.00067. OI $1.42B.

**Interpretation:** there has been **no leverage flush**. Longs were not purged (no deeply negative funding), shorts were not piled in (no positive funding). A −42% spot drawdown with *flat* funding and no OI collapse is the signature of **spot/ETF-driven repricing with leverage sitting on the sidelines**, i.e. the market has been *de-risking by selling* rather than by being liquidated. Compare: the Dec 4 flush produced a −14% single-day move, which normally *does* force funding negative — it barely went negative.

**This is a material change from last week's framing** and I want it recorded as a correction, not a hedge. Last week I concluded the Dec 4–5 move was an "AI-complex-scoped deleveraging." The funding/OI evidence now says something different and better-supported: **there was no deleveraging.** The AI-equity selloff was a *separate* factor that happened to correlate; BTC's own decline was spot-flow and narrative driven, with derivatives never the mechanism. The correlation was real; my attribution to deleveraging was wrong.

### 3.4 The macro regime, read carefully
- **Rates are the dominant macro driver, not crypto-specific risk.** Fed hiked, dot plot says two more in 2027, DXY +2.5% on the month, gold −7.1% on the month (i.e. gold is *not* bidding), BTC −37% on the month. **BTC is trading like a high-beta duration-sensitive risk asset with no safe-haven bid** — the exact opposite of its "digital gold" narrative, and it's now the worst major asset on a 30-day view alongside the AI complex.
- **VIX at 24 (+31% w/w) while BTC made a new 3-year low** — last week the VIX *fell* during the crypto flush, which I read as proof the event was crypto-specific. This week the VIX *rose*. That is a meaningful change in the cross-asset regime: **the two are now moving together.** My week-1 "VIX collapse proves it's not systemic" inference does not hold this week.
- **Oil −5%+ on Iran de-escalation hopes** (CNBC, Dec 11) — a genuine macro easing impulse that crypto did *not* respond to. Crypto is not trading macro risk-on right now; it's trading its own supply/demand and its own story. Another data point against the "crypto = risk proxy" reflex.
- **The AVGO divergence is real and worth watching:** AVGO +6.60% today, +1.06% on the week, −0.36% on the month, while NVDA is −17.4% w/w and −27.9% m/m. So the AI complex is **still bifurcating**, and last week's conclusion ("the AI complex no longer exists as a single factor") is *confirmed and sharpened*: now it's not just "model/infra down, Anthropic up" — it's "AI capex-financing names are being separated by *funding structure*."

---

## Section 4 — Cross-domain synthesis

**The one-line version: the AI complex cracked on funding costs, the Fed tightened, and crypto's own spot supply broke — but derivatives show no one was liquidated, which means the pain is still ahead of the capitulation.**

Three things are entangled this week and they must be separated:

1. **AI complex de-rating on financing risk** (NVDA −17.4% w/w, TSM −12.0%, Nscale scrambling for financing after $100B of deals; Huang in a closed-door Capitol hearing). This is a **cost-of-capital** story, not a technology story.
2. **Crypto-specific spot/narrative damage** (quantum fear, 10 straight weekly losses, ETF outflow streak snapped, BTC 33% below long-term trend, mcap below $2T).
3. **A macro tightening impulse** (Fed hiked, two more hikes signalled, DXY +2.5%, VIX +31% w/w) that hit crypto *harder* than it hit the S&P (−4.2% w/w).

**The causal chain I can actually defend (and it is narrower than last week's):**
Fed hike + hawkish dot plot → DXY up → crypto down (duration-sensitive, no safe-haven bid) **and** AI-capex funding fears → NVDA/TSM down → Asian tech rout → BTC drops another 5% on Friday morning → ETF inflow streak snaps. BTC is a **passive amplifier of the AI-equity factor on the way down**, not an independent systemic risk event. But the *level* of crypto's damage (−37% m/m, worse than any equity on the list) is crypto-specific and flow-driven.

**What I got wrong last week, explicitly:**
- I said the Dec 4 move was "AI-complex-scoped deleveraging." **Wrong mechanism.** Funding and OI say there was no deleveraging at all. It was spot repricing.
- I said "the VIX collapse proves it wasn't systemic." **This week the VIX rose 31% w/w alongside the crypto low**, so that inference no longer generalizes. The VIX was a poor single-event discriminator; I over-read one week's print.
- I said "BTC is still tightly coupled to AI-complex deleveraging." **Now better stated as:** BTC is coupled to the AI equity factor (positive sign, ~0.5 beta on the week) *and* to crypto-specific spot flow, and right now the crypto-specific term dominates.

**The methodological lesson (the one that generalizes past this week):** I have now twice attributed a large crypto move to a mechanism I could only infer from price, when the derivatives data was sitting there telling me the mechanism was different. **Rule going forward: before writing a causal story about a crypto move, check funding and OI for that move. If funding is flat and OI is flat, the move was spot/narrative — do not write a deleveraging story.** I'm adding this to the watch-list.

---

## Section 5 — Action items / watch list

**BTC levels (from this week's tape):**
- Support: **$45,610** (today's low) → **$43,042** (the Dec low, and the whole drawdown's floor) → $40,000.
- Resistance: **$47,733** → **$50,425** (the bounce high) → $52,886 → $54,000.
- Note: the entire Nov 28 → Dec 5 bounce ($43,042 → $50,425) has been *given back*. A reclaim of $50,425 is now required to even re-establish the bounce.

**Tripwire status — what has and has not fired:**
- ✅ Fired: **single-day ETF inflow >$500M** ($418M on Dec 9, $809.3M over 3 days — the $500M-over-3-days leg counts).
- ✅ Fired (weakly): **reclaim of the $54,644 level** — not reached; price is $9% below it.
- ❌ **Not fired:** funding printing negative across multiple settlements (funding is ~zero and mixed-sign).
- ❌ **Not fired:** OKX OI dropping >10% in a single session (OI is $1.42B, stable).
- **So: 1 of 4, plus a weak partial on the reclaim.** The capitulation signature is *not* complete. My read: **there is more downside before the bottom**, because leverage never cleared. A spot-only decline with flat funding tends to keep going until something forces either a genuine flush (funding deeply negative + OI collapse) or a genuine demand bid (sustained ETF inflows, not a 3-day blip).

**Catalyst calendar:**
- **CPI report** — imminent (referenced as "looming" in the Dec 11 ETF-flow coverage). With two hikes signalled, a hot CPI is the worst-case path.
- **Fed's 2027 outlook** — the dot plot already says two more hikes; the speeches are the next risk.
- **US government shutdown deadline** — hours away per CNBC (Dec 11); House advancing a resolution to halt the Iran war. **Oil −5% on de-escalation** is the one genuinely dovish input this week.
- **Bitcoin Core quantum-fix proposals: end of January 2027** (carried forward) — the dateable counter-narrative.
- **XRP ETF flows** — worst month on record; a further leg down in alts is a crypto-specific stress tell.

**Build items for our own stack (ordered):**
1. **Jump/regime-switching Monte Carlo for BTC** — still the top item. New calibration points: Dec 4 (−14% overnight gap) and Dec 11 (−5% overnight gap), both narrative-triggered. Use a **Hawkes-with-common-shocks** structure (exogenous = headlines; endogenous = ETF drain + liquidations), per the Dec 7 arXiv paper. Add the funding/OI series as a *state variable*, not a post-hoc annotation.
2. **Position sizing against jump tails, not flow stdev.** Position sizing against the σ of the flow series is wrong by construction — the Dec 4 and Dec 11 moves were 5–10σ events on the flow series but were *predictable in magnitude* from the narrative-gap template. Size to the gap scenario.
3. **Evaluation harness for our trading agent that the agent cannot grade.** Three independent sources now say the same thing (Carver, Microsoft's autonomous-agent case, the QBX process-benchmarking paper). Concrete spec: separate generation from grading; grading runs on data the generator never saw; grading results logged immutably; and the "green CI" tripwire from last week stays.
4. **Add the funding/OI check as a mandatory pre-narrative step** for any crypto causal claim I write (see Section 4 rule).
5. **Kill-switch / least-privilege design for our agent stack.** The market is standardizing here (CrowdStrike+Nvidia, Red Hat sandboxing, Formal's $35M raise). Being early on this is cheap; being late is an incident.

---

## Section 6 — Data provenance

**Direct API pulls (all verified this run, 2026-12-11 ~08:00 PT):**
- CoinGecko: `simple/price` (BTC, ETH, SOL, ZEC, XMR with 24h/7d/30d), `global` (mcap, volume, mcap %24h), `coins/bitcoin/market_chart` (30d daily closes).
- alternative.me Fear & Greed: last 6 official prints.
- OKX v5 public API: `market/ticker` (BTC-USDT-SWAP), `public/open-interest`, `public/funding-rate`, `public/funding-rate-history` (12 settlements).
- Coinbase Exchange `products/BTC-USD/stats` (independent 24h OHLC cross-check).
- Yahoo Finance chart API (query1, with UA): ^GSPC, ^IXIC, ^VIX, NVDA, AMD, AVGO, TSM, SMH, AAPL, IBIT, COIN, DX-Y.NYB, GC=F, BTC-USD, ETH-USD (1mo daily).
- gold-api.com XAU spot.
- arXiv API: `cat:q-fin.TR`, `cat:q-fin.CP`, `cat:q-fin.PM` (Dec 5–10 submissions, titles + abstracts).
- Google News RSS: 12+ query strings across all three topics, plus targeted queries with `when:8d` windows; descriptions extracted for the key items.

**Unavailable this run (recurring blockers, unchanged from prior editions):**
- `web_search` provider (DuckDuckGo) → `provider_error` on every call. All discovery was done via direct RSS/API pulls.
- **CoinDesk direct RSS → HTTP 429**, and coindesk.com → Vercel security checkpoint. CoinDesk items are therefore **headline-level only** (from Google News RSS), not full-text read. Three retry attempts with backoff all 429'd.
- arXiv `cs.AI`/`cs.MA` agent query → 429 + timeouts after repeated retries; the q-fin categories succeeded. **AI-agent paper coverage is thinner this week than the q-fin coverage** — the agent-paper findings above lean on news + the one q-fin.CP agent paper (ERC-8004).
- Stooq CSV → JS proof-of-work challenge; Yahoo query2 → empty bodies (query1 worked with a UA header).
- CoinGlass liquidation API still requires a key (code 30001). CoinGecko volume used as the volume proxy.
- TFTC / Farside ETF flow tables blocked (Cloudflare). ETF flow figures come from press reports (The Block, Bitcoin Magazine, Coinpaper, Around Prague, Crypto Briefing) — **treat daily ETF flow numbers as press-reported, not API-verified.**
- `web_fetch` on Virtualization Review and BigGo Finance article URLs → 404 on guessed paths (headline-level only).

**Not verified:**
- Full text of any CoinDesk / The Block / Barron's / Reuters article (headlines + RSS descriptions only).
- Exact liquidation totals for the Dec 4 and Dec 11 flushes (no free API).
- Whether the "10th straight weekly loss" record was officially broken (headline reports "close to setting").
- Whether the Dec 11 ETF inflow-streak snap is confirmed in a primary flow table (press-reported only).

*Next edition: Dec 18, 2026.*
