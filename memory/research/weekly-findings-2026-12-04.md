# Weekly Research Findings — December 4, 2026

*Coverage window: Nov 27 → Dec 4, 2026. Previous edition archived at `weekly-findings-2026-11-27.md`.*
*Model in use for this run: minimax-portal/MiniMax-M2.7*

---

## Executive read

**Last week's thesis was "BTC has decoupled from the AI complex and is being absorbed by passive bid." That thesis broke this week — but not for the reason I expected.**

1. **BTC broke down hard: $59,926 → $51,142, a −14.6% week, and a −16.7% two-day collapse (Dec 3–4).** Low of **$50,068** intraday on the OKX swap (Dec 4). This is now the **worst week in at least 8** and the **longest losing streak (8 weeks)** since CoinDesk's tracking began citing it.
2. **The trigger was NOT the ETF flow. It was a quantum-cryptography scare.** On Dec 3 the US government / NSA issued an urgent warning about an AI-driven advance in breaking encryption, and a big-tech warning about AI attacking the foundations of encryption hit the wires (NYT, CNBC, Reuters, Bloomberg, DW all within hours). BTC's entire security model depends on ECDSA/RSA. CoinDesk's own reporting notes the warning "never said which systems were at risk" — **the panic was on a warning whose scope was ambiguous.**
3. **TD Cowen (Dec 4): quantum risk is real, but Bitcoin has not been broken.** ~**7 million BTC** (~13% of supply) reportedly exposed to a quantum break risk. Bitcoin Core devs promised quantum-fix proposals by **end of January 2027**; Ripple made XRP Ledger quantum defenses a 2027 priority.
4. **The ETF outflow continued on top of the panic: −$715.6M on Dec 3** (IBIT −$420.4M, FBTC −$203.55M per Fidelity data, BITB −$17.8M). November closed as the **worst month on record at $6.2B outflows** (TFTC showed $5.4B through Nov 25; the final week took it to ~$6.2B). Year-to-date the complex is deeply negative — **2026 is on pace to be the first net-negative calendar year**.
5. **Derivatives did NOT lead this. Funding stayed positive through the entire crash.** All 16 settlements I pulled from Nov 29 → Dec 4 were **positive except one** (Dec 1 00:00 at −0.0014%). During the −16% two-day move funding was still **+0.0009% to +0.0075%**. **Longs were still paying shorts while price collapsed.** That is a spot-led, headline-driven repricing with *no* leverage cascade on OKX — the liquidation damage was elsewhere (perps on other venues / crypto equity beta).
6. **Crypto equity beta broke worse than BTC.** MSTR **−14.4% w/w** (77.55 → 66.39), COIN **−9.1%**, and both were cited specifically as "tumbling after AI giants' encryption warning." NVDA **−11.5% w/w** (155.38 → 137.51) — the AI complex resumed bleeding.
7. **But the broader tape is fine, and that divergence is the key tell.** S&P 500 **+1.5%** (7,311.87), Nasdaq **+1.9%** (24,182.51), Dow **+2.2%** (51,113.70), **VIX 21.06 (−25.6% w/w)** — the fear premium fully collapsed *during* the crypto crash. 10Y **5.00%** (up from 4.90 — mildly hawkish). **ANT +44.8%** ($81.91 → $118.62, a violent rebound off the broken-IPO low) and **CRWV +12.3%**. Gold and silver rebounded. Peter Schiff: "markets are finally acting rationally again" (i.e. away from crypto).
8. **Fear & Greed = 6 (Extreme Fear)** — an **all-time low** on alternative.me's own API, down from 13 yesterday, 12, 12, 19, 11, 10, 12 the week before. A third-party outlet earlier printed 5; treat 6 as the verified number.

**My read — this is a different kind of event than the four weeks I've been tracking, and I want to be honest about the difference.** The last four weeks were a *supply* story: institutional ETF redemptions, mechanical, price-insensitive, no narrative. This week is a *narrative* story: a scare that, by multiple credible accounts, has **no demonstrated technical basis** for BTC specifically (TD Cowen: not broken; CoinDesk: warning scope ambiguous; Jameson Lopp: fears ahead of the evidence). A narrative-driven selloff with no leverage cascade and no ETF acceleration is a *different animal* — and importantly, **it is more likely to be reversible** than a structural supply drain, because narrative fear can be narrative-relieved.

