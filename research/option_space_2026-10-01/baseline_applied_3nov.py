"""G4 (3 Nov 2026): the W2 baseline (ROA and DebtRatio added) applied to the main Tables 5.4 (column 4) and 5.5 (all six columns).
The specification is the one registered as W2 on 2 Nov, unchanged: ROA and DebtRatio winsorized at the 5th and 95th percentiles like the other variables,
platform-years without both statements dropped, HC1 errors with normal-approximation stars (the form of her 27 Oct tables), platform-clustered wild bootstrap (Rademacher, 2,999 draws).
Self-check: variant (a), the first specification on the full sample, reproduces the published coefficients of Tables 5.4 and 5.5 to three decimals.
Needs numpy, pandas, scipy. Run from this folder: python3 baseline_applied_3nov.py -> tables/baseline_applied_3nov.json, tables/baseline_applied_table_5_4.md, tables/baseline_applied_table_5_5.md, tables/baseline_applied_table_c7.md"""
import json, os
import numpy as np, pandas as pd
from scipy import stats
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
NEW = ["roa_w", "debt_w"]

def ols_cluster(y, X, cl, j):
    XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; u = y - X @ b; n, k = X.shape
    G = len(np.unique(cl)); S = np.zeros((k, k))
    for g in np.unique(cl):
        m = cl == g; s = X[m].T @ u[m]; S += np.outer(s, s)
    V = XtXi @ S @ XtXi * (G / (G - 1)) * ((n - 1) / (n - k))
    return b, u, V[j, j] ** .5
def hc1(y, X):
    XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; u = y - X @ b; n, k = X.shape
    V = XtXi @ (X.T * u ** 2) @ X @ XtXi * n / (n - k); return b, V.diagonal() ** .5, u
def wild_p(y, X, cl, j, draws=2999, seed=20261102):
    rng = np.random.default_rng(seed); b, u, se = ols_cluster(y, X, cl, j); t0 = b[j] / se
    Xo = np.delete(X, j, axis=1); bo = np.linalg.lstsq(Xo, y, rcond=None)[0]; fo = Xo @ bo; uo = y - fo
    ids = np.unique(cl); idx = np.searchsorted(ids, cl); ge = 0
    for _ in range(draws):
        w = rng.choice([-1.0, 1.0], size=len(ids))[idx]; ys = fo + w * uo
        bs, _, ses = ols_cluster(ys, X, cl, j)
        if ses > 0 and abs(bs[j] / ses) >= abs(t0) - 1e-12: ge += 1
    return (ge + 1) / (draws + 1)
def fit(df, ycol, xcols, key, year_fe=False):
    d = df.copy(); cols = list(xcols)
    if year_fe:
        for y in sorted(d.year.unique())[1:]: d[f"Y{y}"] = (d.year == y).astype(float); cols.append(f"Y{y}")
    y = d[ycol].to_numpy(float); X = np.column_stack([np.ones(len(d))] + [d[c].to_numpy(float) for c in cols])
    cl = d.platform.to_numpy(); j = 1 + cols.index(key)
    b, se, u = hc1(y, X); p = 2 * stats.norm.sf(np.abs(b / se)); n, k = X.shape
    r2 = 1 - (u @ u) / ((y - y.mean()) @ (y - y.mean())); adj = 1 - (1 - r2) * (n - 1) / (n - k)
    names = ["const"] + cols
    out = dict(n=int(n), platforms=int(d.platform.nunique()), r2=float(r2), adj_r2=float(adj), key=key, wild_p=float(wild_p(y, X, cl, j)),
               coef={names[i]: dict(b=float(b[i]), se=float(se[i]), p=float(p[i])) for i in range(len(names)) if not names[i].startswith("Y")})
    if "gV" in cols:  # H0: slope on TransValueGrowth equal to 1 (HC1, normal approximation)
        i = 1 + cols.index("gV"); out["slope1_p"] = float(2 * stats.norm.sf(abs((b[i] - 1) / se[i])))
    return out
def variants(df_pub, ycol, base, key, fe=False):
    df_res = df_pub.dropna(subset=NEW)
    return {"first": fit(df_pub, ycol, base, key, fe), "same_sample": fit(df_res, ycol, base, key, fe), "baseline": fit(df_res, ycol, base + NEW, key, fe)}

R = {}
b54 = ["gV", "idn", "idnxgV", "ln1_years_listed", "ln_assets_usd"] + TYPES
R["t54_col4"] = variants(P.dropna(subset=["gR", "gV", "ln_assets_usd"]), "gR", b54, "idnxgV")
b55 = ["idn", "ln1_years_listed", "ln_assets_usd"] + TYPES
for yname, ycol, off in (("lnWedge", "ln_wedge_usd", 0), ("EcoRatio", "eco", 3)):
    for c, (mac, fe) in enumerate(((False, False), (True, False), (True, True)), 1):
        d = P.dropna(subset=[ycol, "ln_assets_usd"] + (MACRO if mac else []))
        R[f"t55_col{c + off}"] = variants(d, ycol, b55 + (MACRO if mac else []), "idn", fe)

