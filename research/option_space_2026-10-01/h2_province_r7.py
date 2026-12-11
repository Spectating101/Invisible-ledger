"""EXPLORATORY (28 Nov 2026), declared before it was run in PREREGISTRATION.md, item H2-R7.

Prof. Kong (21 Nov, K274/K275): Table 7 does not test H2; "a direct test to H2 is to regress national e-commerce value on other market variables, e.g. the
number of seller counts, the number of trades", "use a regression model or check the correlations instead of simply examining the sign".
The national series has three BPS points, so the regression runs across provinces, on the two activity years with sales values (2020, file of 2021;
2022, file of 2023), exactly as G7, with one new variable: trades, the weighted sum of each business's average monthly online sales transactions
(sum_of_r39 in the 2021 file, r311 in the 2023 file) times 12.
Models on the 68 province-years (34 provinces x 2 years):
  (1) lnSales on lnSellers and a 2022 dummy; (2) adds lnTradesPerSeller; (3) adds lnRows (the survey's own reach);
  (4) province and year fixed effects with lnSellers and lnTradesPerSeller, run as the 34 differences 2020->2022 (identical estimates), HC3.
Errors clustered by province (CR1, t with G-1 df) in (1) to (3).
Licensed files (never committed); output is coefficients and shares only, no province values.
Run: python3 h2_province_r7.py -> tables/h2_province_r7_results.json
29 Nov amendment (PREREGISTRATION.md): model (4) also reports p(lnSellers = 1)."""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy import stats
from bps_microdata_tests import read_dbf, num, bracket_value, BPS_2022_TOTAL

D = "/home/phyrexian/Downloads/Invisible-ledger/_local/licensed_data/bps_silastik"
a = read_dbf(glob.glob(D + "/**/survei_ecommerce_2021.dbf", recursive=True)[0]); b = read_dbf(glob.glob(D + "/**/ecom2023.dbf", recursive=True)[0])
MIN_ROWS = 30
w20, w22 = num(a["w_usaha_fi"]), num(b["w_usaha_fi"]); cat22, off22 = num(b["kategori_p"]), num(b["r310a"])
t20, t22 = num(a["sum_of_r39"]), num(b["r311"])
tot_mid = float(np.nansum(bracket_value(cat22, "mid", False) * (100 - off22) / 100 * w22))
assert 0.5 <= tot_mid / BPS_2022_TOTAL <= 2.0, "annual bracket reading fails the validation; stop"

def value(reading, scen):   # as G7 (h2_province_sales_regression.py)
    if reading == "A": v20 = bracket_value(num(a["rev_ol_set"]), scen, False) * w20
    else: v20 = bracket_value(num(a["kategori_p"]), scen, False) * (100 - num(a["sum_of_r36"])) / 100 * w20
    return v20, bracket_value(cat22, scen, False) * (100 - off22) / 100 * w22

def cr1(y, X, g):
    n, k = X.shape; XtXi = np.linalg.inv(X.T @ X); bb = XtXi @ X.T @ y; e = y - X @ bb
    labs, inv = np.unique(g, return_inverse=True); G = len(labs); meat = np.zeros((k, k))
    for i in range(G): s = X[inv == i].T @ e[inv == i]; meat += np.outer(s, s)
    V = G / (G - 1) * (n - 1) / (n - k) * XtXi @ meat @ XtXi; se = np.sqrt(np.diag(V))
    return bb, se, 2 * stats.t.sf(np.abs(bb / se), G - 1), 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))

def hc3(y, X):
    n, k = X.shape; XtXi = np.linalg.inv(X.T @ X); bb = XtXi @ X.T @ y; e = y - X @ bb; h = np.einsum("ij,jk,ik->i", X, XtXi, X)
    V = XtXi @ (X.T * (e / (1 - h)) ** 2) @ X @ XtXi; se = np.sqrt(np.diag(V))
    return bb, se, 2 * stats.t.sf(np.abs(bb / se), n - k), 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))

checks = {"trades_2020": {"answered": int(np.isfinite(t20).sum()), "rows": int(len(t20)), "median": float(np.nanmedian(t20)), "p99": float(np.nanpercentile(t20, 99)), "zeros": int((t20 == 0).sum())},
          "trades_2022": {"answered": int(np.isfinite(t22).sum()), "rows": int(len(t22)), "median": float(np.nanmedian(t22)), "p99": float(np.nanpercentile(t22, 99)), "zeros": int((t22 == 0).sum())}}
