"""EXPLORATORY (4 Nov 2026), declared before it was run in PREREGISTRATION.md, item G7.

Prof. Kong asked (25 Oct, repeated 1 Nov #938) for a regression of the national figures on their drivers, such as the number of businesses and of sellers.
A national regression has three published points (2022 to 2024), so the regression is run across provinces, for the activity years 2020 (file of 2021) and
2022 (file of 2023), the only two with revenue brackets. Outcome: growth of provincial online sales. Drivers: growth of the weighted seller count, growth of
the survey's own reach (sampled rows), the 2020 count. OLS with HC3 errors, as in Table 8. Every cell is reported; the main cell (reading A, mid, M2) was named
in advance.

Licensed files (never committed); output is coefficients only, no province values.
Run: python3 h2_province_sales_regression.py [--f2021 survei_ecommerce_2021.dbf --f2023 ecom2023.dbf]  ->  tables/h2_province_sales_results.json
"""
import argparse, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy import stats
from bps_microdata_tests import read_dbf, num, bracket_value, SCEN, BPS_2022_TOTAL

D = "/home/phyrexian/Downloads/Invisible-ledger/_local/licensed_data/bps_silastik"
ap = argparse.ArgumentParser()
ap.add_argument("--f2021", default=(glob.glob(D + "/**/survei_ecommerce_2021.dbf", recursive=True) or [None])[0])
ap.add_argument("--f2023", default=(glob.glob(D + "/**/ecom2023.dbf", recursive=True) or [None])[0])
args = ap.parse_args()
MIN_ROWS = 30

a, b = read_dbf(args.f2021), read_dbf(args.f2023)
w20, w22 = num(a["w_usaha_fi"]), num(b["w_usaha_fi"])
cat22, off22 = num(b["kategori_p"]), num(b["r310a"])

# the bracket period of the 2023 file, as in bps_microdata_tests.file2023 (annual reading must give a total within 0.5x to 2.0x of Rp783tn)
tot_mid = float(np.nansum(bracket_value(cat22, "mid", False) * (100 - off22) / 100 * w22))
assert 0.5 <= tot_mid / BPS_2022_TOTAL <= 2.0, "annual bracket reading fails the validation; stop"

def value(reading, scen):
    if reading == "A":   # 2020: online-revenue bracket, yearly
        v20 = bracket_value(num(a["rev_ol_set"]), scen, False) * w20
    else:                # 2020: revenue bracket times one minus the online-sales share sum_of_r36 (test E7, reading b)
        v20 = bracket_value(num(a["kategori_p"]), scen, False) * (100 - num(a["sum_of_r36"])) / 100 * w20
    v22 = bracket_value(cat22, scen, False) * (100 - off22) / 100 * w22
    return v20, v22

def hc3(y, X):
    n, k = X.shape; XtXi = np.linalg.inv(X.T @ X); bb = XtXi @ X.T @ y; e = y - X @ bb; h = np.einsum("ij,jk,ik->i", X, XtXi, X)
    V = XtXi @ (X.T * (e / (1 - h)) ** 2) @ X @ XtXi; se = np.sqrt(np.diag(V)); p = 2 * stats.t.sf(np.abs(bb / se), n - k)
    return bb, se, p, 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))

base = pd.DataFrame({"prov": a["prov"], "w": w20}).groupby("prov").agg(n20=("w", "size"), N20=("w", "sum")) \
    .join(pd.DataFrame({"prov": b["prov"], "w": w22}).groupby("prov").agg(n22=("w", "size"), N22=("w", "sum")), how="inner")
base = base[(base.n20 >= MIN_ROWS) & (base.n22 >= MIN_ROWS)]
res = {"provinces_with_both_files_and_at_least_30_rows": int(len(base)), "bracket_validation_mid_total_over_783tn": tot_mid / BPS_2022_TOTAL, "cells": []}

