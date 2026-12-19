# Metrics — what each one measures, how objective it is, and why it carries its weight

Snapshot **2026-12-19**. Companion files: [README.md](README.md) (the tables), [methodology.md](methodology.md) (cost model, RQI formula, sources).

## Objectiveness scale

| Rating | Meaning |
|---|---|
| ★★★★★ | Programmatically verified, unique answers; independent harness; unpublished or contamination-resistant items |
| ★★★★☆ | Objective scoring, but rubric/grader-dependent, or vendor-self-reported |
| ★★★☆☆ | Objective scoring, yet only an indirect proxy for research quality — or the method is opaque |
| ★★☆☆☆ | Composite with unpublished weights, human-preference, or vendor-card only |

Two further axes matter for papers: **relevance** (math · physics · philosophy) and **saturation** (a benchmark crowding at 80 %+ stops discriminating at the top).

## Tier 1 — the metrics that decide (60 % of the RQI)

### RiemannBench — Surge AI · verified research mathematics · ★★★★★ (scoring) / ★★★☆☆ (independence)
- **What:** research-level maths problems whose answers are unique closed-form expressions, checked programmatically. An answer verifies or it does not — no grader opinion.
- **How reported:** lab-self-reported composite (0–100), aggregated by benchlm.ai / llm-stats.com; ~34 models. Google cited it in the Gemini 4 Neon launch card. Rated Tier A by independent RL-directory reviewers.
- **Variants — do not mix:** *no-tools* (headline, e.g. Neon 84.0) vs *with-tools* (+3–4 pts: Neon 87.2; Helium 82.3 on Google's card). Surge's page also shows **six per-phase boards** (e.g. Neon 33.6) — those are per-phase, not the composite.
- **Caveats:** top is crowding (84 / 80 / 78.7) — one reviewer called it "possibly saturating near 80 %". Still the single most relevant maths signal available.
- **Relevance:** maths ★★★★★ · physics ★★★☆☆ (shared derivation skill) · philosophy ★☆☆☆☆.
- **RQI weight 0.30.**

### CritPt v2 (Hard Subset) — Artificial Analysis harness · research physics · ★★★★★
- **What:** unpublished research-level physics problems written by 60 + physicists, guess-resistant formats (symbolic expressions, numeric arrays, code), executed in a sandbox. "Full" = whole set, "Hard Subset" = the difficult slice. (CritPt **v1** is a different, older benchmark with different numbers.)
- **How reported:** % correct, AA runs every effort tier (Minimal → Xhigh) itself. Published on each OpenRouter model page (`#benchmarks`) — the single source used here.
- **Caveats:** rewards *agentic persistence* — long tool-using grind. Carbon (69.0) beats Neon (60.5) here while losing on FrontierPhysics: the two physics boards disagree for a reason, see "How they compare".
- **Relevance:** physics ★★★★★ · maths ★★★☆☆ · philosophy ☆☆☆☆☆.
- **RQI weight 0.25** (Hard Subset).

### HLE-Diamond — Scale AI + CAIS · expert breadth exam · ★★★★☆
- **What:** Humanity's Last Exam, Diamond subset: 1,000 expert-level, closed-ended questions across maths, physics, CS and humanities, cleaned by Scale; exact-answer / multiple-choice with reasoning trace.
- **How reported:** % correct, AA harness.
- **Caveats:** an *exam*, not research — Scale itself says a high score ≠ autonomous research ability. Public enough for contamination to grow over time. Vendor cards overstate: Helium 69.6 (card) vs **64.7** (AA).
- **Relevance:** maths/physics knowledge breadth ★★★★☆ · philosophy ★★☆☆☆ (some humanities items) · research ability ★★☆☆☆.
- **RQI weight 0.15.**

### FrontierPhysics — Artificial Analysis · frontier physics reasoning · ★★★★☆
- **What:** frontier physics problems with unique verified answers; like CritPt in spirit, different item set, *no* sandbox grind.
- **Caveats:** low ceiling (best = 24.6) → unsaturated, small absolute gaps are meaningful.
- **Relevance:** physics ★★★★★ (derivation-dense work).
- **RQI weight 0.10.** Read together with CritPt: CritPt = grind, FrontierPhysics = derive.

### AA-Omniscience Non-Hallucination Rate — Artificial Analysis · claim discipline · ★★★★☆
- **What:** share of claims that survive checking against provided sources — resistance to fabrication.
- **Why it matters for philosophy:** misattributed concepts and invented references are *the* characteristic LLM failure in humanities papers; no benchmark measures philosophical reasoning directly, so this is the best available proxy.
- **Caveats:** can be gamed by abstaining — always read with Omniscience Accuracy (Hydrogen: 91.5 / 50.5 = cautious; GLM: 88.1 / 26.0 = confidently wrong). Low-effort "quoters" score highest (Carbon Medium 95.8, Argon 95.7).
- **Relevance:** philosophy ★★★★★ · maths ★★★☆☆ (invented lemmas) · physics ★★★☆☆.
- **RQI weight 0.10.**

### AA-Omniscience Accuracy — Artificial Analysis · sourced knowledge · ★★★★☆
- **What:** knowledge questions graded on correctness *and* the presence of verifiable citations; unsourced or wrong-source answers are penalised.
- **Relevance:** philosophy ★★★★☆ (grounded claims), literature work ★★★★☆.
- **RQI weight 0.10.**

## Tier 2 — objective, but indirect (reported, weight 0)

### GDP.pdf — Artificial Analysis · long-document work · ★★★★☆
- **What:** 100 real long-PDF professional tasks graded against 1,275 atomic criteria. The *reading and analysing long documents* skill (literature digestion, 200-page manuscripts).
- **Caveats:** business/finance flavoured. **Re-based December 2026** (better document parsing): old 28.x ≡ new 41.x — same measurement, new pipeline. Lower effort often reads *better* (Neon Low 43.6 > Xhigh 41.0; Hydrogen High 41.8 > Xhigh 38.0). Grok 4.7 wins (45.2).

### Terminal-Bench-Science — Artificial Analysis · scientific tool use · ★★★★☆
- **What:** scientific tasks executed with tools in a sandbox; pass/fail by the task's own checks. Measures lab-bench execution, not paper-quality thinking. Card vs AA: Helium 69.2 (card) / 59.0 (AA).

### Terminal-Bench 4.1 — agentic coding · ★★★★★ (pass/fail)
- **What:** coding tasks in a terminal. **Resolution = the task's own checks pass**, which is *not* the same as user satisfaction.
- **Two sources, two numbers:** (a) AA's own harness — the unitary source in the matrix; (b) the **official board** (terminal-bench.ai, 330 trials per entry, agent + model + effort, publishes tokens and run cost). Harness matters: Grok 4.7 xhigh 38.8 % on the board (via "Grok Build") vs 24.2 % in AA's harness; Carbon's board run used the "Antigravity CLI" agent. The board is also the **only source of per-trial token counts**, hence the basis of the cost model.
- **Relevance:** "can it run the computation/experiment". Not scholarship.

### MLCR-AA — long-context reasoning · ★★★☆☆
Composite, synthetic; reasoning over very long contexts. Relevant to long manuscripts and proof-first papers. AA has not run it for Helium.

## Tier 3 — use with caution (weight 0)

| Metric | What | Rating | Why it's peripheral |
|---|---|---|---|
| **MKA Climb** | multi-domain knowledge (Google-card & AA) | ★★☆☆☆ | method opaque; Gemini 53–56 band tells you little |
| **MMMU-Pro** | multimodal academic exam (charts/diagrams) | ★★★☆☆ | irrelevant for text papers; Carbon 89.0 is an AA *Medium*-effort run |
| **AA Intelligence Index (v5.x)** | composite across many benchmarks | ★★☆☆☆ | weights unpublished; directional only |
| **AutomationBench-AA / FrontierCode-AA 2.0** | long agentic workflows / coding | ★★★☆☆ | useful for "agent throughput", not research; in the raw CSV |
| **Vals AI indices** (Finance, Legal, Vals Index, Vibe Code) | professional domain tasks | ★★★☆☆ | not relevant to papers; in the raw CSV |
| **Design Arena Elo** | human preference on generated designs | ★☆☆☆☆ | raw CSV only |
| **GPQA-Diamond, AIME 2025** | present in AA data | — | `null` for nearly every model here; not used |

## How the metrics compare — and what their disagreements mean

1. **CritPt vs FrontierPhysics (physics).** Carbon wins CritPt (69.0 vs 60.5) but loses FrontierPhysics (12.7 vs 24.6) to Neon. CritPt rewards sustained tool-using grind; FrontierPhysics rewards raw derivation. A physics workflow needs both: Carbon for long agentic runs, Neon for derivation-dense reasoning.
2. **RiemannBench vs HLE-Diamond.** Neon (high) wins both. Helium is strong on RiemannBench (78.7) but weak on HLE (64.7 AA): it *derives* better than it *recalls*. HLE and RiemannBench disagree on the #2 slot for the same reason.
3. **Non-hallucination vs Accuracy.** High discipline with low accuracy = cautious (Hydrogen, Argon). High discipline with very low accuracy = confidently wrong or abstaining (GLM 5.4: 88.1 / 26.0). Never read one without the other.
4. **GDP.pdf vs everything else.** Grok 4.7 wins document reading (45.2) while losing every reasoning board: reading ≠ reasoning. For literature digestion the ranking reshuffles.
5. **Effort effects are metric-specific.** Physics barely moves with effort (Helium CritPt 63.5 High ≈ 63.0 Xhigh; Carbon Medium = High = 69.0); breadth exams and tool tasks gain +7–9 from xhigh (HLE, TB-Science, FrontierPhysics); long documents often get *worse* with more thinking; Grok shows effort *anti-scaling* on physics (37.0 High → 33.5 Xhigh, confirmed on CritPt v1, v2 full and v2 hard).

## What does not exist (and what we substitute)

There is **no benchmark of philosophical reasoning**. The honest proxies are non-hallucination, sourced accuracy, long-document comprehension and long-context reasoning — i.e. "does it represent the literature faithfully" rather than "can it philosophise". Treat any philosophy ranking as a claim-discipline ranking.