agg = lambda prov, w, t: pd.DataFrame({"prov": prov, "w": w, "t": np.nan_to_num(t) * 12 * w}).groupby("prov").agg(n=("w", "size"), N=("w", "sum"), T=("t", "sum"))
base = agg(a["prov"], w20, t20).add_suffix("20").join(agg(b["prov"], w22, t22).add_suffix("22"), how="inner")
base = base[(base.n20 >= MIN_ROWS) & (base.n22 >= MIN_ROWS)]
res = {"provinces": int(len(base)), "bracket_validation_mid_total_over_783tn": tot_mid / BPS_2022_TOTAL, "data_checks": checks, "cells": []}
for reading in ("A", "B"):
    for scen in ("low", "mid", "high"):
        v20, v22 = value(reading, scen)
        V = pd.DataFrame({"prov": a["prov"], "v": v20}).groupby("prov").v.sum().to_frame("V20").join(pd.DataFrame({"prov": b["prov"], "v": v22}).groupby("prov").v.sum().to_frame("V22"), how="inner")
        c = base.join(V, how="inner"); c = c[(c.V20 > 0) & (c.V22 > 0) & (c.T20 > 0) & (c.T22 > 0)]
        L = pd.concat([pd.DataFrame({"prov": c.index, "y22": 0, "lnS": np.log(c.V20), "lnN": np.log(c.N20), "lnTPS": np.log(c.T20 / c.N20), "lnRows": np.log(c.n20)}),
                       pd.DataFrame({"prov": c.index, "y22": 1, "lnS": np.log(c.V22), "lnN": np.log(c.N22), "lnTPS": np.log(c.T22 / c.N22), "lnRows": np.log(c.n22)})])
        cell = {"reading": reading, "scenario": scen, "provinces": int(len(c))}
        for m, regs in (("1", ["lnN", "y22"]), ("2", ["lnN", "lnTPS", "y22"]), ("3", ["lnN", "lnTPS", "lnRows", "y22"])):
            X = np.column_stack([np.ones(len(L))] + [L[r].values.astype(float) for r in regs]); bb, se, p, r2 = cr1(L.lnS.values, X, L.prov.values)
            cell["model" + m] = {"n": int(len(L)), "r2": float(r2), "coef": {k: {"b": float(x), "se": float(s), "p": float(q)} for k, x, s, q in zip(["const"] + regs, bb, se, p)}}
        d = pd.DataFrame({"gS": np.log(c.V22 / c.V20), "gN": np.log(c.N22 / c.N20), "gTPS": np.log((c.T22 / c.N22) / (c.T20 / c.N20))})
        X = np.column_stack([np.ones(len(d)), d.gN, d.gTPS]); bb, se, p, r2 = hc3(d.gS.values, X)
        cell["model4"] = {"n": int(len(d)), "r2": float(r2), "coef": {k: {"b": float(x), "se_hc3": float(s), "p": float(q)} for k, x, s, q in zip(["const", "lnN", "lnTPS"], bb, se, p)}}
        cell["model4"]["p_lnN_eq_1"] = float(2 * stats.t.sf(abs((bb[1] - 1) / se[1]), len(d) - 3))   # 29 Nov amendment: benchmark of one
        vs = d.gS.var(); cell["share_of_gS_variance_gN"] = float(np.cov(d.gN, d.gS)[0, 1] / vs)
        cell["share_of_gS_variance_gTPS"] = float(np.cov(d.gTPS, d.gS)[0, 1] / vs)
        cell["corr"] = {"gN_gS": float(d.gN.corr(d.gS)), "gTPS_gS": float(d.gTPS.corr(d.gS)), "gN_gTPS": float(d.gN.corr(d.gTPS))}
        res["cells"].append(cell)
json.dump(res, open("tables/h2_province_r7_results.json", "w"), indent=1)
print("provinces", res["provinces"], "| checks", checks)
for c in res["cells"]:
    m = c["model4"]["coef"]; m2 = c["model2"]["coef"]; m3 = c["model3"]["coef"]
    print(f"{c['reading']} {c['scenario']:4s} n={c['provinces']} | (2) lnN {m2['lnN']['b']:.3f} p{m2['lnN']['p']:.3f} lnTPS {m2['lnTPS']['b']:.3f} p{m2['lnTPS']['p']:.3f} R2 {c['model2']['r2']:.3f}"
          f" | (3) lnN {m3['lnN']['b']:.3f} p{m3['lnN']['p']:.3f} | (4) gN {m['lnN']['b']:.3f} p{m['lnN']['p']:.3f} gTPS {m['lnTPS']['b']:.3f} p{m['lnTPS']['p']:.3f} R2 {c['model4']['r2']:.3f}"
          f" | share gN {c['share_of_gS_variance_gN']:.3f} gTPS {c['share_of_gS_variance_gTPS']:.3f}")
