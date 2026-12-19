#!/usr/bin/env python3
"""Build data/model_comparison.csv and print the markdown tables used in README.md.

Inputs are the curated values below (provenance: data/sources/*.csv, see methodology.md).
Outputs: data/model_comparison.csv (models as rows) and two markdown tables on stdout.

Usage:  python3 scripts/build_table.py [--csv]
"""
import csv, os, sys

FE = "2026-12-19"                       # data snapshot date
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# API list price, USD per 1M tokens (input, output). Source: openrouter.ai/<slug>#pricing, z.ai.
PRICE = {"Hydrogen": (1.50, 7.50), "Helium": (1.50, 7.50), "Neon": (3.00, 15.00),
         "Carbon": (4.00, 20.00), "Argon": (4.00, 20.00), "Grok": (2.00, 6.00),
         "GLM": (1.40, 4.40), "Flash": (0.15, 0.50)}

# Research Quality Index weights (rationale in methodology.md). Sum = 1.0.
W = {"rb": .30, "critpt": .25, "fp": .10, "hle": .15, "nh": .10, "omni": .10}

# None = not reported.  Numbers are percent.
# rb_note / card_note record harness or vendor-card variants of the headline number.
ROWS = [
 dict(id="neon-xhigh", model="Gemini 4 Neon", effort="xhigh", fam="Neon", cost="board",
      rb=None, rb_borrow="neon-high", critpt=60.5, critpt_full=77.4, fp=24.6, hle=71.3, mlcr=31.7,
      omni=60.5, nh=85.6, mka=56.0, mmmu=None, gdp=41.0, tbsci=70.0, tb41=65.2,
      ai_pro="Paid tiers (Plus/Pro/Ultra)",
      note="≈ High on math & physics; +2.9 HLE for 1.9x the price. Choose only for breadth exams.",
      flags="RiemannBench borrowed from High tier (xhigh not run)"),
 dict(id="neon-high", model="Gemini 4 Neon", effort="high", fam="Neon", cost="interp",
      rb=84.0, rb_borrow=None, critpt=59.0, critpt_full=76.6, fp=20.8, hle=68.4, mlcr=28.9,
      omni=59.4, nh=86.1, mka=55.0, mmmu=None, gdp=42.0, tbsci=65.7, tb41=63.6,
      ai_pro="Paid tiers (Plus/Pro/Ultra)",
      note="Math king: 84.0 on verified research math. Best long-context reader. Default for derivations.",
      flags="Not on official Terminal-Bench board: tokens, $/task and tasks/100H interpolated"),
 dict(id="carbon-high", model="Gemini 4 Carbon", effort="high", fam="Carbon", cost="board",
      rb=80.0, rb_borrow=None, critpt=69.0, critpt_full=82.3, fp=12.7, hle=69.1, mlcr=19.4,
      omni=58.3, nh=88.6, mka=54.0, mmmu=89.0, gdp=41.2, tbsci=64.8, tb41=66.2,
      ai_pro="Paid tiers (Plus/Pro/Ultra)",
      note="Physics king (CritPt 69.0 hard / 82.3 full) with claim discipline (88.6). 2.9x Hydrogen's price.",
      flags="MMMU-Pro is an AA Medium-effort run"),
 dict(id="helium-xhigh", model="Gemini Helium", effort="xhigh", fam="Helium", cost="interp",
      rb=78.7, rb_borrow=None, rb_note="no-tools; Google card 82.3 with tools",
      critpt=63.0, critpt_full=78.9, fp=20.1, hle=64.7, hle_note="card 69.6", mlcr=None,
      omni=55.9, nh=81.9, mka=53.8, mmmu=None, gdp=37.4, tbsci=59.0, tbsci_note="card 69.2", tb41=61.6,
      ai_pro="All plans incl. Free (Antigravity default for Free/Plus/Pro)",
      note="Value king: Neon-class math at ~$15/task. CritPt flat vs High, so escalate only for HLE/tools.",
      flags="Not on official TB board: tokens/$ interpolated. AA HLE 64.7 < card 69.6; AA TB-Sci 59.0 < card 69.2"),
 dict(id="helium-high", model="Gemini Helium", effort="high", fam="Helium", cost="interp",
      rb=None, rb_borrow="helium-xhigh", critpt=63.5, critpt_full=79.1, fp=11.3, hle=57.1, mlcr=None,
      omni=53.8, nh=84.2, mka=None, mmmu=None, gdp=36.4, tbsci=50.0, tb41=58.1,
      ai_pro="All plans incl. Free (agy default)",
      note="agy default. Cheapest serious physics (63.5). Family-lowest HLE (57.1) - breadth is its weak spot.",
      flags="RiemannBench borrowed from xhigh; not on official TB board: tokens/$ interpolated"),
 dict(id="hydrogen-xhigh", model="Gemini 4 Hydrogen", effort="xhigh", fam="Hydrogen", cost="interp",
      rb=76.0, rb_borrow=None, critpt=66.0, critpt_full=80.6, fp=14.8, hle=58.8, mlcr=21.1,
      omni=50.5, nh=91.5, mka=None, mmmu=None, gdp=38.0, tbsci=49.5, tb41=55.1,
      ai_pro="All plans incl. Free",
      note="Most truthful model measured (91.5 non-hallucination). Solid physics (66.0), weak TB-Science (49.5).",
      flags="Not on official TB board: tokens/$ interpolated"),
 dict(id="hydrogen-high", model="Gemini 4 Hydrogen", effort="high", fam="Hydrogen", cost="board",
      rb=None, rb_borrow="hydrogen-xhigh", critpt=61.5, critpt_full=78.0, fp=11.4, hle=54.9, mlcr=27.2,
      omni=48.2, nh=91.3, mka=None, mmmu=None, gdp=41.8, tbsci=41.4, tb41=56.1,
      ai_pro="All plans incl. Free",
      note="Quota baseline (=100). Better reader than xhigh (MLCR 27.2, GDP.pdf 41.8) - don't over-think documents.",
      flags="RiemannBench borrowed from xhigh"),
 dict(id="argon-high", model="Gemini 4 Argon", effort="high", fam="Argon", cost="board",
      rb=74.4, rb_borrow=None, critpt=52.5, critpt_full=72.9, fp=None, hle=56.7, mlcr=13.9,
      omni=48.3, nh=95.7, mka=51.0, mmmu=None, gdp=None, tbsci=52.9, tb41=58.1,
      ai_pro="Enterprise only",
      note="Enterprise-only. Best non-hallucination measured (95.7) but weak physics (52.5) and long-context (13.9).",
      flags="FrontierPhysics and GDP.pdf not scored: RQI renormalized over available metrics"),
 dict(id="glm54-max", model="GLM 5.4", effort="max", fam="GLM", cost="board",
      rb=21.6, rb_borrow=None, critpt=52.0, critpt_full=70.0, fp=2.2, hle=36.9, mlcr=20.6,
      omni=26.0, nh=88.1, mka=None, mmmu=79.0, gdp=42.8, tbsci=24.8, tb41=46.5,
      ai_pro="Not on AI Pro (API / GLM subscription)",
      note="Collapses on verified math (21.6) and frontier physics (2.2); omni-acc 26.0 = unsourced claims. Needs Max. Drafting/LaTeX/code only.",
      flags="All measured"),
 dict(id="glm53flash-max", model="GLM-5.3-Flash", effort="max", fam="Flash", cost="board",
      rb=None, rb_borrow=None, critpt=24.5, critpt_full=None, fp=1.5, hle=18.2, mlcr=11.7,
      omni=28.2, nh=61.7, mka=36.2, mmmu=None, gdp=30.8, tbsci=4.8, tb41=32.8,
      ai_pro="Not on AI Pro (API / GLM subscription)",
      note="Below research threshold. Bulk formatting / extraction only.",
      flags="RiemannBench and CritPt v2 full not scored: RQI renormalized"),
 dict(id="grok47-xhigh", model="Grok 4.7", effort="xhigh", fam="Grok", cost="board",
      rb=57.6, rb_borrow=None, critpt=33.5, critpt_full=51.4, fp=5.7, hle=23.2, mlcr=20.0,
      omni=42.7, nh=80.0, mka=40.0, mmmu=None, gdp=45.2, tbsci=11.4, tb41=24.2,
      ai_pro="Not on AI Pro (xAI)",
      note="Best PDF reader (45.2). Effort anti-scaling on physics (37.0 high -> 33.5 xhigh). Harness-sensitive TB.",
      flags="Board run used the 'Grok Build' agent: 38.8 official vs 24.2 AA"),
 dict(id="grok47-high", model="Grok 4.7", effort="high", fam="Grok", cost=None,
      rb=None, rb_borrow="grok47-xhigh", critpt=37.0, critpt_full=55.7, fp=6.5, hle=23.6, mlcr=18.9,
      omni=41.8, nh=79.8, mka=None, mmmu=None, gdp=45.2, tbsci=9.5, tb41=24.7,
      ai_pro="Not on AI Pro (xAI)",
      note="Better physics than xhigh (37.0), but unmeasured on the TB board.",
      flags="Not on official TB board (no tokens/cost); RiemannBench borrowed from xhigh"),
]

