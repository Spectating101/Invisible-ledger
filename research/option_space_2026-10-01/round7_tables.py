"""EXPLORATORY (28 Nov 2026), declared before it was run in PREREGISTRATION.md, item R7 (S, C, T4, T5).

Prof. Kong's 21 Nov round on the 18 Nov file: one sample everywhere (K270), one maturity control, Age (K263, K272), Indonesian sample first, then
international, then pooled, with country fixed effects (K265), the Table 5 analysis repeated for the international and pooled samples with more firm
controls and platform fixed effects (K268, K271, K273), group means of take-rate moves in a separate table (K266, K280).
Two sample versions, both built in full (the researcher picks the main one):
  S20  Indonesian = the 20 platform-years of Table 2 (Tokopedia, Bukalapak, Blibli, GoTo on-demand 2022-2025, Grab on-demand); international = 27.
  S22  Indonesian = the 22 platform-years of Table 5 (Main22 of kong_table4_verified_29oct.csv); international = 26 (Sea out: its series holds Shopee
       Indonesia, which is in the Indonesian sample).
Inputs (no network): tables/regression_panel.csv, tables/baseline_coverage.csv (ROA, DebtRatio), tables/r7_controls.csv (build_r7_controls.py),
tables/src/founding_years_r7.csv, tables/src/kong_table4_verified_29oct.csv, tables/h1_extended_firms_simple.csv (international take-rate moves).
Winsorizing (amended 29 Nov, PREREGISTRATION.md): growth rates, ROA, DebtRatio and TobinQ at the 5th and 95th percentiles of the pooled platform-years
of each version; EcoRatio and TakeRate clipped for EVERY row at the pooled percentiles in the international and pooled regressions, and unclipped in the
Indonesian-only regressions (as the 18 Nov pooled table and the 18 Nov Table 5). 29 Nov checks: without Shopee (T4 and take-rate moves), two-sided
permutation p for the difference in means, platform-mean moves.
Errors HC1; wild cluster bootstrap by platform (Rademacher, null imposed; every sign vector when there are 12 platforms or fewer, else 9,999 draws).
Run from this folder: python3 round7_tables.py -> tables/round7_results.json, tables/round7_preview.md"""
import itertools, json
import numpy as np, pandas as pd
from scipy import stats

RNG = np.random.default_rng(20261128)
P = pd.read_csv("tables/regression_panel.csv")
BC = pd.read_csv("tables/baseline_coverage.csv")[["key", "year", "roa", "debt_ratio"]]
RC = pd.read_csv("tables/r7_controls.csv")[["key", "year", "TobinQ", "CashRatio", "Tangibility"]]
FY = pd.read_csv("tables/src/founding_years_r7.csv").set_index("key").founded
K = pd.read_csv("tables/src/kong_table4_verified_29oct.csv")
FM = pd.read_csv("tables/h1_extended_firms_simple.csv")
TYPES = ["OnDemand", "Travel", "Freelance", "Resale", "Payments"]

# ------------------------------------------------------------------ platform-year frames
def panel_rows(df):
    d = df.merge(BC, on=["key", "year"], how="left").merge(RC, on=["key", "year"], how="left")
    o = pd.DataFrame({"platform": d.key, "year": d.year, "idn": d.indonesia_region, "market": d.market, "type": d.type,
                      "V": d.V_usd, "R": d.R_usd, "gV": d.g_V, "gR": d.g_R, "lnAssets": d.ln_assets_usd, "ROA": d.roa, "DebtRatio": d.debt_ratio,
                      "TobinQ": d.TobinQ, "CashRatio": d.CashRatio, "Tangibility": d.Tangibility})
    o["Age"] = o.year - o.platform.map(FY); return o

intl = panel_rows(P[P.indonesia_region == 0])
s20_id = panel_rows(P[P.indonesia_region == 1])
GROUP = {"Tokopedia": "GoTo on-demand", "GoTo (on-demand)": "GoTo on-demand", "GoPay": "GoTo on-demand", "Bukalapak": "Bukalapak Group",
         "Blibli": "Blibli 3P Retail", "Shopee": "Sea / Shopee"}      # whose group statements carry each business's firm controls
k = K[K.Main22 == 1].sort_values(["Platform", "Year"]).copy()
k["ctl_key"] = k.Platform.map(GROUP)
k = k.merge(RC.rename(columns={"key": "ctl_key"}), left_on=["ctl_key", "Year"], right_on=["ctl_key", "year"], how="left")
s22_id = pd.DataFrame({"platform": k.Platform, "year": k.Year, "idn": 1, "market": "ID",
                       "type": k.Platform.map({"GoTo (on-demand)": "on-demand", "GoPay": "payments"}).fillna("marketplace"),
                       "V": k.TV, "R": k.Revenue, "lnAssets": k.lnAssets, "ROA": k.ROA, "DebtRatio": k.DebtRatio, "Age": k.Age,
                       "TobinQ": k.TobinQ, "CashRatio": k.CashRatio, "Tangibility": k.Tangibility}).reset_index(drop=True)
