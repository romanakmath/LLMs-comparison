# LLM comparison for research work — maths · physics · philosophy

**Snapshot 2026-12-19** · single-source benchmark matrix + AI Pro quota economics + a reproducible Research Quality Index.

Purpose: choose models for writing and checking scientific papers (mathematics, physics, philosophy) under a Google AI Pro subscription (models used through the Antigravity CLI `agy`) alongside API access to GLM and Grok. OpenAI and Anthropic models are deliberately excluded.

| File | What |
|---|---|
| **README.md** | the tables, verdicts, reading guide |
| [metrics.md](metrics.md) | every metric: what it measures, objectiveness rating, relevance, caveats, how metrics disagree |
| [methodology.md](methodology.md) | single-source principle, cost model, RQI formula, interpolation, known discrepancies, freshness |
| `data/model_comparison.csv` | curated table, models as rows, all fields + flags |
| `data/sources/aa_benchmarks_openrouter.csv` | raw Artificial Analysis / Vals / Design Arena rows from the six OpenRouter model pages (688 rows) |
| `data/sources/terminal_bench_board.csv` | official Terminal-Bench board, non-OpenAI/Anthropic entries, with per-trial tokens (57 rows) |
| `scripts/build_table.py` | recomputes `$ /task`, tasks-per-100-H, RQI and both markdown tables |

## Verdicts in one paragraph each

**Mathematics.** Neon (high) is the quality king — 84.0 on RiemannBench's programmatically verified research problems, and xhigh adds nothing on maths or physics while costing 1.9×. Helium is the value king: 78.7 no-tools / 82.3 with tools at ~$15 per hard task (~114 Hydrogen-high units), roughly half of Neon's quota draw. Carbon 80.0, Hydrogen xhigh 76.0 follow. GLM 5.4 collapses to 21.6 — fine for drafting, LaTeX and code plumbing, never for unsupervised checkable claims.

**Physics.** Carbon (high): CritPt v2 hard 69.0 and full 82.3, both best measured. Neon xhigh wins the derivation-dense FrontierPhysics (24.6) but loses CritPt (60.5): Carbon grinds, Neon derives — use Carbon for long agentic runs, Neon for derivations. Helium at its *default* High effort scores 63.5 on CritPt hard, the cheapest serious physics available; effort barely moves physics, so don't pay xhigh for it.

**Philosophy.** No benchmark measures philosophical reasoning; the honest proxies are claim discipline and sourced accuracy. Carbon (high) leads on discipline-among-strong-models (non-hallucination 88.6, accuracy 58.3); Hydrogen xhigh is the most truthful strong model measured (91.5) at the cost of breadth; Argon's 95.7 is the best raw number but it is Enterprise-only and weak elsewhere. Neon leads sourced accuracy (60.5) and long-context reasoning (31.7). Grok 4.7 unexpectedly reads long PDFs best (GDP.pdf 45.2) — useful for 200-page manuscripts, not for reasoning.

**Recommended stack on one AI Pro pool:** Carbon (high) for physics-deep and philosophy-critical passes · Neon (high) for maths and derivations · Helium (High, the `agy` default) for volume · Hydrogen (xhigh) when truthfulness outranks brilliance.

## The matrix — models as columns

All quality metrics: **Artificial Analysis runs as published on OpenRouter** (`openrouter.ai/<model>#benchmarks`), snapshot 2026-12-19. RiemannBench: Surge AI (headline composite, no-tools). `n/r` = not reported anywhere verifiable · `~` = interpolated (model not on the official Terminal-Bench board) · `not on board` = absent from terminal-bench.ai. **Bold** = best in row. RQI flags: `†` RiemannBench borrowed from the sibling effort tier, `*` partial (weights renormalised).

