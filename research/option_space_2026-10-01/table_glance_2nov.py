"""Display statistics that put the comparison on the table itself (2 Nov 2026; registered in PREREGISTRATION.md, item G1, before this was run).

Prof. Kong could not read Panel B of Table 5.4 or the split of Table 5.8 (1 Nov #494, #718, #938): Panel B showed platform counts and a ratio but not the
two typical moves the ratio compares. Nothing here is a new test. It computes, from committed tables only:
  1. Panel B of Table 5.4: group medians for each median-comparison row, and an equal-tailed two-sided exact permutation p-value (twice the smaller tail share of the difference in group
     medians over every assignment of the group label; amended on 2 Nov, see PREREGISTRATION.md). The one-sided values are recomputed as a check and
     must reproduce the published ones.
  2. Table 5.1: TakeRate = 1/(1 + EcoRatio) for each row and the total.
  3. Table 5.2: a TakeRate row built like the EcoRatio row (pooled winsorizing at the 5th and 95th percentiles, which reproduces the published EcoRatio row).
  4. Table 5.5: the mean of EcoRatio for foreign platforms (as in Table 5.2).  Table 5.6: the mean of each dependent variable in the 22-row sample.
  5. Table 5.8: CountLead = SellerCountGrowth less SalesPerBusinessGrowth, in percentage points.
Run from this folder: python3 table_glance_2nov.py -> tables/table_glance_2nov.json"""
import itertools, json, os
import numpy as np, pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = "tables/"
out = {}

# ---------------------------------------------------------------- 1. Panel B
F = pd.read_csv(T + "h1_extended_firms_simple.csv")            # 32 platforms: median |simple yearly change in the take rate|
RP = pd.read_csv(T + "regression_panel.csv").drop_duplicates("key").set_index("key")
F["type"] = F.firm.map(RP.type)
assert F.type.notna().all() and len(F) == 32 and (F.group == "Indonesia").sum() == 5

def perm(vals, k, chunk=200000):
    """difference in medians (group of k minus the rest) over every assignment of the group label; returns an array and C(n,k)"""
    n = len(vals); out_stat = []
    combos = itertools.combinations(range(n), k)
    while True:
        block = list(itertools.islice(combos, chunk))
        if not block: break
        c = np.array(block, dtype=np.int16); mask = np.zeros((len(c), n), dtype=bool); mask[np.arange(len(c))[:, None], c] = True
        V = np.broadcast_to(vals, mask.shape)
        a = np.sort(np.where(mask, V, np.inf), axis=1)[:, :k]; b = np.sort(np.where(~mask, V, np.inf), axis=1)[:, :n - k]
        out_stat.append(np.median(a, axis=1) - np.median(b, axis=1))
    return np.concatenate(out_stat)

def compare(a, b, label):
    vals = np.concatenate([a, b]); k = len(a); obs = np.median(a) - np.median(b)
    stat = perm(vals, k)
    p1 = float((stat >= obs - 1e-12).mean()); p_low = float((stat <= obs + 1e-12).mean()); p2_abs = float((np.abs(stat) >= abs(obs) - 1e-12).mean())
    p2 = min(1.0, 2 * min(p1, p_low))     # 2 Nov amendment to G1: equal-tailed two-sided p; the |difference| version (p2_abs) is degenerate here and equals the one-sided p
    return {"label": label, "p_two_sided_abs_difference": p2_abs, "n_idn": int(k), "n_foreign": int(len(b)), "median_idn": float(np.median(a)), "median_foreign": float(np.median(b)),
            "ratio": float(np.median(a) / np.median(b)), "p_one_sided": p1, "p_two_sided": p2, "splits": int(len(stat))}

idn = F[F.group == "Indonesia"]; frn = F[F.group != "Indonesia"]
rows = []
rows.append(compare(idn.median_abs.values, frn.median_abs.values, "Main test"))
rows.append(compare(idn.median_abs.values, F[F.group == "Foreign (proposal 8)"].median_abs.values, "Against the 8 foreign platforms chosen first"))
sea = F[F.firm == "Sea / Shopee"]
rows.append(compare(np.concatenate([idn.median_abs.values, sea.median_abs.values]), frn[frn.firm != "Sea / Shopee"].median_abs.values, "Sea counted as regional"))
# the two type subsets are platform-level medians of the 31 platforms with pairs and size and age data (as in h1_controls_h2_province.py, A4; Ozon has no pair)
L0 = pd.read_csv(T + "regression_panel.csv"); d3 = L0.dropna(subset=["g_R", "g_V"]).copy(); d3["move"] = np.abs((1 + d3.g_R) / (1 + d3.g_V) - 1)
P31 = d3.groupby("key").agg(move=("move", "median"), idn=("indonesia_region", "first"), ln_assets=("ln_assets_usd", "median"), age=("ln1_years_listed", "median"), type=("type", "first")).dropna()
assert len(P31) == 31
for lab, sel in (("Marketplaces only", P31.type == "marketplace"), ("All platforms except on-demand", P31.type != "on-demand")):
    S_ = P31[sel]; r = compare(S_[S_.idn == 1].move.values, S_[S_.idn == 0].move.values, lab)
    tg = json.load(open(T + "h1_controls_results.json"))["A4_like_with_like"]["marketplaces_only" if lab.startswith("Market") else "all_except_on_demand"]
    assert r["n_foreign"] == tg["foreign"] and abs(r["median_foreign"] - tg["median_foreign"]) < 1e-9 and abs(r["ratio"] - tg["ratio"]) < 1e-9, lab
    rows.append(r)
