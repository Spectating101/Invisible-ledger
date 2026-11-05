"""W2 (2 Nov 2026): the same platform controls (ROA and DebtRatio added) in Tables 5.4 and 5.5. Specification fixed in PREREGISTRATION.md before the first run.
Needs numpy and pandas. Run from this folder: python3 h1_baseline_controls.py -> tables/h1_baseline_controls_results.json and a printed table."""
import json, os
import numpy as np, pandas as pd
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P = pd.read_csv("tables/regression_panel.csv")
C = pd.read_csv("tables/baseline_coverage.csv")[["key", "year", "roa", "debt_ratio"]].rename(columns={"debt_ratio": "debt"})
P = P.merge(C, on=["key", "year"], how="left")
def wins(s, lo=.05, hi=.95):
    a, b = s.dropna().quantile(lo), s.dropna().quantile(hi); return s.clip(a, b)
P["gR"], P["gV"], P["eco"] = wins(P.g_R), wins(P.g_V), wins(P.ecosystem_ratio)
P["roa_w"], P["debt_w"] = wins(P.roa), wins(P.debt)
P["idn"] = P.indonesia_region.astype(float); P["idnxgV"] = P.idn * P.gV
for t in ("on-demand", "travel", "freelance", "resale"): P["T_" + t] = (P.type == t).astype(float)
TYPES = ["T_on-demand", "T_travel", "T_freelance", "T_resale"]
MACRO = ["gdp_growth", "inflation", "household_growth", "policy_rate"]
def ols_cluster(y, X, cl, j=1):
    XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; u = y - X @ b; n, k = X.shape
    G = len(np.unique(cl)); S = np.zeros((k, k))
    for g in np.unique(cl):
        m = cl == g; s = X[m].T @ u[m]; S += np.outer(s, s)
    V = XtXi @ S @ XtXi * (G / (G - 1)) * ((n - 1) / (n - k))
    return b, u, V[j, j] ** .5, XtXi
def hc1(y, X):
    XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; u = y - X @ b; n, k = X.shape
    V = XtXi @ (X.T * u ** 2) @ X @ XtXi * n / (n - k); return b, V.diagonal() ** .5
def wild_p(y, X, cl, j, draws=2999, seed=20261102):
    rng = np.random.default_rng(seed); b, u, se, XtXi = ols_cluster(y, X, cl, j); t0 = b[j] / se
    Xo = np.delete(X, j, axis=1); bo = np.linalg.lstsq(Xo, y, rcond=None)[0]; fo = Xo @ bo; uo = y - fo
    ids = np.unique(cl); idx = np.searchsorted(ids, cl); ge = 0
    for _ in range(draws):
        w = rng.choice([-1.0, 1.0], size=len(ids))[idx]; ys = fo + w * uo
        bs, _, ses, _ = ols_cluster(ys, X, cl, j)
        if ses > 0 and abs(bs[j] / ses) >= abs(t0) - 1e-12: ge += 1
    return (ge + 1) / (draws + 1)
def fit(df, ycol, xcols, key, year_fe=False, label=""):
    d = df.copy()
    cols = list(xcols)
    if year_fe:
        for y in sorted(d.year.unique())[1:]: d[f"Y{y}"] = (d.year == y).astype(float); cols.append(f"Y{y}")
    y = d[ycol].to_numpy(float); X = np.column_stack([np.ones(len(d))] + [d[c].to_numpy(float) for c in cols])
    cl = d.platform.to_numpy(); j = 1 + cols.index(key)
    b, se = hc1(y, X); p = wild_p(y, X, cl, j)
    names = ["const"] + cols; res = {names[i]: (round(float(b[i]), 3), round(float(se[i]), 3)) for i in range(len(names)) if not names[i].startswith("Y")}
    return dict(label=label, n=len(d), platforms=int(d.platform.nunique()), key=key, coef=round(float(b[j]), 3), se_hc1=round(float(se[j]), 3), wild_p=round(p, 3), coefs=res)
def block(name, df_pub, ycol, base, extra, key, year_fe=False, unwinsorized=True):
    need = ["roa_w", "debt_w"]
    df_res = df_pub.dropna(subset=need)
    out = {"a published": fit(df_pub, ycol, base, key, year_fe), "b published spec, restricted sample": fit(df_res, ycol, base, key, year_fe),
           "c with ROA and DebtRatio": fit(df_res, ycol, base + extra, key, year_fe)}
    if unwinsorized:
        d2 = df_pub.dropna(subset=["roa", "debt"]).copy(); d2["roa_w"], d2["debt_w"] = d2.roa, d2.debt
        out["c' unwinsorized ROA and DebtRatio"] = fit(d2, ycol, base + extra, key, year_fe)
    return out
R = {}
# Table 5.4 column (4)
b54 = ["gV", "idn", "idnxgV", "ln1_years_listed", "ln_assets_usd"] + TYPES
d54 = P.dropna(subset=["gR", "gV", "ln_assets_usd"])
R["Table 5.4 column (4)"] = block("5.4", d54, "gR", b54, ["roa_w", "debt_w"], "idnxgV")
# Table 5.5, six columns
b55 = ["idn", "ln1_years_listed", "ln_assets_usd"] + TYPES
for yname, ycol in (("lnWedge", "ln_wedge_usd"), ("EcoRatio", "eco")):
    for colno, (extra_macro, fe) in enumerate(((False, False), (True, False), (True, True)), 1):
        d = P.dropna(subset=[ycol, "ln_assets_usd"] + (MACRO if extra_macro else []))
        R[f"Table 5.5 {yname} column ({colno + (0 if yname == 'lnWedge' else 3)})"] = block("5.5", d, ycol, b55 + (MACRO if extra_macro else []), ["roa_w", "debt_w"], "idn", fe)
json.dump(R, open("tables/h1_baseline_controls_results.json", "w"), indent=1)
for k, v in R.items():
    print(k)
    for kk, r in v.items():
        extra = ""
        if "ROA" in kk and kk.startswith("c with"): extra = f" | ROA {r['coefs'].get('roa_w')} DebtRatio {r['coefs'].get('debt_w')}"
        print(f"   {kk:40s} N={r['n']:3d} G={r['platforms']:2d} {r['key']}: {r['coef']:8.3f} (se {r['se_hc1']:.3f}) wild p={r['wild_p']:.3f}{extra}", flush=True)