| Metric | Neon xhigh | Neon high | Carbon high | Helium xhigh | Helium high | Hydrogen xhigh | Hydrogen high | Argon high | GLM 5.4 max | Grok 4.7 xhigh |
|---|---|---|---|---|---|---|---|---|---|---|
| RiemannBench (verified math) | n/r | **84.0** | 80.0 | 78.7 | n/r | 76.0 | n/r | 74.4 | 21.6 | 57.6 |
| CritPt v2 hard (research physics) | 60.5 | 59.0 | **69.0** | 63.0 | 63.5 | 66.0 | 61.5 | 52.5 | 52.0 | 33.5 |
| CritPt v2 full | 77.4 | 76.6 | **82.3** | 78.9 | 79.1 | 80.6 | 78.0 | 72.9 | 70.0 | 51.4 |
| FrontierPhysics | **24.6** | 20.8 | 12.7 | 20.1 | 11.3 | 14.8 | 11.4 | n/r | 2.2 | 5.7 |
| HLE-Diamond (breadth exam) | **71.3** | 68.4 | 69.1 | 64.7 | 57.1 | 58.8 | 54.9 | 56.7 | 36.9 | 23.2 |
| MLCR-AA (long context) | **31.7** | 28.9 | 19.4 | n/r | n/r | 21.1 | 27.2 | 13.9 | 20.6 | 20.0 |
| Omniscience accuracy (sourced) | **60.5** | 59.4 | 58.3 | 55.9 | 53.8 | 50.5 | 48.2 | 48.3 | 26.0 | 42.7 |
| Non-hallucination rate | 85.6 | 86.1 | 88.6 | 81.9 | 84.2 | 91.5 | 91.3 | **95.7** | 88.1 | 80.0 |
| GDP.pdf (long documents) | 41.0 | 42.0 | 41.2 | 37.4 | 36.4 | 38.0 | 41.8 | n/r | 42.8 | **45.2** |
| Terminal-Bench-Science | **70.0** | 65.7 | 64.8 | 59.0 | 50.0 | 49.5 | 41.4 | 52.9 | 24.8 | 11.4 |
| Terminal-Bench 4.1 (AA run) | 65.2 | 63.6 | **66.2** | 61.6 | 58.1 | 55.1 | 56.1 | 58.1 | 46.5 | 24.2 |
| TB resolution (official board) | 61.2 | not on board | **64.5** | not on board | not on board | not on board | 56.4 | 55.5 | 44.2 | 38.8 |
| Tokens in / out per hard task | 9.50M / 174k | ~9.1M / ~134k | 11.29M / 166k | ~9.5M / ~95k | ~9.1M / ~73k | ~11.2M / ~155k | 10.75M / 120k | 8.26M / 163k | 11.74M / 238k | 16.55M / 70k |
| $ per hard task (list price) | 31.09 | ~29.31 | 48.49 | ~14.96 | ~14.20 | ~17.96 | 17.02 | 36.30 | 17.49 | 33.53 |
| Tasks per 100 Hydrogen-high units | 55 | ~58 | 35 | ~114 | ~120 | ~95 | 100 | 47 | 97 | 51 |
| **Research Quality Index (RQI)** | **68.1**† | 66.8 | 67.6 | 64.9 | 63.0† | 63.8 | 61.5† | 64.8* | 36.6 | 42.0 |
| RQI × throughput (value per 100 H-units) | 37.5 | ~38.7 | 23.7 | ~74.0 | ~75.6 | ~60.6 | 61.5 | 30.5 | 35.5 | 21.4 |
| Notes | ≈ High on maths & physics; +2.9 HLE for 1.9× the price. Choose only for breadth exams. | Maths king: 84.0 on verified research maths. Best long-context reader. Default for derivations. | Physics king (CritPt 69.0 hard / 82.3 full) with claim discipline (88.6). 2.9× Hydrogen's price. | Value king: Neon-class maths at ~$15/task. CritPt flat vs High, so escalate only for HLE/tools. | `agy` default. Cheapest serious physics (63.5). Family-lowest HLE (57.1) — breadth is its weak spot. | Most truthful strong model measured (91.5). Solid physics (66.0), weak TB-Science (49.5). | Quota baseline (=100). Better reader than xhigh (MLCR 27.2, GDP.pdf 41.8) — don't over-think documents. | Enterprise-only. Best non-hallucination measured (95.7) but weak physics (52.5) and long-context (13.9). | Collapses on verified maths (21.6) and frontier physics (2.2); omni-acc 26.0 = unsourced claims. Needs Max. Drafting/LaTeX/code only. | Best PDF reader (45.2). Effort anti-scaling on physics (37.0 high → 33.5 xhigh). Harness-sensitive TB (38.8 board vs 24.2 AA). |

## Economics + score — models as rows

`$/task` = Terminal-Bench tokens per trial × API list price (the AI Pro pool is metered at list price); index: Hydrogen (high) = $17.02 → 100 tasks. GLM and Grok are API-only — their index compares cost against the same baseline. RQI × throughput is only meaningful above RQI ≈ 55.

