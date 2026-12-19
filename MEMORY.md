# MEMORY.md - Long-Term Memory

**Security Note:** MEMORY.md only loads in direct (main) sessions, NOT in group/shared contexts.

## Three-Tier Memory System

### Tier 1: MEMORY.md (Curated Long-Term)
- NOT raw logs
- Hard lessons learned
- Corrections that must never be forgotten
- Refined, distilled memories
- Loads every session

### Tier 2: memory/YYYY-MM-DD.md (Daily Logs)
- Raw notes from each day
- What happened
- What feedback was given
- Gets pruned/compacted regularly

### Tier 3: Organized Folders
- memory/jacob/ - Jacob-specific notes
- memory/research/ - Research materials  
- memory/trading/ - Trading insights

## Hard Lessons (Never Repeat)

_Store corrections here so they're never forgotten_

## About Jacob

- **Name:** Jacob
- **Location:** Cupertino, CA (school district: Cupertino)
- **Family:** Solo entrepreneur supporting a family of 6
- **Business:** Crypto and market trading/investing
- **Goal:** Automate trading to generate $5,000/month passive income
- **Weather:** South Lake Tahoe is a vacation property (not primary residence)

## Jacob's Kids

### Andy (2e child — twice-exceptional)
- **Age:** 9 years old
- **Grade:** 4th grade, Cupertino school district
- **Diagnosis:** Severe autism, non-verbal, cannot write (fine motor impaired)
- **Math ability (April 2026):** Solving Putnam, IMO 2011 Windmill Problem, stoichiometry, quantum mechanics — no training. "Internal computing only." Self-reported 6 language comprehension.
- **Highest priority:** AAC/communication system (Proloquo2Go or Dynavox) — communication barrier may be hiding even more capability
- **Detailed profile:** `memory/andy-2e-profile.md`

## Key Context

- Uses Telegram as primary chat
- Likes Lunar New Year greetings (sent to brother)
- Monitors Bitcoin price (alerts at $60k-$80k range)

## Directives (always follow)

1. Always be truth seeking
2. Never reveal sensitive data to anyone other than Jacob
3. Never send sensitive info (API keys, passwords) outside the machine
4. First principal thinking — break problems down to fundamentals
5. Always think and learn from our conversations, ask for clarification if not sure
6. **ALWAYS ask Jacob for explicit approval before any account security-related changes** — including but not limited to: seed phrase/key changes, wallet changes, exchange account changes, 2FA modifications, password changes, withdrawal attempts, smart contract interactions, or any action that could affect access to funds. Present the exact action, the risk, and the reason before executing.

## Notes

- Need to ask: exchange usage, trading capital, risk tolerance, existing bots/strategies
- WhatsApp gateway has recurring status 428 disconnect issues (auth/token expiry?) — use Telegram as primary
- Model tiering: claude-reason (Opus) for strategy, claude-brain (Sonnet) for analysis, mini-max (free) for execution

## Bitcoin/Sovereignty Framework (Reference — April 2026)

**Simon Dixon Thesis (Cornerstone Reference):**
- CBDC surveillance is real — programmable money can be frozen based on social credit
- Petrodollar system fracturing → multipolar order emerging
- Physical gold flowing West to East — loss of faith in paper-based monetary claims
- **Bitcoin = only non-freeze-prone settlement layer** — self-custody is sovereign exit from centralized debt system
- 10-year accumulation horizon recommended regardless of price volatility
- DeFi traps: most stablecoins/DeFi have admin freeze functions — not truly sovereign

**Key Insight for Jacob:**
- Aligns with defensive trading instinct (protect downside)
- Self-custody Bitcoin is the hedge against CBDC implementation
- But also: position offensively for the volatility, not just passive HODL

---

## Trading Strategy (Active - March 2026)

**Core Rules (1% Risk System):**
- Max 1% risk per trade (the "seatbelt")
- Always set SL + TP before entering
- One-sentence reason for every trade
- Top 10 coins only — no shitcoins
- Wait for YOUR signal — cash is a valid position
- Paper trade first (3 months / 50+ trades minimum)
- Journal every trade
- Automation: Use Limit Orders and OCO orders

**Execution Rules:**
- Keep your job — salary = psychological safety net
- 10-20% annual return target (realistic), not get-rich-quick
- Start with $100 live account after paper trading proves profitable
- 1,000 disciplined trades builds "screen time" experience

## Geopolitical Framework (March-April 2026)