# Official Terminal-Bench board rows: per-trial tokens (in M, out K). Source: data/sources/terminal_bench_board.csv
TB = {"carbon-high": (64.55, 11.292, 166.1), "neon-xhigh": (61.21, 9.496, 173.6),
      "hydrogen-high": (56.36, 10.751, 119.5), "argon-high": (55.45, 8.261, 163.0),
      "glm54-max": (44.24, 11.744, 237.7), "glm53flash-max": (36.97, 24.330, 459.7),
      "grok47-xhigh": (38.79, 16.554, 69.6)}
# Interpolated per-trial tokens for models absent from the official board (method in methodology.md)
TB_INTERP = {"neon-high": (9.1, 134), "helium-xhigh": (9.5, 95), "helium-high": (9.1, 73),
             "hydrogen-xhigh": (11.2, 155)}


def rqi(r):
    """Weighted composite. Missing RiemannBench -> borrow from sibling tier if flagged;
    any other missing metric -> weights renormalised over available metrics (flagged partial)."""
    vals = {"rb": r["rb"] if r["rb"] is not None else (ROWS_BY_ID[r["rb_borrow"]]["rb"] if r.get("rb_borrow") else None),
            "critpt": r["critpt"], "fp": r["fp"], "hle": r["hle"], "nh": r["nh"], "omni": r["omni"]}
    used = {k: v for k, v in vals.items() if v is not None}
    wsum = sum(W[k] for k in used)
    score = sum(W[k] * used[k] for k in used) / wsum
    partial = len(used) < len(W)
    return round(score, 1), partial, bool(r["rb"] is None and r.get("rb_borrow"))


