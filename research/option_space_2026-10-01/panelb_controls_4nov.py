"""G5 (4 Nov 2026): Panel B regression row with ROA and DebtRatio added (specification fixed in PREREGISTRATION.md before the run).
Platform level, as in h1_controls_h2_province.py (A3): ln(median yearly take-rate move) on IndonesiaRegion with years since listing, size and platform type, plus each platform's median ROA and DebtRatio.
Run from this folder: python3 panelb_controls_4nov.py -> tables/panelb_controls_4nov.json"""
import json, os
import numpy as np, pandas as pd
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L = pd.read_csv("tables/regression_panel.csv")
C = pd.read_csv("tables/baseline_coverage.csv")[["key", "year", "roa", "debt_ratio"]]
L = L.merge(C, on=["key", "year"], how="left")
wins = lambda s: s.clip(*s.dropna().quantile([.05, .95]))
L["roa_w"], L["debt_w"] = wins(L.roa), wins(L.debt_ratio)
L["idn"] = L.indonesia_region
for t in ("on-demand", "travel", "freelance", "resale"): L["t_" + t.replace("-", "_")] = (L.type == t).astype(int)
d = L.dropna(subset=["g_R", "g_V"]).copy(); d["move"] = np.abs((1 + d.g_R) / (1 + d.g_V) - 1)
P = d.groupby("key").agg(move=("move", "median"), idn=("idn", "first"), ln_assets=("ln_assets_usd", "median"), age=("ln1_years_listed", "median"), roa=("roa_w", "median"), debt=("debt_w", "median"),
                         t_on_demand=("t_on_demand", "first"), t_travel=("t_travel", "first"), t_freelance=("t_freelance", "first"), t_resale=("t_resale", "first"))
P["lnmove"] = np.log(P.move)
def hc3(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b; XtXi = np.linalg.inv(X.T @ X); h = np.einsum("ij,jk,ik->i", X, XtXi, X)
    V = XtXi @ (X.T * (e / (1 - h)) ** 2) @ X @ XtXi; return b, np.sqrt(np.diag(V))
TY = ["t_on_demand", "t_travel", "t_freelance", "t_resale"]
rng = np.random.default_rng(20261104); out = []
for lab, cols, need in (("and platform type (first controls)", ["idn", "age", "ln_assets"] + TY, ["age", "ln_assets"]), ("same platforms, with ROA and DebtRatio", ["idn", "age", "ln_assets"] + TY, ["age", "ln_assets", "roa", "debt"]),
                        ("and return on assets and debt", ["idn", "age", "ln_assets"] + TY + ["roa", "debt"], ["age", "ln_assets", "roa", "debt"])):
    Q = P.dropna(subset=need)
    if lab.startswith("same"): cols = ["idn", "age", "ln_assets"] + TY
    X = np.column_stack([np.ones(len(Q))] + [Q[c].values.astype(float) for c in cols]); y = Q.lnmove.values; b, se = hc3(X, y)
    Xz = np.delete(X, 1, axis=1); fz = Xz @ np.linalg.lstsq(Xz, y, rcond=None)[0]; ez = y - fz; t0 = b[1] / se[1]; cnt = 0
    for _ in range(9999):
        bb, ss = hc3(X, fz + rng.permutation(ez)); cnt += abs(bb[1] / ss[1]) >= abs(t0)
    out.append(dict(spec=lab, platforms=int(len(Q)), idn=int(Q.idn.sum()), gap_times=float(np.exp(b[1])), ln_gap=float(b[1]), hc3_se=float(se[1]), p_permutation=float((cnt + 1) / 10000)))
json.dump(out, open("tables/panelb_controls_4nov.json", "w"), indent=1)
for r in out: print(f"{r['spec']:40s} platforms={r['platforms']} idn={r['idn']} gap={r['gap_times']:.3f}x  ln={r['ln_gap']:.3f} se={r['hc3_se']:.3f}  perm p={r['p_permutation']:.3f}")
