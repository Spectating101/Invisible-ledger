"""Take-rate moves without Ozon: Table 5.5 and Table C1 from 4 Dec 2026 (K12 in PREREGISTRATION.md, registered before running).

EXPLORATORY. Ozon's one move uses 2021 and 2022, and 2021 fails the own-goods rule, so the international group has 25 platforms.
Reads only stored platform moves; same permutation routine as moves() in round7_tables.py; own seeded generator, so no other stored
number changes. Output: tables/r7_moves_25.json. Run from research/option_space_2026-10-01.
"""
import json
import numpy as np, pandas as pd
from scipy import stats

RNG = np.random.default_rng(20261204)
R = json.load(open("tables/round7_results.json"))["S22"]["moves"]
idn = R["indonesian_platforms"]; im = R["check_platform_means_indonesian"]["platform_means"]
FM = pd.read_csv("tables/h1_extended_firms_simple.csv")
fm = FM[FM.group != "Indonesia"].set_index("firm").median_abs.drop(["Sea / Shopee", "Ozon"])
xm = json.load(open("tables/r7_platform_mean_moves_intl.json")); xm.pop("Sea / Shopee", None); xm.pop("Ozon")
assert len(idn) == 6 and len(fm) == 25 and len(xm) == 25, (len(idn), len(fm), len(xm))

def cmp(a, b, B=200000):
    a, b = np.asarray(a, float), np.asarray(b, float); pool = np.concatenate([a, b]); n = len(a)
    dm, dmed = a.mean() - b.mean(), np.median(a) - np.median(b); two_m = one_md = 0
    for _ in range(B):
        RNG.shuffle(pool); x, y = pool[:n], pool[n:]
        two_m += abs(x.mean() - y.mean()) >= abs(dm) - 1e-12; one_md += np.median(x) - np.median(y) >= dmed - 1e-12
    return {"n_idn": int(n), "n_intl": int(len(b)), "mean_idn": float(a.mean()), "mean_intl": float(b.mean()), "diff_means": float(dm),
            "perm_p_two_sided_mean": (int(two_m) + 1) / (B + 1), "welch_p_two_sided": float(stats.ttest_ind(a, b, equal_var=False).pvalue),
            "median_idn": float(np.median(a)), "median_intl": float(np.median(b)), "ratio_medians": float(np.median(a) / np.median(b)),
            "perm_p_one_sided_median": (int(one_md) + 1) / (B + 1), "mannwhitney_p_one_sided": float(stats.mannwhitneyu(a, b, alternative="greater").pvalue)}

MKT_INTL = ["Etsy", "Jumia", "Mercado Libre", "Rakuten", "Shopify", "Zalando", "eBay", "BABA", "HEPS", "KSPI", "MOGU", "PDD"]   # r7_checks.py list without Ozon
EXPENSES = ["eBay", "DIBS", "PDD", "MOGU", "BABA", "Rakuten", "Shopify", "Etsy"]
assert all(m in fm.index for m in MKT_INTL + EXPENSES)
out = {"international_platforms": {k: float(v) for k, v in fm.items()}, "all six": cmp(list(idn.values()), fm.values)}
for p in ("Shopee", "Blibli", "Bukalapak", "GoPay", "GoTo (on-demand)", "Tokopedia"):
    assert p in idn, (p, list(idn)); out[f"without {p}"] = cmp([v for k, v in idn.items() if k != p], fm.values)
out["marketplaces only"] = cmp([idn[k] for k in ("Tokopedia", "Blibli", "Bukalapak", "Shopee")], fm[MKT_INTL].values)
out["marketplaces only, without Shopee"] = cmp([idn[k] for k in ("Tokopedia", "Blibli", "Bukalapak")], fm[MKT_INTL].values)
out["without the 8 that expense discounts"] = cmp(list(idn.values()), fm[[i for i in fm.index if i not in EXPENSES]].values)
out["platform means"] = cmp(list(im.values()), list(xm.values()))
json.dump(out, open("tables/r7_moves_25.json", "w"), indent=1)
for k, v in out.items():
    if "n_idn" in v: print(f"{k:40s} n {v['n_idn']} v {v['n_intl']} | means {v['mean_idn']:.3f} {v['mean_intl']:.3f} p {v['perm_p_two_sided_mean']:.4f} welch {v['welch_p_two_sided']:.3f} | medians {v['median_idn']:.3f} {v['median_intl']:.3f} ratio {v['ratio_medians']:.3f} p {v['perm_p_one_sided_median']:.4f}")