for c in ("gV", "gR"): s22_id[c] = np.nan
for p, g in s22_id.groupby("platform"):
    g = g.sort_values("year"); idx = g.index
    for i in range(1, len(g)):
        if g.year.iloc[i] - g.year.iloc[i - 1] == 1:
            s22_id.loc[idx[i], "gV"] = g.V.iloc[i] / g.V.iloc[i - 1] - 1; s22_id.loc[idx[i], "gR"] = g.R.iloc[i] / g.R.iloc[i - 1] - 1

def build(version):
    ID = s20_id if version == "S20" else s22_id
    IN = intl if version == "S20" else intl[intl.platform != "Sea / Shopee"]
    D = pd.concat([ID, IN], ignore_index=True)
    D["Wedge"] = D.V - D.R; D["lnWedge"] = np.log(D.Wedge); D["TakeRate"] = D.R / D.V; D["EcoRatio"] = D.Wedge / D.R
    for t in TYPES: D[t] = (D.type == t.lower().replace("ondemand", "on-demand")).astype(int)
    for c in ("gV", "gR", "ROA", "DebtRatio", "TobinQ"):
        lo, hi = D[c].quantile([.05, .95]); D[c + "_w"] = D[c].clip(lo, hi)
    for c in ("EcoRatio", "TakeRate"):
        lo, hi = D[c].quantile([.05, .95]); D[c + "_w"] = D[c].clip(lo, hi); D[c + "_raw"] = D[c]
    D["lnWedge_w"] = D.lnWedge
    return D

# ------------------------------------------------------------------ estimators
def design(d, regs, fe=()):
    X = d[regs].astype(float)
    for f in fe: X = pd.concat([X, pd.get_dummies(d[f], prefix=f, drop_first=True).astype(float)], axis=1)
    X = X.loc[:, X.std() > 0] if len(X) > 1 else X
    X.insert(0, "const", 1.0); return X

def hc1(y, X):
    n, kk = X.shape; XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b
    V = n / (n - kk) * XtXi @ ((X * e[:, None]).T @ (X * e[:, None])) @ XtXi; se = np.sqrt(np.diag(V))
    r2 = 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean())); adj = 1 - (1 - r2) * (n - 1) / (n - kk)
    return b, se, 2 * stats.norm.sf(np.abs(b / se)), r2, adj

def crt(y, X, g, j, null=0.0):
    n, kk = X.shape; XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b
    labs, inv = np.unique(g, return_inverse=True); G = len(labs); meat = np.zeros((kk, kk))
    for i in range(G): s = X[inv == i].T @ e[inv == i]; meat += np.outer(s, s)
    V = G / max(G - 1, 1) * (n - 1) / (n - kk) * XtXi @ meat @ XtXi
    return (b[j] - null) / np.sqrt(V[j, j])

def wild_p(y, X, g, j, null=0.0):
    """wild cluster bootstrap-t, Rademacher, null b_j = null imposed."""
    t0 = crt(y, X, g, j, null); Xr = np.delete(X, j, axis=1); yr = y - null * X[:, j]
    br = np.linalg.pinv(Xr.T @ Xr) @ Xr.T @ yr; fr = Xr @ br + null * X[:, j]; er = yr - Xr @ br
    labs, inv = np.unique(g, return_inverse=True); G = len(labs)
    draws = (np.array(list(itertools.product([-1.0, 1.0], repeat=G))) if G <= 12 else RNG.choice([-1.0, 1.0], size=(9999, G)))
    ts = np.array([crt(fr + w[inv] * er, X, g, j, null) for w in draws])
    return float(np.mean(np.abs(ts) >= abs(t0) * (1 - 1e-9))), int(G), len(draws)   # 4 Dec: relative tolerance, so the all-plus vector and its mirror both count

def fit(d, y, regs, fe=(), boot=None, null=0.0):
    d = d.dropna(subset=[y] + regs).copy()
    if len(d) < len(regs) + 3: return {"n": int(len(d)), "skipped": "too few rows"}
    X = design(d, regs, fe); yv = d[y].values.astype(float); b, se, p, r2, adj = hc1(yv, X.values)
    out = {"n": int(len(d)), "platforms": int(d.platform.nunique()), "r2": float(r2), "adj_r2": float(adj), "fe": list(fe),
           "coef": {c: {"b": float(b[i]), "se": float(se[i]), "p": float(p[i])} for i, c in enumerate(X.columns) if not any(c.startswith(f + "_") for f in fe)}}
    if boot and boot in X.columns:
        j = list(X.columns).index(boot); wp, G, B = wild_p(yv, X.values, d.platform.values, j, null)
        out["wild"] = {"target": boot, "null": null, "p": wp, "clusters": G, "draws": B}
    if "gV" in regs and "gV" in X.columns:
        i = list(X.columns).index("gV"); out["p_slope_eq_1"] = float(2 * stats.norm.sf(abs((b[i] - 1) / se[i])))
    return out