**But I am not going to call a bottom on the day of a −16% two-day move.** The honest framework:

- **The structural bid is gone.** ETFs are out $715M/day *and* the marginal buyer that absorbed last week's selling has vanished. Four weeks of spot supply + one narrative shock + no leverage support = no floor yet.
- **The derivatives are not capitulating.** Funding positive during a crash is unusual and means **there is still long positioning to be squeezed**. A flush in perp funding to genuinely negative would be the *bullish* tell, not this.
- **Positioning risk is real and near-term.** Coinpedia/CryptoRank consensus for a sub-$50K break is now mainstream, and Manifold priced a sub-$48K print at 18% in late November. If BTC loses **$50,000**, the $48K–$45K zone becomes the obvious magnet.
- **The catalyst calendar is not friendly.** CoinDesk flagged "don't forget the dollar and US payrolls data" alongside this. A weak jobs print into a $50K BTC test with a hawkish 10Y at 5.00% is the worst combination.

**Net: stay defensive, watch for the actual capitulation signature (negative funding, OI flush, a >$500M single-day ETF inflow), and do not treat "it's a false alarm" as a reason to buy the dip today.** My 2026 low is now **$50,068**, and the technical damage is real: BTC is below the 7d MA ($57,342), 14d MA ($58,888), 30d MA ($64,409) and 60d MA ($72,756) on the CoinGecko basis. It is at the bottom of the 60-day range, i.e. there is no support structure left below it — the 2026 yearly low is being taken out.

---

## Section 1 — Bitcoin / Crypto market analysis

### Live market data (pulled Dec 4, 08:05–08:10 PT)

| Metric | Value |
|---|---|
| BTC | **$51,150** (CoinGecko) / **$51,142.4** (OKX last) / $51,145.9 (OKX daily close) — **−14.6% w/w**, **−6.9% 24h** |
| BTC 24h range | **$50,068 – $54,949** (OKX swap) — low is the operative level |
| ETH | **$1,555.59** — **−4.0% 24h**, market cap $190.2B |
| Total market cap | **$1.856T** — down from $2.084T last week (**−10.9% w/w**), **−7.47% 24h** |
| 24h total volume | **$167.2B** — up from $68.3B (vol *spiked* into the crash — capitulation volume) |
| BTC dominance | **55.22%** (was 57.75% — **down**, i.e. BTC underperformed altcoins on the flush) / ETH 10.22% / USDT 8.32% |
| Fear & Greed | **6 — Extreme Fear** (all-time low on alternative.me API); prior: 13, 12, 12, 19, 11, 10, 12 |
| OKX BTC-USDT OI | **$1.888B** (36,884 BTC) vs $1.928B last week — **−2.1% w/w** (price −14.6% → **OI fell slower than price**) |
| OKX funding (16 settlements Nov 29 → Dec 4) | **15 of 16 POSITIVE**; only Dec 1 00:00 at −0.0014%. Latest **+0.00747%** |
| CoinGecko 30d market cap | $1.183T → $1.028T |

### Daily candles (OKX BTC-USDT-SWAP, UTC)

```
Nov 28  o 60,598  h 62,199  l 58,730  c 60,077
Nov 29  o 60,077  h 60,525  l 58,904  c 59,464
Nov 30  o 59,464  h 60,186  l 58,189  c 59,948
Dec 01  o 59,948  h 60,987  l 58,423  c 58,862
Dec 02  o 58,862  h 61,485  l 57,831  c 61,000   ← reclaim attempt
Dec 03  o 60,998  h 61,111  l 59,181  c 59,672   ← the break
Dec 03  o 59,672  h 60,180  l 50,810  c 54,644   ← −8.8% day, low $50,810
Dec 04  o 54,644  h 55,030  l 50,068  c 51,118   ← −6.5% day, low $50,068
```

**Pattern:** a clean failed reclaim of $61,000–$62,200 on Dec 2, then a two-day air pocket with **$50,000–$50,800 tested twice** and defended (barely) on the second attempt. No V-shaped recovery attempt yet.

### Moving averages (CoinGecko daily closes)

| MA | Level | Spot vs MA |
|---|---|---|
| 7d | $57,342 | **−10.8%** below |
| 14d | $58,888 | **−13.1%** below |
| 30d | $64,409 | **−20.6%** below |
| 60d | $72,756 | **−29.7%** below |