ROWS_BY_ID = {r["id"]: r for r in ROWS}
BASE = None  # $/task of Hydrogen high, set on first pass

for r in ROWS:
    if r["cost"] == "board":
        acc, tin, tout = TB[r["id"]]
        r["tbres"] = round(acc, 1)
    elif r["cost"] == "interp":
        tin, tout = TB_INTERP[r["id"]]
        r["tbres"] = None
    else:
        tin = tout = None
        r["tbres"] = None
    if tin is not None:
        pin, pout = PRICE[r["fam"]]
        r["tok_in"], r["tok_out"] = tin, tout
        r["usd"] = round(tin * pin + tout / 1000 * pout, 2)
    else:
        r["tok_in"] = r["tok_out"] = r["usd"] = None
    r["rqi"], r["rqi_partial"], r["rqi_borrowed"] = rqi(r)

BASE = ROWS_BY_ID["hydrogen-high"]["usd"]  # 17.02 -> tasks per 100 Hydrogen-high units
for r in ROWS:
    r["tasks"] = round(100 * BASE / r["usd"]) if r["usd"] else None
    r["value"] = round(r["rqi"] * r["tasks"] / 100, 1) if r["tasks"] else None


def cell(v, approx=False, fmt="{:.1f}"):
    if v is None:
        return "n/r"
    s = fmt.format(v) if isinstance(v, float) else str(v)
    return ("~" if approx else "") + s