# ------------------------------------------------------------------ tables
def t4(D):
    D = D.rename(columns={"gV_w": "TVG", "gR_w": "RG"}).copy(); D["IxTVG"] = D.idn * D.TVG
    D = D.assign(gV=D.TVG)
    ID, IN = D[D.idn == 1], D[D.idn == 0]
    base = ["Age", "lnAssets", "ROA_w", "DebtRatio_w"]; ty = ["OnDemand", "Travel", "Freelance", "Resale", "Payments"]
    return {"(1) Indonesian": fit(ID, "RG", ["gV"], boot="gV", null=1.0),
            "(1s) Indonesian without Shopee": fit(ID[ID.platform != "Shopee"], "RG", ["gV"], boot="gV", null=1.0),
            "(2) International": fit(IN, "RG", ["gV"]),
            "(3) Pooled": fit(D, "RG", ["gV", "idn", "IxTVG"], boot="IxTVG"),
            "(4) Indonesian, controls": fit(ID, "RG", ["gV"] + base, boot="gV", null=1.0),
            "(5) International, controls": fit(IN, "RG", ["gV"] + base + ty),
            "(6) Pooled, controls": fit(D, "RG", ["gV", "idn", "IxTVG"] + base + ty, boot="IxTVG"),
            "(5c) International, controls, country FE": fit(IN, "RG", ["gV"] + base + ty, fe=("market",)),
            "(6c) Pooled, controls, country FE": fit(D, "RG", ["gV", "IxTVG"] + base + ty, fe=("market",), boot="IxTVG")}

def moves(version, D):
    # From 4 Dec 2026, Table 5.5 and Table C1 come from r7_moves_25.py (without Ozon, K12 in PREREGISTRATION.md); this 26-platform result is the row "With Ozon" of Table C1.
    ID = D[D.idn == 1].sort_values(["platform", "year"]); fmed, fmean = {}, {}
    for p, g in ID.groupby("platform"):
        g = g.reset_index(drop=True); ch = [abs(g.TakeRate[i] / g.TakeRate[i - 1] - 1) for i in range(1, len(g)) if g.year[i] - g.year[i - 1] == 1]
        if ch: fmed[p] = float(np.median(ch)); fmean[p] = float(np.mean(ch))
    fm = FM[FM.group != "Indonesia"].set_index("firm").median_abs
    if version == "S22": fm = fm.drop("Sea / Shopee")
    def compare(a, b, B=200000):
        a, b = np.asarray(a, float), np.asarray(b, float); pool = np.concatenate([a, b]); n = len(a)
        dm, dmed = a.mean() - b.mean(), np.median(a) - np.median(b); one_m = two_m = one_md = 0
        for _ in range(B):
            RNG.shuffle(pool); x, y = pool[:n], pool[n:]
            d = x.mean() - y.mean(); one_m += d >= dm - 1e-12; two_m += abs(d) >= abs(dm) - 1e-12
            one_md += np.median(x) - np.median(y) >= dmed - 1e-12
        t = stats.ttest_ind(a, b, equal_var=False)
        return {"n_idn": int(n), "n_intl": int(len(b)), "mean_idn": float(a.mean()), "mean_intl": float(b.mean()), "diff_means": float(dm),
                "welch_p_two_sided": float(t.pvalue), "perm_p_one_sided_mean": (one_m + 1) / (B + 1), "perm_p_two_sided_mean": (two_m + 1) / (B + 1),
                "median_idn": float(np.median(a)), "median_intl": float(np.median(b)), "ratio_medians": float(np.median(a) / np.median(b)),
                "perm_p_one_sided_median": (one_md + 1) / (B + 1)}
    out = compare(list(fmed.values()), fm.values); out["indonesian_platforms"] = fmed
    out["check_without_shopee"] = compare([v for k, v in fmed.items() if k != "Shopee"], fm.values) if "Shopee" in fmed else None
    out["check_platform_means_indonesian"] = {"platform_means": fmean, "mean_of_platform_means": float(np.mean(list(fmean.values())))}
    return out