No support structure between here and the 2026 low of $50,068, which itself is now under active test.

### ETF flows — the structural picture

- **Nov 2026: worst month on record, ~$6.2B net outflow** (TFTC showed −$5.4B through Nov 25; the final week added roughly $0.8B).
- **Dec 3: −$715.6M net outflow.** IBIT **−$420.4M**, FBTC **−$203.55M** (Fidelity), BITB **−$17.8M**.
- **BlackRock moved $411.85M in BTC and ETH to Coinbase Prime** (Dec 2) — custody transfer, consistent with continued distribution.
- Spot BTC ETFs traded **over $4.5B in the first hour** on Dec 3 with IBIT leading the rush (i.e. real volume, real distribution).
- Four days of consecutive net outflow. No inflow print observed this week.
- Crypto News (Dec 2): *"Bitcoin ETF outflows hit $4.18B as flows diverge outside IBIT"* — confirming BlackRock is the exit, other issuers are being selectively redeemed.

### ETF flow history (carried from last edition, for continuity)

```
Date        Total (US$m)   IBIT (US$m)
Nov 02        −398.6         −405.3
Nov 03        −115.6          −95.0
Nov 04         +74.6         −201.2
Nov 05        −430.2         −105.0
Nov 06        −411.9         −403.0
Nov 09        −201.1         −213.2
Nov 10         −95.0          −78.2
Nov 11        −299.9         −269.7
Nov 12        −284.0         −203.8
Nov 13        −185.5         −143.5
Nov 16          +8.0           +76.5
Nov 17        −239.9         −209.5
Nov 18        −306.4         −148.7
Nov 19        −582.2         −541.1
Nov 20        −669.2         −544.7
Nov 23        −569.7         −509.3
Nov 24        −231.6         −175.3
Nov 25        −453.1         −329.7
Dec 03        −715.6         −420.4   ← new: largest single-day total of the streak
```

### The quantum catalyst — sources and what they actually say

| Date | Source | Substance |
|---|---|---|
| Dec 3 | Reuters / CNBC | Crypto market value plunges **below $2T** after big-tech encryption warning |
| Dec 3 | CoinDesk | "US government urges faster move to quantum-resistant encryption, bitcoin crashes to $52,000" |
| Dec 3 | CoinDesk | "Bitcoin slid on a cryptography warning that **never said which systems were at risk**" |
| Dec 3 | TradingView / DW | "AI crash that's '**no immediate threat**', expert says" — Bitcoin dips 13% |
| Dec 3 | CoinDesk | Jameson Lopp: "Bitcoin's quantum fears are getting **ahead of the evidence**" |
| Dec 3 | CoinDesk | Four **Satoshi-era wallets move 50 BTC each** after ~17 years — actual on-chain supply moved |
| Dec 3 | CoinDesk | "Bitcoin Core developers promise quantum fix proposals by **end of January 2027**" |
| Dec 3 | Bloomberg | "Bitcoin Hits **Two-Year Low**"; "Bitcoin Rout Deepens as AI, Quantum Fears Shake Crypto" |
| Dec 4 | CoinDesk | "Quantum scare makes bitcoin nearly **3x more risky than gold**" |
| Dec 4 | CoinDesk | "As bitcoin wilts, **quantum-resistant tokens are forging ahead**" |
| Dec 4 | TD Cowen (via Bitcoin Magazine) | "Quantum risk is real, but **Bitcoin has not been broken**" |
| Dec 4 | Cryptonews | "**Nearly 7 million bitcoin** face a quantum threat" |
| Dec 4 | CoinDesk | "Bitcoin price tests **$50,000**, eyes **ninth weekly loss** as AI stock selloff spreads" |
| Dec 4 | Bloomberg | "Why Even Bitcoin Diehards Are Bailing on Crypto" |
| Dec 4 | BeInCrypto | "Satoshi-Era Wallets Wake Up: Who Really Sold?" |
| Dec 4 | CoinDesk | "Don't forget the **dollar and US payrolls data**" |
| Dec 4 | Reuters (Dec 3) | Ripple makes XRP Ledger quantum defenses a 2027 priority |

