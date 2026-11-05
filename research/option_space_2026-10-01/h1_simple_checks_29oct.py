"""EXPLORATORY (29 Oct 2026): the checks of Table C1 on the size of take-rate moves, rerun with the simple percentage change.

Prof. Kong asked that changes be measured as simple percentage changes throughout (28 Oct). Section 5.2 reports the main test that way
(h1_simple_change.py), but the checks in Table C1 still used the absolute change in the log take rate. This runner reruns the same scripts with
H1_MEASURE=simple, which changes only the measure of the yearly change, (m_t - m_t-1) / m_t-1 = exp(dln m) - 1, and writes *_simple outputs; the
log outputs that the claims ledgers check are untouched. It also computes one row that no script produced before: Tokopedia and GoTo on-demand
treated as one company (their yearly pairs pooled into one median), 4 against 27.
Rows measured in points of growth divergence (the registered narrower test) are unchanged and are not rerun here.
Run from this folder: python3 h1_simple_checks_29oct.py -> tables/h1_simple_checks_29oct.json, tables/kong_table_c1_simple.md"""
import json, os, subprocess, sys
import numpy as np, pandas as pd
from scipy import stats

env = dict(os.environ, H1_MEASURE="simple")
for script, cwd in (("h1_extended.py", "."), ("h1_thesis_drops.py", "."), ("h1_exact_inference.py", "."), ("h1_quarterly.py", ".")):
    subprocess.run([sys.executable, script], cwd=cwd, env=env, check=True, stdout=subprocess.DEVNULL)
ia = json.loads(subprocess.run([sys.executable, "incentive_accounting_check.py"], cwd="materials_2026-10-15", env=env, check=True,
                               capture_output=True, text=True).stdout)
ext = json.load(open("tables/h1_extended_results_simple.json")); drops = json.load(open("tables/h1_thesis_drops_simple.json"))
ex = json.load(open("tables/h1_exact_inference_simple.json")); q = json.load(open("tables/h1_quarterly_results_simple.json"))

# Tokopedia and GoTo on-demand as one company: the yearly pairs of h1_extended.py (simple measure), pooled
os.environ["H1_MEASURE"] = "simple"
src = open("h1_extended.py").read(); cut = src.index("\n", src.index('allt["stage"]')); ns = {}
exec(compile(src[:cut], "h1_extended_head", "exec"), ns)
allt = ns["allt"].copy()
allt.loc[allt.firm.isin(["Tokopedia e-commerce segment", "GoTo on-demand"]), "firm"] = "GoTo group"
f = allt.groupby(["firm", "group"])["abs"].median().reset_index()
a, b = f[f.group == "Indonesia"]["abs"].values, f[f.group != "Indonesia"]["abs"].values
rng = np.random.default_rng(20261029); pool = np.concatenate([a, b]); obs = np.median(a) - np.median(b); hits = 0
for _ in range(9999):
    rng.shuffle(pool); hits += (np.median(pool[:len(a)]) - np.median(pool[len(a):])) >= obs
one = {"firms_idn": int(len(a)), "firms_foreign": int(len(b)), "median_idn": float(np.median(a)), "median_foreign": float(np.median(b)),
       "mannwhitney_p": float(stats.mannwhitneyu(a, b, alternative="greater").pvalue), "shuffle_p": (hits + 1) / 10000}

t = {x["label"]: x for x in ia["tests"]}
# medians from the unrounded per-platform file, so each table value is rounded once (the drops and incentive scripts round to 4 decimals)
F = pd.read_csv("tables/h1_extended_firms_simple.csv"); FI = F[F.group == "Indonesia"].median_abs; FF = F[F.group != "Indonesia"].set_index("firm").median_abs
EXPENSES = ["eBay", "DIBS", "PDD", "MOGU", "BABA", "Rakuten", "Shopify", "Etsy"]
DEDUCTS = ["ACVA", "ASAPQ", "DESP", "EXPE", "GrubHub", "HEPS", "Jumia", "KSPI", "REAL", "SEAT", "Zalando"]
def fix(x, keep):
    m_i, m_f = float(FI.median()), float(FF[keep].median())
    assert abs(m_i - x["median_indonesia"]) < 6e-5 and abs(m_f - x["median_foreign"]) < 6e-5, (x, m_i, m_f)
    return dict(x, median_indonesia=m_i, median_foreign=m_f)
for k, drop in (("without Ozon", ["Ozon"]), ("without Zalando", ["Zalando"]), ("without Ozon and Zalando", ["Ozon", "Zalando"])):
    drops[k] = fix(drops[k], [i for i in FF.index if i not in drop])
