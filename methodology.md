# Methodology

Snapshot **2026-12-19**. All numbers were verified live against their sources on that date; nothing is taken from memory (the assistant's training cutoff predates every model in the table).

## 1. Scope and constraints

- **Models:** Google Gemini 4 family (Neon, Carbon, Hydrogen, Argon) + Gemini Helium; Z.AI GLM 5.4 and GLM-5.3-Flash; xAI Grok 4.7. **OpenAI and Anthropic models are deliberately excluded** (user preference) — they are filtered out of the raw CSVs too.
- **Model + effort tier = one entry.** Scores differ enough across effort that "Gemini Helium" is not one model: `Helium (high)` and `Helium (xhigh)` are separate rows everywhere.
- **Use-case:** writing and checking scientific papers in maths, physics and philosophy, under a Google AI Pro subscription (models reached through the Antigravity CLI `agy`) plus a GLM subscription.

## 2. Single-source principle

Every quality metric in the matrix comes from **one pipeline: Artificial Analysis runs, as republished on each model's OpenRouter page** (`openrouter.ai/<slug>#benchmarks`). Verified: OpenRouter's table matches AA's own site digit-for-digit (spot checks: Neon xhigh HLE 71.3 / CritPt 60.5 / MLCR 31.7; Helium xhigh CritPt 63.0 / TB-Science 59.0). Where OpenRouter's summary omits a metric that AA has (FrontierPhysics for Helium, MKA), the value was taken from the same AA dataset and is flagged in `data_flags`.

Two metrics come from elsewhere because AA does not provide them:

- **RiemannBench** — Surge AI's benchmark; headline composite as aggregated by benchlm.ai (sourcing surgehq.ai), cross-checked with llm-stats.com. Vendor-card "with tools" variants are recorded in `vendor_card_variants`.
- **Token counts per hard task** — only the **official Terminal-Bench board** publishes per-trial tokens (330 trials per entry). The board's `accuracy` is reported separately as "TB resolution (official board)" and never mixed with AA's Terminal-Bench 4.1.

Raw provenance: `data/sources/aa_benchmarks_openrouter.csv` (688 rows, all sources on the pages: AA, Vals AI, Design Arena) and `data/sources/terminal_bench_board.csv` (57 non-OpenAI/Anthropic board entries with per-trial tokens).

## 3. Cost model — "$ per hard task" and "tasks per 100 Hydrogen-high units"

**Definition.** For each model on the official Terminal-Bench board:

```
tokens_in_per_trial  = (total_tokens − output_tokens) / 330
tokens_out_per_trial = output_tokens / 330
$/task = tokens_in × list_price_in + tokens_out × list_price_out      # per 1M tokens
tasks per 100 H = 100 × $/task(Hydrogen high) / $/task(model)          # Hydrogen high = $17.02 → 100
```

**Why list price, not the board's run cost.** The board's own `total_cost_usd` is 3–12× lower per trial because the agent harness hits prompt caches (Gemini cached input = 5 % of list). Google's AI Pro pool, however, is metered at **API list price** since the May 2026 plan change, so list price is the right meter for "how much quota does one hard task burn". Board run cost would under-state Carbon vs Hydrogen by the cache ratio and hide the 2.7× family price gap (Hydrogen/Helium $1.50/$7.50 · Neon $3/$15 · Carbon/Argon $4/$20 per 1M in/out).

**Consequences.**
- ~90–95 % of a hard task's cost is *input* tokens, so effort tier barely moves quota: it mostly changes output tokens. The quota index is therefore robust to effort; the quality metrics are not.
- With Antigravity's prompt caching the absolute draw can be several-fold lower than the list-price number; the **ratios between models** are what the index is for.
- GLM and Grok are API-only (not on the AI Pro pool); their index values are cost-comparisons against the same $17.02 baseline and are marked "API" in the notes.

**List prices used** (USD per 1M in / out, from `openrouter.ai/<slug>#pricing` and z.ai): Hydrogen and Helium 1.50 / 7.50 (cache 0.075) · Neon 3.00 / 15.00 · Carbon and Argon 4.00 / 20.00 · Grok 4.7 2.00 / 6.00 · GLM 5.4 1.40 / 4.40 (OpenRouter shows 1.20 / 4.00; cached 0.26) · GLM-5.3-Flash 0.15 / 0.50 (OpenRouter 0.0356 / 0.0815).

**Interpolation for models absent from the official board** (Neon high, Helium high/xhigh, Hydrogen xhigh, Grok high has none): per-trial input ≈ sibling tier's input −4 %, output ≈ −23 % (shape taken from published effort curves of models that are on the board at two tiers, e.g. Fable 5.1 / Opus 5). Marked `~` and `cost_basis = interp`. These four carry roughly ±15 % uncertainty on $/task — immaterial next to the 3× family gaps.

## 4. Research Quality Index (RQI)

One number per model+effort, built only from Tier-1 metrics, weighted by objectiveness × relevance to papers:

```
RQI = 0.30·RiemannBench + 0.25·CritPt v2 hard + 0.10·FrontierPhysics
    + 0.15·HLE-Diamond + 0.10·Non-hallucination + 0.10·Omniscience accuracy
```

- Verified-answer research benchmarks get 65 % (maths + physics), breadth exam 15 %, claim discipline 20 % (the philosophy proxy).
- **Missing data:** if RiemannBench was not run at that effort tier, the sibling tier's score is borrowed (flag `†`, e.g. Neon xhigh ← Neon high). If any other metric is missing entirely, the weights are renormalised over the available ones (flag `*`, "partial"). Partial scores run *high* when the missing metric is a weak one — Argon's 64.8* has no FrontierPhysics (it would score low there); read it as ≤ 60 in practice.
- **Value index** = RQI × tasks-per-100-H ÷ 100: research-quality points delivered per 100 units of Hydrogen-high quota. Only meaningful **above a quality floor of roughly RQI ≥ 55**; below it, throughput buys nothing (GLM-5.3-Flash "wins" at 112.8 and is unusable for papers).
- Reproducible: `python3 scripts/build_table.py` recomputes everything from the curated values.

## 5. Known discrepancies, recorded rather than smoothed over

| Where | Discrepancy | Reading |
|---|---|---|
| Helium HLE-Diamond | Google card 69.6 vs AA 64.7 (xhigh) / 57.1 (high) | card overstated; AA used |
| Helium TB-Science | card 69.2 vs AA 59.0 | card overstated; AA used |
| Helium MKA | card 54.8 vs AA 53.8 | agrees |
| Helium RiemannBench | 78.7 (no tools) vs card 82.3 (tools) | harness difference, not error; in `agy` the tools number applies |
| Neon RiemannBench | 84.0 (no tools) vs 87.2 (tools) | same pattern |
| Grok 4.7 TB 4.1 | 38.8 % official board ("Grok Build" agent) vs 24.2 % AA harness | harness-sensitive model |
| Grok 4.7 physics | High 37.0 > Xhigh 33.5 (CritPt v2 hard) | effort anti-scaling, confirmed on 3 variants |
| Carbon vs Neon physics | Carbon wins CritPt, Neon wins FrontierPhysics | grind vs derive — both real |
| GDP.pdf | 28.x (before Dec 2026) vs 41.x (after) | re-based pipeline, same metric |
| RiemannBench sources | per-phase boards on surgehq.ai (e.g. 33.6) vs headline composite (84.0) | different quantities; composite used |

## 6. Freshness and what to re-check

- AA snapshot 2026-12-19; Helium added to AA at all five effort tiers the day after release (2026-12-18).
- Official Terminal-Bench board entries are dated per row (Carbon 2026-10-28, Neon 2026-11-18, Hydrogen 2026-11-12, Argon 2026-09-30, GLM 5.4 2026-12-02, Grok 4.7 2026-09-21). **Helium is not yet on the board** — its cost row is interpolated; replace when the first run appears.
- Re-verify before any purchase decision: `curl -sL -A "Mozilla/5.0" https://openrouter.ai/<slug>` and `https://www.terminal-bench.ai/`, then rerun the build script.

## 7. Limitations

- Vendor self-reporting affects RiemannBench (labs report their own runs); AA metrics are independent.
- "Resolution" on Terminal-Bench means the task's own checks passed, not that a user would be satisfied.
- No benchmark measures philosophical reasoning; the philosophy ranking is a claim-discipline ranking.
- Benchmarks with public items degrade over time (contamination); CritPt v2 and RiemannBench are the most resistant (unpublished / generated).
- AI Pro weekly caps are unpublished by Google by design; the quota index is relative, not absolute.