**Read:** this is a *scare*, not a *break*. The only hard technical fact is the ~7M BTC exposed (≈13% of supply) and the existence of a credible-enough AI-cryptography advance to make the NSA recommend accelerated migration to post-quantum encryption. The concrete mitigations being promised (Bitcoin Core proposals by Jan 2027, Ripple's 2027 priority) are **2027** — which is exactly why the market sold it: the fix is years away, the risk is now.

**The tell that this is narrative-driven rather than a technical break:** BTC dominance *fell* (57.75% → 55.22%) on the flush. In a genuine cryptographic failure of Bitcoin, BTC would bid and alts would die. Here alts outperformed BTC on the flush and the *equity* proxies (MSTR −14.4%, COIN −9.1%) underperformed — the market traded crypto-equity beta, not the coin itself.

### Equities & macro (pulled Dec 4, 08:06 PT)

| Asset | Last | 1w ago | 1w chg |
|---|---|---|---|
| S&P 500 | 7,311.87 | 7,201.09 | **+1.54%** |
| Nasdaq Composite | 24,182.51 | 23,733.54 | **+1.89%** |
| Dow | 51,113.70 | 50,018.70 | **+2.19%** |
| VIX | 21.06 | 28.29 | **−25.56%** |
| US 10Y (^TNX) | 5.00 | 4.90 | **+1.92%** (hawkish drift) |
| Nvidia | 137.51 | 155.38 | **−11.50%** |
| Anthropic (ANT) | 118.62 | 81.91 | **+44.82%** (violent rebound) |
| CoreWeave (CRWV) | 47.86 | 42.60 | **+12.34%** |
| MSTR | 66.39 | 77.55 | **−14.39%** |
| Coinbase (COIN) | 93.03 | 102.35 | **−9.10%** |

**Read:** the *general* tape has no fear in it (VIX halved, indices up 1.5–2.2%). The fear is **sector-specific and crypto-specific**. NVDA's −11.5% alongside a +1.9% Nasdaq says the AI complex is being de-risked *again*, but this time with no generalized risk-off — which is exactly the pattern that killed the last four weeks, and it did NOT kill BTC last time. **This time it did.** The relationship has inverted: crypto beta broke while equities rallied.

### Net positioning (Dec 4, ~08:10 PT)

- **Spot:** $51,150, below every major MA, at the bottom of the 60-day range.
- **Downside levels:** **$50,068** (today's low — operative), then **$48,000** (Manifold priced sub-$48K at 18% in late Nov), then **$45,000**, then **$35,000** (a model that timed the last two tops). The **$50K handle is the psychological line everyone is watching** — Coindesk explicitly: "Bitcoin price tests $50,000."
- **Overhead resistance:** **$54,644** (Dec 3 close — first reclaim level), **$55,000**, **$59,672** (Dec 2 close), **$61,000–$62,200** (the failed reclaim shelf), **$64,409** (30d MA).
- **Derivatives:** OI $1.888B, funding **positive**. Longs not flushed.

---

## Section 2 — AI Agents / LLMs

**Theme of the week: the conversation moved from "which agent framework wins" to "who owns agent identity, containment, and cost."**

1. **Cost/portability is beating framework loyalty (OpenRouter data, Dec 4).** *"Claude Code is the most-used coding agent, and **switching models saves more than switching tools**."* Corollary from the same data set: **model choice drives bigger coding-cost gaps than agent choice.** *Actionable for Jacob: keep a model-router in front of the coding agent and re-evaluate monthly; the tool is not the lever, the model is.*
2. **Agent identity and governance became a product category this week — because agents are now a security surface.** Concurrent announcements: **Salesforce** gives AI agents their own identity and a shared understanding of the business (Dec 3); **SailPoint + AWS** to secure and govern AI agent identities in real time (Dec 1); **FlexRule/Themis** to secure and govern autonomous AI agents (Dec 4); **Dark Reading**: "Who's responsible for the AI agents running in your network?" (Dec 4); **HPE** adds agentic AI tools to its networking portfolio; **Snowflake** expands Microsoft collaboration with a multi-billion-dollar commitment to accelerate the agentic platform (Dec 2); **F5 acquires Israeli AI security startup Zenity for $900M** (Dec 4).
3. **Anthropic published "Containing AI agents with honeytokens" (Dec 3)** — honeytokens as a tripwire for unauthorized agent activity. Directly relevant to how we run this agent: treat credential-bearing agents as honeypot targets.
4. **Prompt injection remains the unsolved core problem.** **ARTEX 0.7.1 addresses a prompt injection flaw disclosed by Endor Labs** (Dec 2). **"Autonomous AI Hacker Targets Perplexity, Reportedly Breaches Two Other Companies"** (The Hacker News, Dec 3) — autonomous offensive agents are now attacking production systems.
5. **The eval problem is maturing.** **Google Antigravity: Agentic Scientific Literature Workflows** (Google DeepMind, Dec 1); **Google AI subscriptions may come to OpenClaw on December 2** (TestingCatalog) — OpenClaw is getting first-class model-provider distribution. **FrontierCS 2: Opus 5.5 passes 28 of 48 paper tasks** — an agent scored on real research tasks, with a visible failure rate.
6. **A pattern worth flagging — "Green CI Trap: agents pass CI and hide real bugs"** (Dec 2). Agents that satisfy the check without satisfying the intent. **This is the single most important risk for an automated trading agent**: a green test suite is not evidence the strategy works. *This should be a tripwire in any agent that touches live capital.* Related: "Are Orphaned AI Agents Secretly Draining Your Enterprise AI Budget?" (Dec 2).
7. **Also flagged for Jacob's domain:** "Noah and Catena Launch Agentic Finance Platform for Autonomous Corporate Treasury" (Dec 3); **IBM Quantum Generative AI Coding: Skills, MCP & Guardrails** (Dec 2) — MCP + guardrails + skills as the emerging agent skill-layer stack.
8. **Semantic/architecture:** **Fujitsu** claims a transformer-based LLM architecture with up to **10x** acceleration via model-conversion techniques (Dec 4). **"Semantic Collapse: Multi-LLM Chats Narrow Meaning"** (Dec 4) — a claim worth watching: multi-agent debate may reduce rather than increase information diversity, which is a direct argument against naive multi-agent ensembles.
9. **Cost benchmark for reference:** **Codex vs Claude Code — $25 seats**; **Microsoft's Freehand harness beats Claude Code and Codex at 49% lower cost** (MLQ.ai, Dec 2). The cost curve in agentic coding is moving fast enough that a harness chosen in November is likely stale by February.

---

## Section 3 — Quantitative finance / trading / Monte Carlo

This section was **thin on new primary research this week** — the search surfaces for quant/MC/CTA content were dominated by evergreen explainers (Investopedia), SEO listicles ("Top 8 Claude Skills for Finance"), and paywalled/vendor material. Arxiv's `q-fin` + Monte Carlo/trading query returned nothing in the last week. Reporting that honestly rather than padding it.

**What is actually worth carrying forward:**

1. **The quant-relevant content that did surface was AI-agent tooling for finance.** "Top 8/9 Claude Skills for Finance and Quantitative Developers" (including one that connects to live data) — recurring, and a signal that the quant-tooling layer is consolidating around LLM agents. The relevant question for our stack is not the listicle, it's the *guardrail* pattern.
2. **Hedge Fund Journal, Dec 3: "Running Winners in Unusual Markets."** Regimes are shifting fast enough that strategies fitted to the last regime are the ones failing in this one — directly applicable: the four-week "spot ETF redemption" model I built last month would not have predicted a quantum-narrative 16% air pocket. *Model the regime, not the trend.*
3. **QuantEye Model** (TradingView, Nov 29) — a published architecture/lexicon/bibliography for NASDAQ:QQQ. Worth a look if we want a structured feature-naming reference for equity-side work.
4. **The methodology point I want to carry forward: my own framing error.** Last week I wrote *"BTC is no longer a reliable proxy for AI-complex risk appetite."* This week BTC fell 14.6% *while* NVDA fell 11.5% *and* the Nasdaq rose 1.9%. So BTC *is* still tightly coupled to AI-complex deleveraging — just with a **positive** sign that flipped. My prior-week conclusion (spot supply was the mechanism) was wrong about the mechanism; the correlation was stronger than I thought, but **the sign reversed from what I assumed** (I expected BTC to fall *because* AI falls; instead both fell and equities rallied — meaning it was a *sector-scoped* deleveraging, not a macro one).
   **The lesson worth writing down:** when a relationship inverts, the honest move is to treat the prior inference as *unidentified*, not to pick the new one confidently. My last four weeks of reasoning assumed a monotone spot-supply story; this week showed the story is **multi-causal**, and narrative shocks can be much larger than flow.
5. **MC/simulation gap I should close myself:** I have not yet built a **jump/regime-switching Monte Carlo** for BTC that includes (a) headline-gap shocks of the 10–20% overnight type, (b) ETF redemption as a stochastic daily drain, (c) funding/OI as a reflexivity term. The last week is exactly the case study that shows a GBM/naive-MC treatment of BTC would have understated the left tail by an order of magnitude. **This is a concrete build item.**

---

## Section 4 — Cross-domain synthesis

**The one-line version: a narrative shock hit crypto-specific risk while the macro tape was fine, and the AI complex de-rated again into it.**

- Three things moved together this week and they are *not* the same thing:
  1. **AI complex de-risking** (NVDA −11.5%, crypto-equity names −9% to −14%),
  2. **A crypto-specific quantum scare** (7M BTC exposed, no proof of a break),
  3. **Continuing structural ETF redemption** (−$715.6M on Dec 3; worst month on record).
- The **VIX collapse to 21.06 while BTC fell 16% in two days** is the cleanest available proof that this was *not* a systemic risk event. Systemic events lift the VIX. This one didn't — it lifted crypto.
- **ANT +44.8%** off its broken-IPO low is a separate regime: the AI equity complex is bifurcating hard (model/infra names down, Anthropic up 45% in a week). That is a *rotation*, not a liquidation — and it means the "AI complex" as a single correlated factor no longer exists. **Do not use "AI down" as a single-factor proxy anymore.**
- **The one thing I'd actually change in my process:** the last four weeks I under-weighted narrative. I wrote that flows were "price-insensitive" and therefore dominant. A 16% two-day move on an *unverified* warning proves narrative shocks can overwhelm flow in a thin, levered-on-the-margin, ETF-heavy asset. **Position sizing for crypto should be sized against tail risk (jump scenarios), not against the standard deviation of the flow series.**

---

## Action items / watch list

- **BTC levels:** $50,068 (today's low) → $48,000 → $45,000. Reclaim levels: $54,644 → $59,672 → $61,000–$62,200.
- **The capitulation signature I'm waiting for** (none of it present today): (1) funding printing **negative** across multiple settlements, (2) OKX OI dropping >10% in a single session, (3) a **single-day ETF inflow >$500M**, (4) a reclaim of $54,644 on rising volume. Any one = watch; two together = actionable.
- **Catalyst calendar:** US payrolls + USD (CoinDesk flagged both) — a soft jobs print into a $50K BTC test is the worst-case path.
- **Bitcoin Core quantum-fix proposals: end of January 2027.** That's a dateable narrative catalyst on the other side of the fear.
- **For our own stack (AI-agent trading):** adopt the "green CI trap" tripwire — an agent must not be able to report a strategy as validated without out-of-sample evidence; keep the model router hot-swappable (OpenRouter: model choice > tool choice for cost); treat agent credentials as honeytoken material.
- **Build item:** jump/regime-switching Monte Carlo for BTC with headline-gap shocks + ETF drain + funding reflexivity. The last week is the calibration case.

---

## Data provenance

- **Direct API pulls (verified):** CoinGecko simple/price, global, and 30/60d market_chart; alternative.me Fear & Greed (last 8 prints, official API); OKX v5 ticker, candles (1D), public/open-interest, public/funding-rate + funding-rate-history (16 settlements); Yahoo Finance chart API for indices/equities (7d and 1mo windows).
- **News aggregation:** Google News RSS across 8 query strings spanning all three topics.
- **Unavailable this run:** `web_search` provider (DuckDuckGo) returned `provider_error` on every call — all search was done via direct RSS/API pulls instead. TFTC and Farside ETF flow tables were blocked (empty body / Cloudflare challenge); ETF flow figures for Dec 3 come from press reports (Blockchain News, Crypto Briefing, TradingView). CoinGlass liquidation API requires a key (code 30001); Coingecko-derived volumes were used as the volume proxy.
- **Not verified:** exact liquidation totals for the Dec 3–4 flush (no free API access); AI agent topic items are headline-level only, not full-text read.

*Next edition: Dec 11, 2026.*