def write_csv():
    cols = ["id", "model", "effort", "riemann_bench_pct", "critpt_v2_hard_pct", "critpt_v2_full_pct",
            "frontier_physics_pct", "hle_diamond_pct", "mlcr_aa_pct", "omniscience_accuracy_pct",
            "non_hallucination_pct", "mka_climb_pct", "mmmu_pro_pct", "gdp_pdf_pct",
            "terminal_bench_science_pct", "terminal_bench_4_1_aa_pct", "tb_resolution_board_pct",
            "cost_basis", "tb_tokens_in_M", "tb_tokens_out_K", "usd_per_task_list_price",
            "tasks_per_100_hydrogen_high", "rqi", "rqi_partial", "rqi_riemann_borrowed", "rqi_value_index",
            "ai_pro_availability", "notes", "data_flags", "vendor_card_variants", "snapshot"]
    with open(os.path.join(ROOT, "data", "model_comparison.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in ROWS:
            card = "; ".join(x for x in [r.get("rb_note"), r.get("hle_note"), r.get("tbsci_note")] if x)
            w.writerow([r["id"], r["model"], r["effort"], r["rb"], r["critpt"], r["critpt_full"], r["fp"],
                        r["hle"], r["mlcr"], r["omni"], r["nh"], r["mka"], r["mmmu"], r["gdp"], r["tbsci"],
                        r["tb41"], r["tbres"], r["cost"] or "none", r["tok_in"], r["tok_out"], r["usd"],
                        r["tasks"], r["rqi"], r["rqi_partial"], r["rqi_borrowed"], r["value"],
                        r["ai_pro"], r["note"], r["flags"], card, FE])


def matrix_md():
    """Models as columns: the full research-quality matrix plus economics and RQI."""
    sel = ["neon-xhigh", "neon-high", "carbon-high", "helium-xhigh", "helium-high",
           "hydrogen-xhigh", "hydrogen-high", "argon-high", "glm54-max", "grok47-xhigh"]
    rs = [ROWS_BY_ID[i] for i in sel]
    hdr = ["Metric"] + [f"{r['model'].replace('Gemini 4 ', '').replace('Gemini ', '')} {r['effort']}" for r in rs]
    out = ["| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]

    def row(label, key, bold=True, approx_cost=False, none_label="n/r", fmt="{:.1f}"):
        vals = [r[key] for r in rs]
        nums = [v for v in vals if v is not None]
        cells = []
        for r, v in zip(rs, vals):
            if v is None:
                cells.append(none_label)
            else:
                s = fmt.format(v) if isinstance(v, float) else str(v)
                if approx_cost and r["cost"] == "interp":
                    s = "~" + s
                if bold and nums and v == max(nums) and not approx_cost:
                    s = f"**{s}**"
                cells.append(s)
        out.append("| " + label + " | " + " | ".join(cells) + " |")

    row("RiemannBench (verified math)", "rb")
    row("CritPt v2 hard (research physics)", "critpt")
    row("CritPt v2 full", "critpt_full")
    row("FrontierPhysics", "fp")
    row("HLE-Diamond (breadth exam)", "hle")
    row("MLCR-AA (long context)", "mlcr")
    row("Omniscience accuracy (sourced)", "omni")
    row("Non-hallucination rate", "nh")
    row("GDP.pdf (long documents)", "gdp")
    row("Terminal-Bench-Science", "tbsci")
    row("Terminal-Bench 4.1 (AA run)", "tb41")
    row("TB resolution (official board)", "tbres", none_label="not on board")
    out.append("| Tokens in / out per hard task | " + " | ".join(
        f"~{r['tok_in']:.1f}M / ~{r['tok_out']:.0f}k" if r["cost"] == "interp" else
        (f"{r['tok_in']:.2f}M / {r['tok_out']:.0f}k" if r["tok_in"] else "n/o") for r in rs) + " |")
    row("$ per hard task (list price)", "usd", bold=False, approx_cost=True, fmt="{:.2f}")
    row("Tasks per 100 Hydrogen-high units", "tasks", bold=False, approx_cost=True)
    row("**Research Quality Index (RQI)**", "rqi")
    row("RQI x throughput (value per 100 H-units)", "value", bold=False, approx_cost=True)
    out.append("| Notes | " + " | ".join(r["note"] for r in rs) + " |")
    return "\n".join(out)


def econ_md():
    """Models as rows: economics + RQI + flags."""
    out = ["| Model | TB resolution | Tokens in / out | $ / hard task | Tasks per 100 H | RQI | RQI x throughput | AI Pro | Notes |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in ROWS:
        tb = f"{r['tbres']:.1f}%" if r["tbres"] else "not on board"
        if r["tok_in"]:
            tok = (f"~{r['tok_in']:.1f}M / ~{r['tok_out']:.0f}k" if r["cost"] == "interp"
                   else f"{r['tok_in']:.2f}M / {r['tok_out']:.0f}k")
            usd = ("~$" if r["cost"] == "interp" else "$") + f"{r['usd']:.2f}"
            tasks = ("~" if r["cost"] == "interp" else "") + str(r["tasks"])
            val = ("~" if r["cost"] == "interp" else "") + f"{r['value']:.1f}"
        else:
            tok = usd = tasks = val = "n/o"
        rq = f"{r['rqi']:.1f}" + ("*" if r["rqi_partial"] else "") + ("†" if r["rqi_borrowed"] else "")
        out.append(f"| {r['model']} ({r['effort']}) | {tb} | {tok} | {usd} | {tasks} | {rq} | {val} | {r['ai_pro']} | {r['note']} |")
    return "\n".join(out)


if __name__ == "__main__":
    write_csv()
    if "--csv" in sys.argv:
        print("wrote data/model_comparison.csv")
    else:
        print(matrix_md()); print(); print(econ_md())