for reading in ("A", "B"):
    for scen in ("low", "mid", "high"):
        v20, v22 = value(reading, scen)
        V = pd.DataFrame({"prov": a["prov"], "v": v20}).groupby("prov").v.sum().to_frame("V20").join(pd.DataFrame({"prov": b["prov"], "v": v22}).groupby("prov").v.sum().to_frame("V22"), how="inner")
        c = base.join(V, how="inner"); c = c[(c.V20 > 0) & (c.V22 > 0)]
        c["gS"] = np.log(c.V22 / c.V20); c["gN"] = np.log(c.N22 / c.N20); c["gR"] = np.log(c.n22 / c.n20); c["lnN20"] = np.log(c.N20)
        cell = {"reading": reading, "scenario": scen, "provinces": int(len(c)), "sd_gS": float(c.gS.std()), "sd_gN": float(c.gN.std())}
        cov = np.cov(c.gN, c.gS)[0, 1]; vs = c.gS.var(); per = c.gS - c.gN
        cell["share_of_gS_variance_that_is_gN"] = float(cov / vs); cell["share_that_is_sales_per_seller"] = float(np.cov(per, c.gS)[0, 1] / vs)
        cell["corr_gN_gS"] = float(np.corrcoef(c.gN, c.gS)[0, 1]); cell["corr_gN_sales_per_seller_growth"] = float(np.corrcoef(c.gN, per)[0, 1])
        for mname, regs in (("M1", ["gN"]), ("M2", ["gN", "gR"]), ("M3", ["gN", "gR", "lnN20"])):
            X = np.column_stack([np.ones(len(c))] + [c[r].values for r in regs]); bb, se, p, r2 = hc3(c.gS.values, X)
            cell[mname] = {"r2": float(r2), "coef": {n: {"b": float(x), "se_hc3": float(s), "p": float(q)} for n, x, s, q in zip(["const"] + regs, bb, se, p)}}
        res["cells"].append(cell)

# 8 Nov 2026, added after the run above (not part of G7): the same three models with growth as the simple percentage change,
# the definition used everywhere else in the thesis (Prof. Kong, 24 Oct). Reported beside the declared log version, as for Table C4.
res["cells_simple_pct"] = []
for reading in ("A", "B"):
    for scen in ("low", "mid", "high"):
        v20, v22 = value(reading, scen)
        V = pd.DataFrame({"prov": a["prov"], "v": v20}).groupby("prov").v.sum().to_frame("V20").join(pd.DataFrame({"prov": b["prov"], "v": v22}).groupby("prov").v.sum().to_frame("V22"), how="inner")
        c = base.join(V, how="inner"); c = c[(c.V20 > 0) & (c.V22 > 0)]
        c["gS"] = c.V22 / c.V20 - 1; c["gN"] = c.N22 / c.N20 - 1; c["gR"] = c.n22 / c.n20 - 1; c["lnN20"] = np.log(c.N20)
        cell = {"reading": reading, "scenario": scen, "provinces": int(len(c))}
        for mname, regs in (("M1", ["gN"]), ("M2", ["gN", "gR"]), ("M3", ["gN", "gR", "lnN20"])):
            X = np.column_stack([np.ones(len(c))] + [c[r].values for r in regs]); bb, se, p, r2 = hc3(c.gS.values, X)
            cell[mname] = {"r2": float(r2), "coef": {n: {"b": float(x), "se_hc3": float(s), "p": float(q)} for n, x, s, q in zip(["const"] + regs, bb, se, p)}}
        res["cells_simple_pct"].append(cell)

os.makedirs("tables", exist_ok=True)
json.dump(res, open("tables/h2_province_sales_results.json", "w"), indent=1)
print("provinces:", res["provinces_with_both_files_and_at_least_30_rows"], "| bracket validation:", round(res["bracket_validation_mid_total_over_783tn"], 3))
print(f"{'rd':2s} {'scen':4s} {'n':>3s} | {'M1 b(gN)':>9s} {'p':>6s} | {'M2 b(gN)':>9s} {'p':>6s} {'b(gR)':>7s} {'p':>6s} | {'M3 b(gN)':>9s} {'p':>6s} | share_gN share_perseller corr")
for c in res["cells"]:
    m1, m2, m3 = c["M1"]["coef"], c["M2"]["coef"], c["M3"]["coef"]
    print(f"{c['reading']:2s} {c['scenario']:4s} {c['provinces']:3d} | {m1['gN']['b']:9.3f} {m1['gN']['p']:6.3f} | {m2['gN']['b']:9.3f} {m2['gN']['p']:6.3f} {m2['gR']['b']:7.3f} {m2['gR']['p']:6.3f} | {m3['gN']['b']:9.3f} {m3['gN']['p']:6.3f} | {c['share_of_gS_variance_that_is_gN']:7.3f} {c['share_that_is_sales_per_seller']:8.3f} {c['corr_gN_gS']:6.3f}")
print("simple percentage changes (added 8 Nov):")
for c in res["cells_simple_pct"]:
    m2 = c["M2"]["coef"]; print(f"{c['reading']:2s} {c['scenario']:4s} M2 b(gN) {m2['gN']['b']:7.3f} p {m2['gN']['p']:6.3f}  b(gR) {m2['gR']['b']:6.3f} p {m2['gR']['p']:6.3f}")
