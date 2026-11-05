"""EXPLORATORY (27 Oct 2026): does the Indonesia-only regression of Table 5.5 survive a wider sample? Prof. Kong's 27 Oct files added platform-years to the issuer-reported Indonesian
sample of Table 5.5 (13 platform-years, four platforms): Shopee's Indonesian business (Sea's reported GMV and revenue times Momentum Works' Indonesian share), the GoTo financial
technology segment (her "GoPay") for 2024-25, and GoTo on-demand for 2022-23 (which includes Vietnam, with revenue derived from a take rate). The added rows are in
tables/src/indonesia_extra_rows_kong_27oct.csv with the way each was obtained and what was and was not checked against the filings.
Variants, defined before the run (all reported): V0 the thesis sample; V1 plus Shopee Indonesia at Sea's own take rate; V1b plus Shopee Indonesia at the thesis's assumed 10 percent take rate;
V2 = V1 plus the financial technology segment; V3 = V2 plus GoTo on-demand 2022-23 (her 24 observations). Regressions as in Table 5.5, columns (1) and (2): errors clustered by platform
(CR1, t with G-1 degrees of freedom) and the exact wild cluster bootstrap over all 6^G assignments of the six Webb weights. Self-check: V0 reproduces the Age p-values of Table 5.5.
Inputs: tables/indonesia_panel.csv, tables/src/indonesia_extra_rows_kong_27oct.csv, tables/indonesia_determinants.json. Run: python3 indonesia_sample_sensitivity.py -> tables/indonesia_sample_sensitivity.json"""
import itertools, json, os
import numpy as np, pandas as pd
from scipy import stats
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def ols(y, X, g):
    n, kk = X.shape; XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b
    labs, inv = np.unique(g, return_inverse=True); Gc = len(labs); meat = np.zeros((kk, kk))
    for gi in range(Gc):
        s = X[inv == gi].T @ e[inv == gi]; meat += np.outer(s, s)
    c = Gc / (Gc - 1) * (n - 1) / (n - kk); V = c * XtXi @ meat @ XtXi; se = np.sqrt(np.diag(V)); t = b / se
    return b, se, t, 2 * stats.t.sf(np.abs(t), Gc - 1), e, Gc
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
def exact_wild_p(y, X, g, j):
    b, se, t, p, e, Gc = ols(y, X, g); t_obs = t[j]; Xr = np.delete(X, j, axis=1); br = np.linalg.lstsq(Xr, y, rcond=None)[0]; er = y - Xr @ br; fr = Xr @ br
    labs, inv = np.unique(g, return_inverse=True); cnt = tot = 0
    for w in itertools.product(WEBB, repeat=Gc):
        tt = ols(fr + np.array(w)[inv] * er, X, g)[2]; tot += 1; cnt += abs(tt[j]) >= abs(t_obs) - 1e-12
    return cnt / tot
A = pd.read_csv("tables/indonesia_panel.csv")
base = A[["platform", "year", "EcoRatio", "lnWedge", "TakeRate", "Age", "lnAssets", "ROA", "DebtRatio"]].copy()
X0 = pd.read_csv("tables/src/indonesia_extra_rows_kong_27oct.csv")
def build(r, rev=None):
    rv = r.rev_usd_m if rev is None else rev; w = r.tv_usd_m - rv
    return dict(platform=r.platform, year=r.year, EcoRatio=w / rv, lnWedge=np.log(w), TakeRate=rv / r.tv_usd_m, Age=r.year - r.founded, lnAssets=r.lnAssets, ROA=r.ROA, DebtRatio=r.DebtRatio)
sh, gp, gt = X0[X0.platform == "Shopee"], X0[X0.platform == "GoPay"], X0[X0.platform == "GoTo (on-demand)"]
shopee = pd.DataFrame([build(r) for r in sh.itertuples()]); shopee10 = pd.DataFrame([build(r, 0.10 * r.tv_usd_m) for r in sh.itertuples()])
gopay = pd.DataFrame([build(r) for r in gp.itertuples()]); goto = pd.DataFrame([build(r) for r in gt.itertuples()])
V = {"V0": ("The thesis sample: four platforms, Indonesia-only series (Table 5.5)", base), "V1": ("Plus Shopee's Indonesian business at Sea's own take rate", pd.concat([base, shopee])),
     "V1b": ("Plus Shopee's Indonesian business at an assumed 10 percent take rate", pd.concat([base, shopee10])), "V2": ("V1 plus the GoTo financial technology segment, 2024-25", pd.concat([base, shopee, gopay])),
     "V3": ("V2 plus GoTo on-demand 2022-23, including Vietnam (the 24 observations of Prof. Kong's table)", pd.concat([base, shopee, gopay, goto]))}
SPEC = {"1": ["Age"], "2": ["Age", "lnAssets", "ROA", "DebtRatio"]}
out = {}
for key, (lab, d0) in V.items():
    out[key] = {"label": lab, "n": int(len(d0)), "platforms": int(d0.platform.nunique()), "fits": {}}
    for dep, spec in (("EcoRatio", "1"), ("EcoRatio", "2"), ("TakeRate", "1"), ("lnWedge", "1")):
        cols = SPEC[spec]; d = d0.dropna(subset=[dep] + cols); X = np.column_stack([np.ones(len(d))] + [d[c].values for c in cols]); y = d[dep].values; g = d.platform.values
        b, se, t, p, e, Gc = ols(y, X, g)
        out[key]["fits"][f"{dep}_{spec}"] = {"n": int(len(d)), "clusters": int(Gc), "age_b": float(b[1]), "age_se": float(se[1]), "age_p_clustered": float(p[1]), "age_p_wild_exact": float(exact_wild_p(y, X, g, 1))}
D = json.load(open("tables/indonesia_determinants.json"))["ols"]
chk = {f"{dep}_{spec}": abs(out["V0"]["fits"][f"{dep}_{spec}"]["age_p_wild_exact"] - D[dep][0 if spec == "1" else 1]["age_p_wild_exact"]) for dep, spec in (("EcoRatio", "1"), ("EcoRatio", "2"), ("TakeRate", "1"), ("lnWedge", "1"))}
assert max(chk.values()) <= 1.5 / 1296, chk   # three of the four match exactly; column (2) of the ecosystem ratio can differ by one of the 1,296 patterns (a float tie in a near-singular fit)
out["selfcheck_V0_vs_table_5_5_age_wild_p_max_abs_diff"] = max(chk.values())
json.dump(out, open("tables/indonesia_sample_sensitivity.json", "w"), indent=1)
for k, v in out.items():
    if k.startswith("V"): print(k, v["n"], v["platforms"], {f: (round(x["age_b"], 3), round(x["age_p_clustered"], 3), round(x["age_p_wild_exact"], 3)) for f, x in v["fits"].items()})
