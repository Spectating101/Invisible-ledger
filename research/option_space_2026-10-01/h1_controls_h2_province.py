"""EXPLORATORY (26 Oct 2026, designed after the data were seen): two further tests that follow Prof. Kong's comments (24 Oct).

A. H1 with controls and with a small-cluster p-value (public data only). Table 5.3 has a slope of 0.40 for the five Indonesian and regional platforms and a
   group difference of -0.59, but (i) the group difference is not tested against the obvious alternative explanation, that the Indonesian platforms are
   young, small or of a different type, and (ii) 5 clusters give unreliable cluster-robust p-values. Here: the interaction model with controls added step by
   step, with a wild cluster bootstrap p-value (Rademacher weights; null imposed) for the group difference, and for the Indonesian slope a wild bootstrap
   with Webb six-point weights (the right choice with 5 clusters) under the null that the slope is 1, plus leave-one-platform-out slopes.
   Input: tables/regression_panel.csv. No licensed data.

B. The count of online sellers by province, 2022 to 2023 (licensed BPS files; run on the researcher's machine only; output is regression coefficients, no
   province values). The 2024 file has no revenue amounts, so sales value cannot be built by province; the extensive margin can. Her comment 47 asks for a
   regression of the national figures on their drivers, such as the number of businesses. Province count growth g_N is regressed on two things that
   could move it: real entry (the entrants' share of the 2023 count, from the start-year question, as the growth that entry alone could produce) and the
   survey's own reach (growth in the number of sampled rows). A second regression takes the growth that entry cannot explain and asks whether the survey's
   reach predicts it. 34 provinces, heteroskedasticity-robust (HC3) errors.
   Run: python3 h1_controls_h2_province.py [--f2023 ecom2023.dbf --f2024 e_commerce2024.dbf] -> tables/h1_controls_results.json, tables/h2_province_results.json
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy import stats

rng = np.random.default_rng(20261026)
ap = argparse.ArgumentParser(); ap.add_argument("--f2023"); ap.add_argument("--f2024"); args = ap.parse_args()

# ---------------------------------------------------------------- shared: cluster-robust OLS (CR1, t with G-1 df), as in kong_regressions.py
def ols(y, X, g):
    n, kk = X.shape; XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b
    labs, inv = np.unique(g, return_inverse=True); G = len(labs); meat = np.zeros((kk, kk))
    for gi in range(G):
        s = X[inv == gi].T @ e[inv == gi]; meat += np.outer(s, s)
    c = G / (G - 1) * (n - 1) / (n - kk); V = c * XtXi @ meat @ XtXi
    se = np.sqrt(np.diag(V)); t = b / se; p = 2 * stats.t.sf(np.abs(t), G - 1)
    return b, se, t, p, e, G

def wild(y, X, g, j, null_value=0.0, weights="rademacher", B=4999):
    """wild cluster bootstrap p-value for H0: beta_j = null_value (imposed)."""
    b, se, t, p, e, G = ols(y, X, g); t_obs = (b[j] - null_value) / se[j]
    y0 = y - null_value * X[:, j]; Xr = np.delete(X, j, axis=1); br = np.linalg.pinv(Xr.T @ Xr) @ Xr.T @ y0; er = y0 - Xr @ br; fr = Xr @ br + null_value * X[:, j]
    labs, inv = np.unique(g, return_inverse=True); cnt = 0
    webb = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
    for _ in range(B):
        w = (rng.choice([-1.0, 1.0], size=len(labs)) if weights == "rademacher" else rng.choice(webb, size=len(labs)))[inv]
        bb, ss, tt, *_ = ols(fr + w * er, X, g); cnt += abs((bb[j] - null_value) / ss[j]) >= abs(t_obs)
    return (cnt + 1) / (B + 1)

def hc1(y, X):
    """heteroskedasticity-robust (HC1) standard errors and normal p-values, as in kong_regressions.py (29 Oct: robust errors in every regression table)."""
    n, kk = X.shape; XtXi = np.linalg.pinv(X.T @ X); e = y - X @ (XtXi @ X.T @ y)
    V = n / (n - kk) * XtXi @ (X.T * e ** 2) @ X @ XtXi; se = np.sqrt(np.diag(V)); b = XtXi @ X.T @ y
    return se, 2 * stats.norm.sf(np.abs(b / se))

res = {}
# ================================================================ A. H1 with controls
L = pd.read_csv("tables/regression_panel.csv")
wins = lambda s: s.clip(*s.quantile([.05, .95]))
L["g_V_w"], L["g_R_w"] = wins(L.g_V), wins(L.g_R); L["idn"] = L.indonesia_region
for t in ("on-demand", "travel", "freelance", "resale"): L["type_" + t.replace("-", "_")] = (L.type == t).astype(int)
g = L.dropna(subset=["g_R_w", "g_V_w"]).copy(); g["gv_idn"] = g.g_V_w * g.idn
TYPES = ["type_on_demand", "type_travel", "type_freelance", "type_resale"]; MACRO = ["gdp_growth", "inflation", "household_growth", "policy_rate"]
STEPS = [("Table 5.3 column (1)", []), ("+ years since listing and size", ["ln1_years_listed", "ln_assets_usd"]), ("+ platform type", ["ln1_years_listed", "ln_assets_usd"] + TYPES),
         ("+ home-market macro variables", ["ln1_years_listed", "ln_assets_usd"] + TYPES + MACRO)]
rows = []
for label, ctrl in STEPS:
    for yfe in (False, True):
        cols = ["g_V_w", "idn", "gv_idn"] + ctrl; d = g.dropna(subset=cols).copy()
        X = d[cols].astype(float)
        if yfe: X = pd.concat([X, pd.get_dummies(d.year, prefix="yr", drop_first=True).astype(float)], axis=1)
        X.insert(0, "const", 1.0); b, se, t, p, e, G = ols(d.g_R_w.values, X.values, d.key.values); jn = list(X.columns).index("gv_idn"); jf = list(X.columns).index("g_V_w")
        rows.append({"spec": label, "year_effects": yfe, "n": int(len(d)), "clusters": int(G), "slope_foreign": float(b[jf]), "interaction": float(b[jn]), "interaction_se": float(se[jn]),
                     "interaction_p_cluster": float(p[jn]), "interaction_se_hc1": float(hc1(d.g_R_w.values, X.values)[0][jn]), "interaction_p_hc1": float(hc1(d.g_R_w.values, X.values)[1][jn]), "interaction_p_wild": float(wild(d.g_R_w.values, X.values, d.key.values, jn))})
res["A1_interaction_with_controls"] = rows
# Indonesian and regional platforms only: slope against 1, small-cluster inference
d = g[g.idn == 1].copy(); X = np.column_stack([np.ones(len(d)), d.g_V_w.values]); y = d.g_R_w.values; gg = d.key.values
b, se, t, p, e, G = ols(y, X, gg)
res["A2_indonesian_slope"] = {"n": int(len(d)), "clusters": int(G), "slope": float(b[1]), "se": float(se[1]), "p_slope_eq_1_cluster_t": float(2 * stats.t.sf(abs((b[1] - 1) / se[1]), G - 1)),
                              "p_slope_eq_1_wild_webb": float(wild(y, X, gg, 1, null_value=1.0, weights="webb", B=9999))}
lo = []
for k in sorted(set(gg)):
    m = gg != k; bb = np.linalg.lstsq(np.column_stack([np.ones(m.sum()), d.g_V_w.values[m]]), y[m], rcond=None)[0]; lo.append({"dropped": k, "slope": float(bb[1])})
res["A2_indonesian_slope"]["leave_one_platform_out"] = lo
# same on the unwinsorised growth rates
d0 = L.dropna(subset=["g_R", "g_V"]); d0 = d0[d0.idn == 1]; b0 = np.linalg.lstsq(np.column_stack([np.ones(len(d0)), d0.g_V]), d0.g_R, rcond=None)[0]
res["A2_indonesian_slope"]["slope_unwinsorised"] = float(b0[1])
# A3. the size of the yearly move in the take rate, one number per platform (the median of |simple percentage change|), with controls.
# Platform level (31 platforms, 5 Indonesian and regional); ln(move) on the Indonesia dummy, with years since listing and size, then platform type;
# HC3 errors and a Freedman-Lane permutation p-value (9,999 permutations of the residuals of the model without the dummy).
d3 = L.dropna(subset=["g_R", "g_V"]).copy(); d3["move"] = np.abs((1 + d3.g_R) / (1 + d3.g_V) - 1)
P = d3.groupby("key").agg(move=("move", "median"), idn=("idn", "first"), ln_assets=("ln_assets_usd", "median"), age=("ln1_years_listed", "median"),
                          t_on_demand=("type_on_demand", "first"), t_travel=("type_travel", "first"), t_freelance=("type_freelance", "first"), t_resale=("type_resale", "first")).dropna()
P["lnmove"] = np.log(P.move)
def _hc3(X, yy):
    bb = np.linalg.lstsq(X, yy, rcond=None)[0]; ee = yy - X @ bb; XtXi = np.linalg.inv(X.T @ X); h = np.einsum("ij,jk,ik->i", X, XtXi, X)
    V = XtXi @ (X.T * (ee / (1 - h)) ** 2) @ X @ XtXi; return bb, np.sqrt(np.diag(V))
rows3 = []
for lab, cols in (("no controls", ["idn"]), ("years since listing and size", ["idn", "age", "ln_assets"]), ("and platform type", ["idn", "age", "ln_assets", "t_on_demand", "t_travel", "t_freelance", "t_resale"])):
    X = np.column_stack([np.ones(len(P))] + [P[c].values.astype(float) for c in cols]); yv = P.lnmove.values; b, se = _hc3(X, yv)
    Xz = np.delete(X, 1, axis=1); fz = Xz @ np.linalg.lstsq(Xz, yv, rcond=None)[0]; ez = yv - fz; t0 = b[1] / se[1]; cnt = 0
    for _ in range(9999):
        bb, ss = _hc3(X, fz + rng.permutation(ez)); cnt += abs(bb[1] / ss[1]) >= abs(t0)
    rows3.append({"controls": lab, "platforms": int(len(P)), "indonesian_regional": int(P.idn.sum()), "ln_ratio": float(b[1]), "ratio": float(np.exp(b[1])), "hc3_se": float(se[1]), "p_permutation": float((cnt + 1) / 10000)})
res["A3_move_size_with_controls"] = {"median_move_idn": float(P[P.idn == 1].move.median()), "median_move_foreign": float(P[P.idn == 0].move.median()), "rows": rows3}
# A4. like with like: the same platform-level medians, Indonesian and regional marketplaces against foreign marketplaces, and all platforms except on-demand.
# One-sided Mann-Whitney and an exact permutation test of the difference in medians (every assignment of the Indonesian label).
import itertools
P["type"] = d3.groupby("key").type.first()
def _exact(sub):
    a = sub[sub.idn == 1].move.values; b = sub[sub.idn == 0].move.values; n1, n = len(a), len(sub); allv = sub.move.values; obs = np.median(a) - np.median(b); cnt = tot = 0
    for idx in itertools.combinations(range(n), n1):
        m = np.zeros(n, bool); m[list(idx)] = True; tot += 1; cnt += (np.median(allv[m]) - np.median(allv[~m])) >= obs - 1e-12
    return {"indonesian_regional": int(n1), "foreign": int(len(b)), "median_idn": float(np.median(a)), "median_foreign": float(np.median(b)), "ratio": float(np.median(a) / np.median(b)),
            "p_mann_whitney_one_sided": float(stats.mannwhitneyu(a, b, alternative="greater").pvalue), "p_exact_permutation": float(cnt / tot)}
res["A4_like_with_like"] = {"marketplaces_only": _exact(P[P.type == "marketplace"]), "all_except_on_demand": _exact(P[P.type != "on-demand"])}
json.dump(res, open("tables/h1_controls_results.json", "w"), indent=1); print(json.dumps(res, indent=1))

# ================================================================ B. province regression (licensed files)
if args.f2023 and args.f2024:
    from bps_microdata_tests import read_dbf, num
    a, bq = read_dbf(args.f2023), read_dbf(args.f2024)
    A = pd.DataFrame({"prov": a["prov"], "w": num(a["w_usaha_fi"])}); B = pd.DataFrame({"prov": bq["prov"], "w": num(bq["w_final"]), "start": num(bq["r307"])})
    ga = A.groupby("prov").agg(n0=("w", "size"), N0=("w", "sum")); gb = B.groupby("prov").agg(n1=("w", "size"), N1=("w", "sum"))
    gb["ent"] = B.assign(e=B.w * (B.start == 2023)).groupby("prov").e.sum() / gb.N1
    c = ga.join(gb, how="inner")
    c["g_N"] = c.N1 / c.N0 - 1; c["g_rows"] = c.n1 / c.n0 - 1; c["max_entry"] = c.ent / (1 - c.ent); c["excess"] = c.g_N - c.max_entry; c["lnN0"] = np.log(c.N0)
    def hc3(y, X):
        n, k = X.shape; XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b; h = np.einsum("ij,jk,ik->i", X, XtXi, X)
        V = XtXi @ (X.T * (e / (1 - h)) ** 2) @ X @ XtXi; se = np.sqrt(np.diag(V)); p = 2 * stats.t.sf(np.abs(b / se), n - k)
        return b, se, p, 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))
    def hc1_b(y, X):     # 29 Oct: HC1 errors, as in every other regression table of the thesis
        return hc1(y, X)
    out = {"provinces": int(len(c))}
    for name, dep, regs in (("B1_count_growth", "g_N", ["max_entry", "g_rows", "lnN0"]), ("B2_growth_entry_cannot_explain", "excess", ["g_rows", "lnN0"])):
        X = np.column_stack([np.ones(len(c))] + [c[r].values for r in regs]); y = c[dep].values; b, se, p, r2 = hc3(y, X)
        z = {r: float(((c[r] - c[r].mean()) / c[r].std()).values @ ((c[dep] - c[dep].mean()) / c[dep].std()).values / (len(c) - 1)) for r in regs}
        s1, p1 = hc1_b(y, X)
        out[name] = {"dep": dep, "r2": float(r2), "coef": {n: {"b": float(bb), "se": float(s), "p": float(pp), "se_hc1": float(a1), "p_hc1": float(q1)} for n, bb, s, pp, a1, q1 in zip(["const"] + regs, b, se, p, s1, p1)}, "corr_with_dep": z}
        # weighted by baseline count
        w = np.sqrt(c.N0.values); bw, sew, pw, r2w = hc3(y * w, X * w[:, None]); s1w, p1w = hc1_b(y * w, X * w[:, None])
        out[name]["weighted_by_baseline_count"] = {"r2": float(r2w), "coef": {n: {"b": float(bb), "se": float(ss), "p": float(pp), "se_hc1": float(a1), "p_hc1": float(q1)} for n, bb, ss, pp, a1, q1 in zip(["const"] + regs, bw, sew, pw, s1w, p1w)}}
    # B3. Is province count growth accompanied by rising revenue among sellers that were already online? Per province, the net share of incumbent sellers
    # (started online by 2022) reporting that online revenue rose less the share reporting it fell, against 2022 (2024 file, r315: 1 rose, 2 constant, 3 fell;
    # the microdata version of BPS Appendix 28). If the rise in the count were demand-led entry, the two should move together.
    from scipy.stats import spearmanr
    Bq = pd.DataFrame({"prov": bq["prov"], "w": num(bq["w_final"]), "start": num(bq["r307"]), "chg": num(bq["r315"])})
    Bi = Bq[(Bq.start <= 2022) & Bq.chg.isin([1, 2, 3])]; tot = Bi.w.groupby(Bi.prov).sum()
    c["net_incumbent"] = 100 * ((Bi.w * (Bi.chg == 1)).groupby(Bi.prov).sum() - (Bi.w * (Bi.chg == 3)).groupby(Bi.prov).sum()) / tot
    X = np.column_stack([np.ones(len(c)), c.net_incumbent.values]); y = c.g_N.values; b3_, se3, p3, r23 = hc3(y, X); w3 = np.sqrt(c.N0.values); bw3, sw3, pw3, r2w3 = hc3(y * w3, X * w3[:, None])
    rho, prho = spearmanr(c.g_N, c.net_incumbent)
    out["B3_count_growth_vs_incumbent_revenue_change"] = {"r2": float(r23), "coef": float(b3_[1]), "p": float(p3[1]), "weighted_r2": float(r2w3), "weighted_coef": float(bw3[1]), "weighted_p": float(pw3[1]),
                                                           "spearman_rho": float(rho), "spearman_p": float(prho)}
    json.dump(out, open("tables/h2_province_results.json", "w"), indent=1); print(json.dumps(out, indent=1))
