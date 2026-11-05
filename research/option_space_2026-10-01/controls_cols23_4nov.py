"""G6 (4 Nov 2026): the G4 controls in columns (2) and (3) of Table 5.4, and ROA and DebtRatio in the correlation matrix of Table 5.3. Specification fixed in PREREGISTRATION.md before the run.
Run from this folder: python3 controls_cols23_4nov.py -> tables/controls_cols23_4nov.json"""
import json, os
import numpy as np, pandas as pd
from scipy import stats
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P = pd.read_csv("tables/regression_panel.csv")
C = pd.read_csv("tables/baseline_coverage.csv")[["key", "year", "roa", "debt_ratio"]].rename(columns={"debt_ratio": "debt"})
P = P.merge(C, on=["key", "year"], how="left")
wins = lambda s: s.clip(*s.dropna().quantile([.05, .95]))
P["gR"], P["gV"], P["roa_w"], P["debt_w"] = wins(P.g_R), wins(P.g_V), wins(P.roa), wins(P.debt)
P["idn"] = P.indonesia_region.astype(float)
for t in ("on-demand", "travel", "freelance", "resale"): P["T_" + t.replace("-", "_")] = (P.type == t).astype(float)
def hc1(y, X):
    XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ X.T @ y; u = y - X @ b; n, k = X.shape
    V = XtXi @ (X.T * u ** 2) @ X @ XtXi * n / (n - k); r2 = 1 - (u @ u) / ((y - y.mean()) @ (y - y.mean())); return b, np.sqrt(np.diag(V)), r2, np.linalg.matrix_rank(X)
def webb_p(y, X, cl, j, null=1.0, B=9999, seed=20261104):
    W = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)]); rng = np.random.default_rng(seed)
    ids = np.unique(cl); idx = np.searchsorted(ids, cl); G = len(ids); n, k = X.shape
    def tstat(yy):
        XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ X.T @ yy; u = yy - X @ b; S = np.zeros((k, k))
        for g in range(G):
            s = X[idx == g].T @ u[idx == g]; S += np.outer(s, s)
        V = XtXi @ S @ XtXi * (G / (G - 1)) * ((n - 1) / (n - k)); return (b[j] - null) / np.sqrt(V[j, j])
    t0 = tstat(y); y0 = y - null * X[:, j]; Xr = np.delete(X, j, axis=1); fr = Xr @ np.linalg.lstsq(Xr, y0, rcond=None)[0]; er = y0 - fr; ge = 0
    for _ in range(B):
        ys = fr + null * X[:, j] + W[rng.integers(0, 6, G)][idx] * er; ge += abs(tstat(ys)) >= abs(t0) - 1e-12
    return (ge + 1) / (B + 1)
d = P.dropna(subset=["gR", "gV", "ln_assets_usd", "roa_w", "debt_w"])
TY = ["T_on_demand", "T_travel", "T_freelance", "T_resale"]
specs = {"col2_foreign_controls": (d[d.idn == 0], ["gV", "ln1_years_listed", "ln_assets_usd"] + TY + ["roa_w", "debt_w"]),
         "col3_indonesian_regional_controls": (d[d.idn == 1], ["gV", "ln1_years_listed", "ln_assets_usd", "T_on_demand", "roa_w", "debt_w"]),
         "col2_foreign_same_pairs_no_controls": (d[d.idn == 0], ["gV"]), "col3_indonesian_regional_same_pairs_no_controls": (d[d.idn == 1], ["gV"])}
R = {}
for k, (df, cols) in specs.items():
    X = np.column_stack([np.ones(len(df))] + [df[c].to_numpy(float) for c in cols]); y = df.gR.to_numpy(float); b, se, r2, rk = hc1(y, X)
    o = dict(n=int(len(df)), platforms=int(df.platform.nunique()), rank=int(rk), params=int(X.shape[1]), r2=float(r2),
             coef={c: dict(b=float(b[i + 1]), se=float(se[i + 1]), p=float(2 * stats.norm.sf(abs(b[i + 1] / se[i + 1])))) for i, c in enumerate(cols)}, const=dict(b=float(b[0]), se=float(se[0])),
             slope1_p_hc1=float(2 * stats.norm.sf(abs((b[1] - 1) / se[1]))))
    if k.startswith("col3") and rk == X.shape[1]: o["slope1_p_wild_webb"] = float(webb_p(y, X, df.platform.to_numpy(), 1))
    R[k] = o
# correlations for Table 5.3
L = pd.read_csv("tables/regression_panel.csv").merge(C, on=["key", "year"], how="left")
L["roa_w"], L["debt_w"] = wins(L.roa), wins(L.debt); L["E_w"] = wins(L.ecosystem_ratio); L["g_R_w"] = wins(L.g_R); L["g_V_w"] = wins(L.g_V); L["idn"] = L.indonesia_region
L["D_w"] = L.g_R_w - L.g_V_w
CV = [("ln_wedge_usd", "lnWedge"), ("ln_V_usd", "lnTransValue"), ("E_w", "EcoRatio"), ("g_R_w", "RevenueGrowth"), ("g_V_w", "TransValueGrowth"), ("ln_assets_usd", "lnAssets"), ("ln1_years_listed", "lnYearsListed"),
      ("idn", "IndonesiaRegion"), ("gdp_growth", "GDPGrowth"), ("inflation", "Inflation"), ("household_growth", "HouseholdGrowth"), ("policy_rate", "PolicyRate"), ("D_w", "GrowthDivergence")]
corr = {}
for nm, lab in (("roa_w", "ROA"), ("debt_w", "DebtRatio")):
    corr[lab] = {}
    for c, l in CV + [("roa_w", "ROA"), ("debt_w", "DebtRatio")]:
        if c == nm: continue
        z = L[[nm, c]].dropna(); r, p = stats.pearsonr(z.iloc[:, 0], z.iloc[:, 1]); corr[lab][l] = dict(r=float(r), p=float(p), n=int(len(z)))
R["correlations"] = corr
json.dump(R, open("tables/controls_cols23_4nov.json", "w"), indent=1)
for k, v in R.items():
    if k == "correlations": continue
    print(k, "n", v["n"], "G", v["platforms"], "rank", v["rank"], "of", v["params"], "R2", round(v["r2"], 3), "slope1 p(HC1)", round(v["slope1_p_hc1"], 3), "wild", round(v.get("slope1_p_wild_webb", float("nan")), 3))
    for c, x in v["coef"].items(): print(f"    {c:18s} {x['b']:8.3f} ({x['se']:.3f}) p={x['p']:.3f}")
for lab, d_ in corr.items(): print(lab, {l: (round(x["r"], 3), round(x["p"], 3)) for l, x in d_.items()})