| Model | TB resolution | Tokens in / out | $ / hard task | Tasks per 100 H | RQI | RQI × throughput | AI Pro | Notes |
|---|---|---|---|---|---|---|---|---|
| Gemini 4 Neon (xhigh) | 61.2% | 9.50M / 174k | $31.09 | 55 | 68.1† | 37.5 | Paid tiers (Plus/Pro/Ultra) | ≈ High on maths & physics; +2.9 HLE for 1.9× the price. Choose only for breadth exams. |
| Gemini 4 Neon (high) | not on board | ~9.1M / ~134k | ~$29.31 | ~58 | 66.8 | ~38.7 | Paid tiers (Plus/Pro/Ultra) | Maths king: 84.0 on verified research maths. Best long-context reader. Default for derivations. |
| Gemini 4 Carbon (high) | 64.5% | 11.29M / 166k | $48.49 | 35 | 67.6 | 23.7 | Paid tiers (Plus/Pro/Ultra) | Physics king (CritPt 69.0 hard / 82.3 full) with claim discipline (88.6). 2.9× Hydrogen's price. |
| Gemini Helium (xhigh) | not on board | ~9.5M / ~95k | ~$14.96 | ~114 | 64.9 | ~74.0 | All plans incl. Free (Antigravity default for Free/Plus/Pro) | Value king: Neon-class maths at ~$15/task. CritPt flat vs High, so escalate only for HLE/tools. |
| Gemini Helium (high) | not on board | ~9.1M / ~73k | ~$14.20 | ~120 | 63.0† | ~75.6 | All plans incl. Free (`agy` default) | `agy` default. Cheapest serious physics (63.5). Family-lowest HLE (57.1) — breadth is its weak spot. |
| Gemini 4 Hydrogen (xhigh) | not on board | ~11.2M / ~155k | ~$17.96 | ~95 | 63.8 | ~60.6 | All plans incl. Free | Most truthful strong model measured (91.5). Solid physics (66.0), weak TB-Science (49.5). |
| Gemini 4 Hydrogen (high) | 56.4% | 10.75M / 120k | $17.02 | 100 | 61.5† | 61.5 | All plans incl. Free | Quota baseline (=100). Better reader than xhigh (MLCR 27.2, GDP.pdf 41.8) — don't over-think documents. |
| Gemini 4 Argon (high) | 55.5% | 8.26M / 163k | $36.30 | 47 | 64.8* | 30.5 | Enterprise only | Enterprise-only. Best non-hallucination measured (95.7) but weak physics (52.5) and long-context (13.9). |
| GLM 5.4 (max) | 44.2% | 11.74M / 238k | $17.49 | 97 | 36.6 | 35.5 | Not on AI Pro (API / GLM subscription) | Collapses on verified maths (21.6) and frontier physics (2.2); omni-acc 26.0 = unsourced claims. Needs Max. Drafting/LaTeX/code only. |
| GLM-5.3-Flash (max) | 37.0% | 24.33M / 460k | $3.88 | 439 | 25.7* | 112.8 | Not on AI Pro (API / GLM subscription) | Below research threshold. Bulk formatting / extraction only. |
| Grok 4.7 (xhigh) | 38.8% | 16.55M / 70k | $33.53 | 51 | 42.0 | 21.4 | Not on AI Pro (xAI) | Best PDF reader (45.2). Effort anti-scaling on physics (37.0 high → 33.5 xhigh). Harness-sensitive TB. |
| Grok 4.7 (high) | not on board | n/o | n/o | n/o | 42.9† | n/o | Not on AI Pro (xAI) | Better physics than xhigh (37.0), but unmeasured on the TB board. |

## Reading guide

- **Objectiveness tiers** (full ratings in [metrics.md](metrics.md)): *Tier 1, decide with these* — RiemannBench, CritPt v2 hard, HLE-Diamond, FrontierPhysics, non-hallucination, sourced accuracy. *Tier 2, objective but indirect* — GDP.pdf, TB-Science, TB 4.1, MLCR-AA. *Tier 3, caution* — MKA, MMMU-Pro, AA Intelligence Index, Design Arena.
- **RQI** = 0.30 RiemannBench + 0.25 CritPt v2 hard + 0.10 FrontierPhysics + 0.15 HLE-Diamond + 0.10 non-hallucination + 0.10 sourced accuracy. Verified-answer research benchmarks carry 65 %; the philosophy proxy carries 20 %.
- **Vendor cards vs independent runs:** Google's Helium card overstates HLE (69.6 → AA 64.7) and TB-Science (69.2 → 59.0). The AA number is used; card values are kept in the CSV.
- **Harness sensitivity:** Grok 4.7 scores 38.8 % on the official Terminal-Bench board (agent "Grok Build") but 24.2 % in AA's harness. Both are real; the agent scaffold matters.
- **Effort is not free quality:** physics is flat across effort (Helium 63.5 High ≈ 63.0 xhigh; Carbon Medium = High = 69.0); breadth and tool tasks gain +7–9 from xhigh; long documents often get *worse*; Grok's physics *drops* with more effort.

## Sources

- Artificial Analysis via OpenRouter model pages `#benchmarks` and `#pricing`: [Helium](https://openrouter.ai/google/gemini-helium#benchmarks) · [Hydrogen](https://openrouter.ai/google/gemini-4-hydrogen#pricing) · [Neon](https://openrouter.ai/google/gemini-4-neon#benchmarks) · [Carbon](https://openrouter.ai/google/gemini-4-carbon#benchmarks) · [Argon](https://openrouter.ai/google/gemini-4-argon#benchmarks) · [GLM 5.4](https://openrouter.ai/z-ai/glm-5.4#benchmarks) · [Grok 4.7](https://openrouter.ai/x-ai/grok-4.7#benchmarks) — fetched 2026-12-19.
- [Surge AI RiemannBench](https://surgehq.ai/benchmarks/riemann-bench) via benchlm.ai / llm-stats.com (headline composite; effort configurations from the embedded leaderboard data).
- [Official Terminal-Bench leaderboard](https://www.terminal-bench.ai/) — 330 trials per entry; per-trial tokens, run cost, agent and effort per row.
- Antigravity plan documentation (model availability per tier); z.ai pricing for GLM list prices.

## Regenerate

```bash
python3 scripts/build_table.py          # prints both markdown tables
python3 scripts/build_table.py --csv    # writes data/model_comparison.csv
```

The curated values live at the top of `scripts/build_table.py`; the raw provenance is in `data/sources/`. Re-fetch the sources (see [methodology.md §6](methodology.md)) before any purchase decision.
