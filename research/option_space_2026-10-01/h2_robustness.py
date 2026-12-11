"""EXPLORATORY (11 Dec 2026), declared before it was run in PREREGISTRATION.md, item H2-ROB. Seller-count share of growth, 2020->2022.
Licensed files (never committed); output is national or group aggregates and province counts only. Run: python3 h2_robustness.py"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bps_microdata_tests import read_dbf, num, bracket_value

D = "/home/phyrexian/Downloads/Invisible-ledger/_local/licensed_data/bps_silastik"
a = read_dbf(glob.glob(D + "/**/survei_ecommerce_2021.dbf", recursive=True)[0]); b = read_dbf(glob.glob(D + "/**/ecom2023.dbf", recursive=True)[0])
w0, w1 = num(a["w_usaha_fi"]), num(b["w_usaha_fi"])
s0 = bracket_value(num(a["kategori_p"]), "mid") * (100 - num(a["sum_of_r36"])) / 100
s1 = bracket_value(num(b["kategori_p"]), "mid") * (100 - num(b["r310a"])) / 100
t0, t1 = num(a["sum_of_r39"]) * 12, num(b["r311"]) * 12
cap = lambda t: np.minimum(t, np.nanpercentile(t, 99))
p0, p1 = np.array(a["prov"]), np.array(b["prov"])

def share(v0, v1, i, j):
    """i, j: index arrays or boolean masks for the two years"""
    x0, x1, q0, q1 = v0[i], v1[j], w0[i], w1[j]
    k0, k1 = np.isfinite(x0), np.isfinite(x1)
    N0, N1 = q0[k0].sum(), q1[k1].sum(); Y0, Y1 = (x0[k0] * q0[k0]).sum(), (x1[k1] * q1[k1]).sum()
    if Y1 <= Y0: return None, N1 / N0 - 1, Y1 / Y0 - 1
    return float(np.log(N1 / N0) / np.log(Y1 / Y0)), float(N1 / N0 - 1), float(Y1 / Y0 - 1)

A0, A1 = np.ones(len(w0), bool), np.ones(len(w1), bool)
java = lambda p: np.array([str(x).strip()[:1] == "3" for x in p])
top0, top1 = num(a["kategori_p"]) == 4, num(b["kategori_p"]) == 4
mk0, mk1 = num(a["r307e"]) == 1, num(b["r307e"]) == 1
checks = {
    "sales (baseline)": share(s0, s1, A0, A1),
    "1 transactions": share(t0, t1, A0, A1),
    "2 transactions, capped": share(cap(t0), cap(t1), A0, A1),
    "3 sales, Java": share(s0, s1, java(p0), java(p1)),
    "3 sales, outside Java": share(s0, s1, ~java(p0), ~java(p1)),
    "4 sales, marketplace users": share(s0, s1, mk0, mk1),
    "4 sales, non-users": share(s0, s1, ~mk0, ~mk1),
    "5 sales, without top bracket": share(s0, s1, ~top0, ~top1),
}
res = {"checks": {k: {"seller_share": v[0], "seller_growth": v[1], "total_growth": v[2]} for k, v in checks.items()},
       "java_rows": [int(java(p0).sum()), int(java(p1).sum())]}
for name, (v0, v1) in {"sales": (s0, s1), "transactions": (t0, t1)}.items():
    got = []; fell = 0
    for p in np.intersect1d(p0, p1):
        i, j = p0 == p, p1 == p
        if i.sum() < 30 or j.sum() < 30: continue
        x = share(v0, v1, i, j)[0]
        if x is None: fell += 1
        else: got.append(x)
    res["provinces_" + name] = {"total_rose": len(got), "did_not_rise": fell, "above_half": int(sum(x > 0.5 for x in got)), "median": float(np.median(got))}
rng = np.random.default_rng(20261211)
g0 = [np.flatnonzero(p0 == p) for p in np.unique(p0)]; g1 = [np.flatnonzero(p1 == p) for p in np.unique(p1)]
D_ = {"sales": [], "transactions": []}; U = {"sales": 0, "transactions": 0}
for _ in range(2000):
    i = np.concatenate([rng.choice(g, len(g)) for g in g0]); j = np.concatenate([rng.choice(g, len(g)) for g in g1])
    for name, (v0, v1) in {"sales": (s0, s1), "transactions": (t0, t1)}.items():
        x = share(v0, v1, i, j)[0]
        if x is None: U[name] += 1
        else: D_[name].append(x)
res["interval"] = {n: {"p2.5": float(np.percentile(d, 2.5)), "p97.5": float(np.percentile(d, 97.5)), "above_half": float(np.mean(np.array(d) > 0.5)), "total_did_not_rise": U[n]} for n, d in D_.items()}
json.dump(res, open("tables/h2_robustness.json", "w"), indent=1)
for k, v in res["checks"].items():
    x = v["seller_share"]; print(f"{k:32s} sellers {v['seller_growth']:+.0%} total {v['total_growth']:+.0%} share {'n/a' if x is None else format(x,'.0%')}")
print("java rows", res["java_rows"]); print("prov sales", res["provinces_sales"]); print("prov trans", res["provinces_transactions"]); print(res["interval"])
