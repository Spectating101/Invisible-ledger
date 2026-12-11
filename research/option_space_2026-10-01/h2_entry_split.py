"""EXPLORATORY (11 Dec 2026), declared before it was run in PREREGISTRATION.md, item H2-ENTRY.
Splits the 2020->2022 change in online sales into entry less exit (extensive) and sales per earlier seller (intensive).
Licensed files (never committed); output is national aggregates only. Run: python3 h2_entry_split.py -> tables/h2_entry_split.json"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bps_microdata_tests import read_dbf, num, bracket_value, SCEN

D = "/home/phyrexian/Downloads/Invisible-ledger/_local/licensed_data/bps_silastik"
a = read_dbf(glob.glob(D + "/**/survei_ecommerce_2021.dbf", recursive=True)[0]); b = read_dbf(glob.glob(D + "/**/ecom2023.dbf", recursive=True)[0])
w0, w1 = num(a["w_usaha_fi"]), num(b["w_usaha_fi"]); start1 = num(b["r305"])
new = (start1 >= 2021) & (start1 <= 2022)

def sales(reading, scen):
    if reading == "A": v0 = bracket_value(num(a["rev_ol_set"]), scen)
    else: v0 = bracket_value(num(a["kategori_p"]), scen) * (100 - num(a["sum_of_r36"])) / 100
    return v0, bracket_value(num(b["kategori_p"]), scen) * (100 - num(b["r310a"])) / 100

def split(v0, v1, w0_, w1_, new_, exit_value=None):
    k0, k1 = np.isfinite(v0) & np.isfinite(w0_), np.isfinite(v1) & np.isfinite(w1_)
    N0, Y0 = w0_[k0].sum(), (v0[k0] * w0_[k0]).sum()
    old, nw = k1 & ~new_, k1 & new_
    N1o, Y1o = w1_[old].sum(), (v1[old] * w1_[old]).sum()
    N1n, Y1n = w1_[nw].sum(), (v1[nw] * w1_[nw]).sum()
    y0, y1o = Y0 / N0, Y1o / N1o
    ev = y0 if exit_value is None else exit_value
    # with an exit value other than the average, the sellers who stayed had a correspondingly different 2020 average
    stay_y0 = y0 if exit_value is None else (Y0 - (N0 - N1o) * ev) / N1o
    entry, exit_, intensive = Y1n, (N1o - N0) * ev, N1o * (y1o - stay_y0)
    dY = Y1o + Y1n - Y0
    assert abs(entry + exit_ + intensive - dY) < 1e-6 * abs(Y0)
    N1, Y1 = N1o + N1n, Y1o + Y1n
    return {"seller_count_growth": N1 / N0 - 1, "sales_growth": Y1 / Y0 - 1, "sales_per_seller_growth": (Y1 / N1) / y0 - 1,
            "new_share_of_sellers_2022": N1n / N1, "earlier_count_change": N1o / N0 - 1,
            "entry_over_base": entry / Y0, "exit_over_base": exit_ / Y0, "intensive_over_base": intensive / Y0,
            "extensive_share_of_change": (entry + exit_) / dY if dY > 0 else None,
            "new_sales_per_seller_over_earlier": (Y1n / N1n) / y1o}

res = {"cells": [], "rows": {"2020": len(w0), "2022": len(w1)}, "missing_start_year_share_2022": float(w1[~np.isfinite(start1)].sum() / np.nansum(w1))}
for reading in ("B", "A"):
    for scen in ("low", "mid", "high"):
        v0, v1 = sales(reading, scen)
        c = {"reading": reading, "scenario": scen, **split(v0, v1, w0, w1, new)}
        low0 = SCEN["low"][0] if scen == "low" else SCEN[scen][0]
        share0 = np.nanmean(num(a["sum_of_r36"]))
        c["sensitivity_exits_smallest_bracket"] = split(v0, v1, w0, w1, new, exit_value=low0 * (100 - share0) / 100)["extensive_share_of_change"]
        res["cells"].append(c)

# interval: resample rows within province, reading B mid
v0, v1 = sales("B", "mid"); rng = np.random.default_rng(20261211)
p0, p1 = np.array(a["prov"]), np.array(b["prov"])
g0 = [np.flatnonzero(p0 == p) for p in np.unique(p0)]; g1 = [np.flatnonzero(p1 == p) for p in np.unique(p1)]
draws, undefined = [], 0
for _ in range(2000):
    i = np.concatenate([rng.choice(g, len(g)) for g in g0]); j = np.concatenate([rng.choice(g, len(g)) for g in g1])
    s = split(v0[i], v1[j], w0[i], w1[j], new[j])["extensive_share_of_change"]
    if s is None: undefined += 1
    else: draws.append(s)
res["bootstrap_B_mid"] = {"draws": len(draws), "sales_did_not_rise": undefined,
                          "p2.5": float(np.percentile(draws, 2.5)) if draws else None, "p50": float(np.median(draws)) if draws else None,
                          "p97.5": float(np.percentile(draws, 97.5)) if draws else None,
                          "share_of_draws_above_half": float(np.mean(np.array(draws) > 0.5)) if draws else None}
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tables/h2_entry_split.json"), "w"), indent=1)
print("missing start year", round(res["missing_start_year_share_2022"], 4))
for c in res["cells"]:
    s = c["extensive_share_of_change"]; x = c["sensitivity_exits_smallest_bracket"]
    print(f"{c['reading']} {c['scenario']:4s} count {c['seller_count_growth']:+.1%} sales {c['sales_growth']:+.1%} per-seller {c['sales_per_seller_growth']:+.1%} | new {c['entry_over_base']:+.1%} exit {c['exit_over_base']:+.1%} intensive {c['intensive_over_base']:+.1%} | ext share {s if s is None else round(s,3)} | exits-small {x if x is None else round(x,3)} | new/earlier size {c['new_sales_per_seller_over_earlier']:.2f}")
print(res["bootstrap_B_mid"])