published = {"Main test": (0.003, 0.009), "Against the 8 foreign platforms chosen first": (0.023, 0.035), "Sea counted as regional": (None, None),
             "Marketplaces only": (0.029, 0.098), "All platforms except on-demand": (0.008, 0.035)}
for r in rows:   # the one-sided exact permutation p must reproduce the published column
    pub = published[r["label"]][1]
    if pub is not None: assert abs(r["p_one_sided"] - pub) < 0.0025, (r["label"], r["p_one_sided"], pub)
C = json.load(open(T + "h1_controls_results.json"))["A3_move_size_with_controls"]["rows"]
reg = [{"label": l, "n_idn": 5, "n_foreign": 26, "ratio": r["ratio"], "p_two_sided": r["p_permutation"]} for l, r in zip(
    ("Regression, no controls", "Regression, with lnYearsListed and lnAssets", "Regression, and platform type"), C)]
out["panelB"] = {"rows": rows, "regression_rows": reg}

# ---------------------------------------------------------------- 2. Table 5.1 TakeRate
t51 = {"Tokopedia": 39.296, "Shopee, Indonesia": 9.000, "Grab, Indonesia": 7.895, "Total": 12.671}
out["table51_takerate"] = {k: 1 / (1 + v) for k, v in t51.items()}

# ---------------------------------------------------------------- 3. Table 5.2 TakeRate row (pooled winsorizing, as the EcoRatio row)
L = pd.read_csv(T + "regression_panel.csv")
lo, hi = L.ecosystem_ratio.quantile([.05, .95]); L["E_w"] = L.ecosystem_ratio.clip(lo, hi); L["TakeRate"] = 1 / (1 + L.E_w)
chk = L[L.indonesia_region == 1].E_w; assert abs(chk.mean() - 25.079) < 5e-4 and abs(L[L.indonesia_region == 0].E_w.mean() - 8.838) < 5e-4   # reproduces the published EcoRatio row
out["table52_takerate"] = {g: {"N": int(len(d)), "Mean": float(d.TakeRate.mean()), "P50": float(d.TakeRate.median()), "SD": float(d.TakeRate.std())}
                           for g, d in (("idn", L[L.indonesia_region == 1]), ("foreign", L[L.indonesia_region == 0]))}
out["table55_foreign_mean_ecoratio"] = float(L[L.indonesia_region == 0].E_w.mean())
# Table 5.5, foreign mean of the dependent variable in each column's own sample (columns 1 and 4: 202 rows; the others add the home-market variables: 178 rows)
for c in ("lnWedge",): pass
T_ = ["ln1_years_listed", "ln_assets_usd"]; Tp = [c for c in L.columns if False]
for t in ("on-demand", "travel", "freelance", "resale"): L["type_" + t.replace("-", "_")] = (L.type == t).astype(int)
base = ["indonesia_region", "ln1_years_listed", "ln_assets_usd", "type_on_demand", "type_travel", "type_freelance", "type_resale"]
mac = ["gdp_growth", "inflation", "household_growth", "policy_rate"]
m55 = {}
for col, (dep, extra) in {"1": ("ln_wedge_usd", []), "2": ("ln_wedge_usd", mac), "3": ("ln_wedge_usd", mac), "4": ("E_w", []), "5": ("E_w", mac), "6": ("E_w", mac)}.items():
    d = L.dropna(subset=[dep] + base + extra); n_expected = 202 if not extra else 178
    assert len(d) == n_expected, (col, len(d))
    m55[col] = {"n": int(len(d)), "foreign_mean": float(d[d.indonesia_region == 0][dep].mean()), "foreign_n": int((d.indonesia_region == 0).sum())}
out["table55_foreign_means_by_column"] = m55

# ---------------------------------------------------------------- 4. Table 5.6 means of the dependent variables (22-row main sample)
S = pd.read_csv(T + "src/kong_table4_verified_29oct.csv"); S = S[S.Main22 == 1]; assert len(S) == 22
out["table56_means"] = {"lnWedge": float(S.lnWedge.mean()), "EcoRatio": float(S.EcoRatio.mean()), "TakeRate": float(S.TakeRate.mean()), "n": int(len(S))}

# ---------------------------------------------------------------- 5. Table 5.8 CountLead
t58 = {"2022 to 2023": (27.400, 10.358), "2023 to 2024, first count for 2023": (15.307, 1.540), "2023 to 2024, other count for 2023": (11.842, 4.686),
       "Panel B, no seller stopped": (17.200, (14.168, 14.913)), "Panel B, sellers stopped at 5 percent a year": (12.111, (16.327, 17.495))}
cl = {}
for k, (cnt, spb) in t58.items():
    cl[k] = [cnt - spb[0], cnt - spb[1]] if isinstance(spb, tuple) else [cnt - spb]
out["table58_countlead"] = cl

json.dump(out, open(T + "table_glance_2nov.json", "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