# ---- self-check: the first specification reproduces the published tables
pub = {"t54_col4": ("idnxgV", -0.552), "t55_col1": ("idn", -0.075), "t55_col2": ("idn", -0.302), "t55_col3": ("idn", 0.080),
       "t55_col4": ("idn", 15.214), "t55_col5": ("idn", 12.939), "t55_col6": ("idn", 17.092)}
for k, (v, x) in pub.items(): assert abs(R[k]["first"]["coef"][v]["b"] - x) < 0.0011, (k, R[k]["first"]["coef"][v]["b"], x)
json.dump(R, open("tables/baseline_applied_3nov.json", "w"), indent=1)

def star(p): return "∗∗∗" if p < .01 else "∗∗" if p < .05 else "∗" if p < .10 else ""
def f3(x): return f"{x:.3f}".replace("-", "−")
LAB = {"gV": "TransValueGrowth", "idn": "IndonesiaRegion", "idnxgV": "IndonesiaRegion × TransValueGrowth", "ln1_years_listed": "lnYearsListed", "ln_assets_usd": "lnAssets",
       "T_on-demand": "OnDemand", "T_travel": "Travel", "T_freelance": "Freelance", "T_resale": "Resale", "roa_w": "ROA", "debt_w": "DebtRatio",
       "gdp_growth": "GDPGrowth", "inflation": "Inflation", "household_growth": "HouseholdGrowth", "policy_rate": "PolicyRate", "const": "Constant"}
def rows(models, order):
    out = []
    for v in order:
        cs = [m["coef"].get(v) for m in models]
        if not any(cs): continue
        out.append(f"| {LAB[v]} | " + " | ".join((f3(c['b']) + star(c['p'])) if c else "" for c in cs) + " |")
        out.append("|  | " + " | ".join(f"({f3(c['se'])})" if c else "" for c in cs) + " |")
    return out
m54 = R["t54_col4"]["baseline"]
open("tables/baseline_applied_table_5_4.md", "w").write(json.dumps({k: m54[k] for k in ("n", "platforms", "r2", "wild_p", "slope1_p")}, indent=1) + "\n" +
    "\n".join(rows([m54], ["gV", "idn", "idnxgV", "ln1_years_listed", "ln_assets_usd"] + TYPES + NEW + ["const"])) + "\n")
M = [R[f"t55_col{i}"]["baseline"] for i in range(1, 7)]
t55 = ["| Variables | (1) | (2) | (3) | (4) | (5) | (6) |", "|---|---:|---:|---:|---:|---:|---:|", "| *Dependent variable* | lnWedge | lnWedge | lnWedge | EcoRatio | EcoRatio | EcoRatio |"]
t55 += rows(M, ["idn", "ln1_years_listed", "ln_assets_usd"] + TYPES + NEW + MACRO + ["const"])
t55 += ["| Observations | " + " | ".join(str(m["n"]) for m in M) + " |", "| Adjusted *R*^2^ | " + " | ".join(f3(m["adj_r2"]) for m in M) + " |",
        "| Year FE | No | No | Yes | No | No | Yes |", "| IndonesiaRegion, wild-bootstrap *p* (clustered by platform) | " + " | ".join(f3(m["wild_p"]) for m in M) + " |"]
open("tables/baseline_applied_table_5_5.md", "w").write("\n".join(t55) + "\n")
# ---- Table C7: the key coefficient under the three variants
cols = [("Table 5.4, column (4): IndonesiaRegion × TransValueGrowth", "t54_col4")] + [(f"Table 5.5, column ({i}): IndonesiaRegion, {'lnWedge' if i < 4 else 'EcoRatio'}", f"t55_col{i}") for i in range(1, 7)]
c7 = ["| Coefficient | First specification, full sample | N | Same specification, sample with both statements | N | With ROA and DebtRatio (main table) | N |", "|---|---:|---:|---:|---:|---:|---:|"]
for lab, k in cols:
    v = R[k]; key = v["first"]["key"]; cells = []
    for s in ("first", "same_sample", "baseline"):
        c = v[s]["coef"][key]; cells += [f"{f3(c['b'])}{star(c['p'])} ({f3(c['se'])}); bootstrap *p* {f3(v[s]['wild_p'])}", str(v[s]["n"])]
    c7.append(f"| {lab} | " + " | ".join(cells) + " |")
open("tables/baseline_applied_table_c7.md", "w").write("\n".join(c7) + "\n")
print("self-check passed; main-table numbers:")
for k, v in R.items():
    for s in ("first", "same_sample", "baseline"):
        r = v[s]; c = r["coef"][r["key"]]; print(f"  {k:9s} {s:11s} N={r['n']:3d} G={r['platforms']:2d} {c['b']:8.3f} (se {c['se']:.3f}) p_hc1={c['p']:.3f} wild={r['wild_p']:.3f} adjR2={r['adj_r2']:.3f}")