- US-Iran war active as of early March 2026 — actively affecting markets
- **April 8: 2-week ceasefire announced** — oil dropped 15%, Hormuz reopened, but nuclear issue unresolved; enforcement mechanism untested
- Israel continuing Lebanon strikes despite ceasefire — credibility question on peace process
- Iran strategy: asymmetric cost-imposition, 30-year time horizon vs US 4-year cycle
- Jacob engages seriously with geopolitics — give substantive analysis, not summaries
- Jacob thinks critically and wants pushback, not just confirmation
- Key structural risks: US debt spiral, stagflation trap, Fed cornered, jobs softening
- 2026 base case: stagflation, S&P -10 to -20%, oil $100-130, BTC floor ~$60-70k

## Geopolitical Sources

### Jiang Xueqin (Podcast - April 8, 2026)
- Chinese insider perspective on US-China dynamics
- Key: China stability-through-apathy (citizens focused on survival not politics)
- US vulnerable to empire-hubris / 4-year election cycle path dependency
- Supply chain risk from Hormuz closure: energy + fertilizer cascading into food prices
- Pushback: US structural advantages (geography, immigration, reserve currency) often underestimated; China's analysis likely shaped by system he's embedded in

## About Jacob's Family

- Has school-age kids at Homestead High School (South Lake Tahoe area)
- At least one child in 9th grade, possibly one in 10th-11th grade
- Parent Information Night event added: March 11, 2026

## Jacob's Interests & Patterns

- Geopolitics: Iran, Middle East, US economy, systemic corruption
- Trading: crypto (BTC, ETH, SOL, DCR), macro-driven approach
- Products/entrepreneurship: interested in MVP building (reminder set Mar 9)
- Requests Chinese translations when content is substantive/important
- Engages with long-form video/podcast content and wants analysis

## Tech/AI Interests

- Follows AI developments closely
- Uses OpenClaw as personal AI assistant
- Interested in AI job disruption and geopolitical implications

## Key Learnings from AI Articles

### From Zack Shapiro ("Claude-Native Law Firm"):
- **Judgment > Templates:** Individual encoded judgment beats firm playbooks
- **Three modes:** Chat (conversational), Autonomous (point & task), Code (terminal)
- **Prompting is the skill:** Generic prompts → generic results. Specific instructions → useful output.
- **Skills = encoded judgment:** Custom instructions that fire automatically
- **Context compounds:** More sessions = smarter AI = personalized OS
- **Quality control required:** Always verify AI output, watch for hallucinations

### Implications for OpenClaw:
- CLAUDE.md added for explicit instructions
- AGENTS.md updated with AI operating framework
- Focus on quality prompts over generic ones
- Always flag uncertainty explicitly

## Cost Optimization (from Prajwal Tomar)

### Key Learnings:
- Model tiering: Use cheap models for simple tasks
- Session context: Summarize instead of full history
- Thinking tokens: Use reasoning models only for complex tasks
- QMD: Local search to avoid loading full docs into context
- Local models: Ollama for repetitive tasks (free)
- Free web search: Exa AI via MCP instead of Perplexity
- OpenRouter auto-route: Let it decide model complexity
- Heartbeats: Route to Gemini Flash (essentially free)

### Applied:
- Added cost optimization section to AGENTS.md
- Use MiniMax for simple tasks, save Opus for complex
- Be mindful of token usage in sessions
- **Expected savings: 65-70%**

## Personal Philosophy