t["drop all 8 EXPENSES (explicit and weaker)"] = fix(t["drop all 8 EXPENSES (explicit and weaker)"], [i for i in FF.index if i not in EXPENSES])
t["keep only DEDUCTS"] = fix(t["keep only DEDUCTS"], DEDUCTS)
loo = ext["robust_leave_one_out"]; A = ex["A_exact"]; C = ex["C_sea_regional"] if "C_sea_regional" in ex else ex[[k for k in ex if k.startswith("C")][0]]
D = ex["D_drop_two"]; E = ex["E_young_only"]
f3 = lambda v: f"{v:.3f}"; f4 = lambda v: "<0.0001" if v < 0.0001 else f"{v:.4f}"
rows = [("Main test, 5 against 27", ext["A_vs_all_foreign"]["median_a"], ext["A_vs_all_foreign"]["median_b"], ext["A_vs_all_foreign"]["mannwhitney_p"], ext["A_vs_all_foreign"]["permutation_p"]),
        ("5 against the 8 chosen first", ext["A_vs_proposal8"]["median_a"], ext["A_vs_proposal8"]["median_b"], ext["A_vs_proposal8"]["mannwhitney_p"], ext["A_vs_proposal8"]["permutation_p"]),
        ("5 against the 19 added", ext["A_vs_new"]["median_a"], ext["A_vs_new"]["median_b"], ext["A_vs_new"]["mannwhitney_p"], ext["A_vs_new"]["permutation_p"])]
x = t["drop all 8 EXPENSES (explicit and weaker)"]; rows.append(("Without the 8 foreign platforms that book shopper discounts as marketing costs (exploratory)", x["median_indonesia"], x["median_foreign"], x["mannwhitney_p"], x["shuffle_p"]))
x = t["keep only DEDUCTS"]; rows.append(("Only the 11 foreign platforms that deduct shopper discounts from revenue (exploratory)", x["median_indonesia"], x["median_foreign"], x["mannwhitney_p"], x["shuffle_p"]))
for lab, k in (("Without Ozon, 26 foreign platforms", "without Ozon"), ("Without Zalando, 26 foreign platforms", "without Zalando"), ("Without Ozon and Zalando, 25 foreign platforms", "without Ozon and Zalando")):
    x = drops[k]; rows.append((lab, x["median_indonesia"], x["median_foreign"], x["mannwhitney_p"], x["shuffle_p"]))
for lab, k in (("Without Blibli third-party retail", "Blibli 3P Retail"), ("Without Bukalapak Group", "Bukalapak Group"), ("Without GoTo on-demand", "GoTo on-demand"),
               ("Without Grab on-demand", "Grab on-demand"), ("Without Tokopedia", "Tokopedia e-commerce segment")):
    x = loo[k]; rows.append((lab, x["median_indonesia"], None, x["mannwhitney_p"], x["permutation_p"]))
rows.append(("Tokopedia and GoTo on-demand as one company, 4 against 27", one["median_idn"], one["median_foreign"], one["mannwhitney_p"], one["shuffle_p"]))
rows.append(("Exact tests over all 201,376 ways to pick the five platforms, main test (exploratory)", A["median_idn"], A["median_foreign"], A["exact_mannwhitney_p"], A["exact_permutation_p"]))
rows.append(("Sea moved to the regional group, 6 against 26 (exploratory; exact tests)", C["median_idn"], C["median_foreign"], C["exact_mannwhitney_p"], C["exact_permutation_p"]))
md = ["| Check | Indonesian and regional (median) | Foreign (median) | Mann–Whitney p | Shuffle p |", "|---|---:|---:|---:|---:|"]
md += [f"| {l} | {f3(m1)} | {'' if m2 is None else f3(m2)} | {f4(p1)} | {f4(p2)} |" for l, m1, m2, p1, p2 in rows]
mi = [c["median_idn"] for c in D["cases"]]
md.append(f"| Dropping any two of the five platforms, 10 cases (exploratory; exact test) | {f3(min(mi))} to {f3(max(mi))} | {f3(A['median_foreign'])} | {f4(D['best_p'])} to {f4(D['worst_p'])} | |")
md.append(f"| Only years up to 5 after listing, {E['firms_idn']} against {E['firms_foreign']} platforms (exploratory; exact test) | {f3(E['median_idn'])} | {f3(E['median_foreign'])} | {f4(E['exact_mannwhitney_p'])} | |")
md.append(f"| Quarterly pairs, 3 against 8 (same quarter a year earlier) | {f3(q['median_indonesia_region'])} | {f3(q['median_benchmark'])} | {f4(q['mannwhitney_p'])} | {f4(q['permutation_p'])} |")
worst = max(D["cases"], key=lambda c: c["exact_mannwhitney_p"])
res = {"one_company": one, "rows": [dict(zip(("check", "median_idn", "median_foreign", "mw_p", "shuffle_p"), r)) for r in rows],
       "drop_two_worst": worst, "young_only": E, "quarterly": {k: v for k, v in q.items() if k != "pairs_by_firm"}, "size": ex["B_size"],
       "share_within_010": ext["share_within_010"], "growth_divergence_points": ext["robust_D_measure"]}
json.dump(res, open("tables/h1_simple_checks_29oct.json", "w"), indent=1)
open("tables/kong_table_c1_simple.md", "w").write("\n".join(md) + "\n")
print("\n".join(md)); print(json.dumps({"one_company": one, "drop_two_worst": worst, "size": ex["B_size"], "share_within_010": ext["share_within_010"]}, indent=1))