def t5(D):
    ty = ["OnDemand", "Travel", "Freelance", "Resale", "Payments"]
    old = ["Age", "lnAssets", "ROA_w", "DebtRatio_w"]; new = old + ["TobinQ_w", "CashRatio", "Tangibility"]
    out = {}
    for sname, S, extra in (("Indonesian", D[D.idn == 1], []), ("International", D[D.idn == 0], ty), ("Pooled", D, ["idn"] + ty)):
        for y0 in ("lnWedge_w", "EcoRatio_w", "TakeRate_w"):
            y = y0.replace("_w", "_raw") if sname == "Indonesian" and y0 != "lnWedge_w" else y0
            out[f"{sname}|{y0}|a0 18 Nov controls"] = fit(S, y, old + extra, boot="Age")
            out[f"{sname}|{y0}|a new controls"] = fit(S, y, new + extra, boot="Age")
            out[f"{sname}|{y0}|b new controls, year FE"] = fit(S, y, new + extra, fe=("year",), boot="Age")
            out[f"{sname}|{y0}|c new controls, platform FE"] = fit(S, y, new, fe=("platform",), boot="Age")
    return out

def summary(D):
    V = ["V", "R", "Wedge", "EcoRatio_w", "TakeRate_w", "gR_w", "gV_w", "Age", "lnAssets", "ROA_w", "DebtRatio_w", "TobinQ_w", "CashRatio", "Tangibility"]
    return {g: {v: {"N": int(D.loc[D.idn == i, v].notna().sum()), "mean": float(D.loc[D.idn == i, v].mean()), "p50": float(D.loc[D.idn == i, v].median()),
                    "sd": float(D.loc[D.idn == i, v].std())} for v in V} for g, i in (("Indonesian", 1), ("International", 0))}

R = {}
for v in ("S20", "S22"):
    D = build(v)
    R[v] = {"rows": {"indonesian": int((D.idn == 1).sum()), "international": int((D.idn == 0).sum()),
                     "indonesian_platforms": sorted(D[D.idn == 1].platform.unique().tolist())},
            "corr_Age_lnAssets_idn": float(D[D.idn == 1][["Age", "lnAssets"]].corr().iloc[0, 1]),
            "summary": summary(D), "T4": t4(D), "moves": moves(v, D), "T5": t5(D)}
json.dump(R, open("tables/round7_results.json", "w"), indent=1, default=float)

# ------------------------------------------------------------------ preview
def cell(m, c):
    if "coef" not in m or c not in m["coef"]: return ""
    x = m["coef"][c]; s = "***" if x["p"] < .01 else "**" if x["p"] < .05 else "*" if x["p"] < .1 else ""
    return f"{x['b']:.3f}{s} ({x['se']:.3f})"
L = ["# Round 7 preview (28 Nov 2026; exploratory, R7 in PREREGISTRATION.md)", ""]
for v in ("S20", "S22"):
    r = R[v]; L += [f"## {v}: {r['rows']['indonesian']} Indonesian rows ({', '.join(r['rows']['indonesian_platforms'])}), {r['rows']['international']} international", ""]
    L += ["### T4 growth regressions", "", "| Column | n | TransValueGrowth | IndonesiaRegion x TVG | Age | wild p | p(slope=1) | R2 |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for c, m in r["T4"].items():
        L.append(f"| {c} | {m.get('n')} | {cell(m, 'gV')} | {cell(m, 'IxTVG')} | {cell(m, 'Age')} | {m.get('wild', {}).get('p', ''):} | {m.get('p_slope_eq_1', ''):} | {m.get('r2', 0):.3f} |")
    for lab, mv in (("all", r["moves"]), ("without Shopee", r["moves"].get("check_without_shopee"))):
        if not mv: continue
        L += ["", f"### Take-rate moves ({lab}): means {mv['mean_idn']:.3f} vs {mv['mean_intl']:.3f}, difference {mv['diff_means']:.3f} (Welch two-sided p {mv['welch_p_two_sided']:.3f}; permutation p one-sided {mv['perm_p_one_sided_mean']:.4f}, two-sided {mv['perm_p_two_sided_mean']:.4f}); "
              f"medians {mv['median_idn']:.3f} vs {mv['median_intl']:.3f}, {mv['ratio_medians']:.2f}x (p {mv['perm_p_one_sided_median']:.4f}); {mv['n_idn']} vs {mv['n_intl']} platforms"]
    L += [f"Platform-mean version (Indonesian): mean of platform means {r['moves']['check_platform_means_indonesian']['mean_of_platform_means']:.3f}", ""]
    L += ["### T5 determinants: coefficient on Age", "", "| Sample | Dependent | Spec | n | Age | wild p (Age) | TobinQ | CashRatio | Tangibility | adj R2 |", "|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for key, m in r["T5"].items():
        s, y, spec = key.split("|")
        L.append(f"| {s} | {y} | {spec} | {m.get('n')} | {cell(m, 'Age')} | {m.get('wild', {}).get('p', '')} | {cell(m, 'TobinQ_w')} | {cell(m, 'CashRatio')} | {cell(m, 'Tangibility')} | {m.get('adj_r2', float('nan')):.3f} |")
    L.append("")
open("tables/round7_preview.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