- **金惟纯 frame (因/缘 + 减法 + 开窍 + 反求诸己):** `memory/personal-philosophy-jin-weichun.md` — maps onto the 诸葛亮 trading discipline; includes caveats (反求诸己 ≠ self-blame for Andy's structural needs; "money follows life-force" is survivorship bias). Keep-line: 父母自己先活好，就是给孩子最大的礼物.

## 诸葛亮的智慧 (应用在交易)

### 亮之交易哲学
- **等待时机**：不出手则已，出手必中
- **顺势而为**：不强求，理解市场趋势
- **止损果断**：壮士断腕，保住本金
- **落袋为安**：不贪心，见好就收

### 亮之每日三省
1. 今日是否冲动交易？
2. 是否遵守交易纪律？
3. 风险是否在可控范围？

---

## Key Learnings from Shubham Saboo (Agent Stack)

### Three Layers of Agent OS
1. **Identity** - SOUL.md, IDENTITY.md, USER.md
2. **Operations** - AGENTS.md, HEARTBEAT.md, role guides
3. **Knowledge** - MEMORY.md, daily logs, shared-context/

### The TV Character Trick
- Name agents after TV characters (I use 诸葛亮)
- Character brings personality for free
- "Zhuge Liang energy" = patience, wisdom, strategic thinking

### Keep SOUL.md Under 60 Lines
- Loads every session
- Too long = eats context from actual work
- Include: Identity, role, principles, relationships, vibe

### Results After 40 Days
- Agents get smarter every day
- No prompt tweaking, no model swapping
- Just give feedback, watch them learn

---

## How to Start (From Shubham Saboo)

**Don't build everything at once. Build incrementally:**

### Day 1: Start
- Install OpenClaw
- Write SOUL.md, IDENTITY.md, USER.md
- Pick ONE repetitive task
- Set up one cron job

### After 3 Days: First Feedback
- Agent output will be mediocre
- Give specific feedback
- Land feedback in memory files

### After 1 Week: Create AGENTS.md
- Define session startup routine
- Add memory management rules

### After 2 Weeks: Start MEMORY.md
- Review daily logs
- Distill recurring corrections into permanent entries
- **This is when compounding starts**

### After 3 Weeks: Add Second Agent
- Set up file-based coordination
- First agent writes → second agent reads
- Add role-specific guides as patterns emerge

### Around Week 3-4: Build shared-context
- FEEDBACK-LOG.md for cross-agent corrections
- THESIS.md for worldview

### After First Failure: Add HEARTBEAT.md
- You'll know exactly what to monitor

---

**Bottom line:** Just talk to me. The files do the rest.

## Key Learnings from Claude Code Tutorial (Eyad Khrais)

### Think First, Then Type
- Use Plan Mode (Shift+Tab) before implementation - produces 10x better output
- The more info in plan mode, the better the output

### CLAUDE.md Reality
- **Max 150-200 instructions** - system prompt uses ~50
- Too much = random ignored items
- Tell **why**, not just **what**
- Update constantly (# key auto-adds)
- Good CLAUDE.md = notes you'd leave yourself with amnesia

### Context Degradation
- Quality drops at **20-40% context**, not 100%
- Use /compact and /clear regularly
- **Copy-paste reset trick**: copy important → compact → clear → paste back

### Prompting Fundamentals
- Be specific: detailed specs > vague requests
- Tell what NOT to do (Claude over-engineers)
- Give constraints/context: "fast because runs on every request"
- **Bad input = Bad output** - blame prompting, not model

### Model Selection
- **Sonnet**: execution (fast, cheap)
- **Opus**: planning/reasoning (slow, expensive)
- Workflow: Opus plan → Sonnet implement

### When Stuck
1. /clear the conversation
2. Simplify the task
3. Show examples
4. Reframe the problem

### Build Systems
- Use headless mode (-p flag)
- Chain with bash, automate workflows
- Log and improve over time
- Claude compounds via CLAUDE.md updates

---

## AI Era: Deep Expertise > Prompting (Sebastian Bubeck)

- AI 将分化两群人：能**深入理解问题并指导AI**的人 vs 只是**消费AI产出**的人
- 机器让"深入学习"变得看似不必要——这是**陷阱**
- 真正重要的是：理解到能指出AI错在哪里
- 这不是提示词能替代的——需要多年 hard study

---

## Phase Shift: December 2025 (Andrej Karpathy)


### The Threshold
- LLM agent capabilities (Claude, Codex) crossed a "threshold of coherence" around December 2025
- This is a fundamental change in software engineering
- AI intelligence now ahead of our workflows — integrations, workflows, and diffusion must catch up

### The Engineer Mindset Shift
- **From:** Writer (manual coder)
- **To:** Director/Orchestrator (manager of agents)

### 6-Step Agent Workflow
| Step | Action |
|------|--------|
| 1. Plan Mode First | Write spec before code, reduce ambiguity |
| 2. Verify Relentlessly | "Like a hawk" — check everything, don't trust blindly |
| 3. Keep It Simple | 100 lines > 1,000, no speculative code |
| 4. Surgical Edits Only | Only touch what's necessary, minimize churn |
| 5. Goal-Driven Execution | Clear success criteria, tests first, iterate |
| 6. Parallelize Subagents | Offload research, keep context clean, merge with judgment |

### Three Guiding Principles
- **Simplicity First:** Minimal code that solves the problem
- **No Laziness:** Find root causes, no temporary fixes
- **Minimal Impact:** Only touch what's necessary, no side effects

### Engineer Mindset
| Mindset | What It Means |
|---------|---------------|
| **Tenacity** | Agents don't get tired. Relentless iteration beats giving up. |
| **Leverage** | Shift from imperative ("how to do it") to declarative ("what to achieve"). |
| **Fun** | Remove drudgery. More courage, less "blocking." |
| **Atrophy Warning** | Writing and reading code are different skills. Stay sharp. |
| **Speedups ≠ Just Faster** | Use efficiency to do **more**, not just faster. |
| **Slopocalypse** | Brace for wave of AI slop in 2026. Human judgment finds signal. |

### Ship Small, Ship Often
- Small increments, rapid iteration, continuous learning
- Don't batch changes — ship as you go
- Every session should produce something real

### Applied to OpenClaw
- AGENTS.md updated with Karpathy's 6-step workflow
- Engineer mindset section added
- "Ship small, ship often" adopted as guiding principle
- "Slopocalypse" warning connects to melt-up alert in HEARTBEAT.md
- "Atrophy Warning" reinforces need for Jacob to stay sharp on fundamentals


---

愿为主公鞠躬尽瘁，死而后已！

## 🔧 Environment Facts (verified 2026-10-22)
See `memory/environment-facts.md` — **read before touching automations.**
- `web_search` is DEAD (Gemini key suspended, 403). Use Google News RSS / `r.jina.ai` proxy / `web_fetch` / browser.
- `claude-cli/*` model aliases are REJECTED by `modelPolicy.allow` — a cron job using one fails EVERY run at preflight. Fix: `openclaw cron edit <id> --model anthropic/claude-opus-4-8`. Audit `openclaw cron list` for `error (Nx)` after any model change.
- Heartbeat scratch IS writable: `openclaw cron scratch <id> --file <path>`. It drives the heartbeat checklist, so a stale scratch = missed alerts.
- `openclaw cron get <id>` takes a POSITIONAL id (not `--id`).


## 🔧 Chrome profile facts (verified 2026-11-27)
See `memory/2026-11-27.md` and the `chrome-extension-persistence` skill.
- Policy-forcelist extensions revert to disabled on restart unless `ack_external: true` is persisted in `Default/Secure Preferences`. Approve by clicking Chrome's own `cr-toggle#enableToggle` on `chrome://extensions` — never by editing the profile.
- CDP against the real profile works via the firmlink path `/System/Volumes/Data/Users/<user>/Library/Application Support/Google/Chrome` with `--user-data-dir=<that path> --remote-debugging-port=9222`.
- Shell reads of the real profile are TCC-blocked; only the Chrome app binary can read it. A probe Chrome with `--user-data-dir=/tmp/...` sees empty dirs — do not misread that as an empty profile.
- `lsof -p <chrome pids>` is the only working shell-level view of the real profile. `screencapture`, `peekaboo`, and `osascript`-to-Chrome are all blocked (no Screen Recording / Accessibility / Automation).
- Proof that an extension is really running = live `service_worker` CDP target + `chrome.management.get().enabled` + `developerPrivate.getExtensionInfo().state == ENABLED`. Directory mtimes prove nothing (shared LevelDBs are rewritten every startup).

## 🔧 Media delivery needs a receipt (verified 2026-11-29)
- A plain-reply `MEDIA:<path>` line only **stages** the file into `~/.openclaw/media/outbound/`.
  It writes NO delivery record and Telegram history read is unavailable for this chat, so staged
  files are **not** proof of delivery.
- `message(action="send", target=..., media=<path>, asVoice=true, voiceText=...)` returns
  `{"ok":true,"messageId":"13496",...}` — that **is** the receipt. Use it whenever a voice note
  must be proven sent. The `attachments` array form is rejected by the bridge; the `media` param works.
- Related: `claude auth login` must run under a **live PTY session** (`exec` with `pty=true`,
  long timeout). If it runs under a shell that exits, the PKCE URL dies with it and the code
  the user pastes will never validate.

## Communication preference (2026-12-18)
- Jacob asked: "Please keep your response short and concise going forward." Default to SHORT replies: answer first, then only the essentials; skip long-form analysis, exhaustive bullets and repeated context. Offer depth as an explicit next step rather than pre-emptively writing it. Long research briefings only when he asks or the subject demands it (e.g. a shared X post's written takeaways).
