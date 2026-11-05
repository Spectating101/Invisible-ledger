"""W1 (2 Nov 2026): within-platform maturity test of Prof. Kong's directional H1. Specification fixed in PREREGISTRATION.md before the first run.
Standard library only. Run from this folder: python3 h1_within_platform.py -> tables/h1_within_platform_results.json"""
import csv, json, math, random, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
R = list(csv.DictReader(open("tables/regression_panel.csv")))
def quantile(xs, q):
    s = sorted(xs); h = (len(s) - 1) * q; lo = int(math.floor(h)); hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (h - lo)
eco = [float(r["ecosystem_ratio"]) for r in R]; lo5, hi95 = quantile(eco, .05), quantile(eco, .95)
for r in R:
    r["take"] = float(r["R_usd"]) / float(r["V_usd"]); r["eco"] = min(max(float(r["ecosystem_ratio"]), lo5), hi95); r["x"] = float(r["ln1_years_listed"])

def inv(M):
    n = len(M); A = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c])); A[c], A[p] = A[p], A[c]
        d = A[c][c]; A[c] = [v / d for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0.0:
                f = A[r][c]; A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [row[n:] for row in A]

def independent(cols):
    """keep the columns (in order) that are not linear combinations of earlier ones"""
    kept, basis = [], []
    for j, c in enumerate(cols):
        v = c[:]; ss0 = sum(t * t for t in v)
        if ss0 < 1e-12: continue
        for b in basis:
            d = sum(x * y for x, y in zip(v, b)); v = [x - d * y for x, y in zip(v, b)]
        ss = sum(t * t for t in v)
        if ss > 1e-9 * ss0:
            nb = math.sqrt(ss); basis.append([t / nb for t in v]); kept.append(j)
    return kept

def run(rows, ycol, year_fe, draws, rng):
    # drop platforms with one observation, demean by platform
    cnt = {}
    for r in rows: cnt[r["platform"]] = cnt.get(r["platform"], 0) + 1
    rows = [r for r in rows if cnt[r["platform"]] > 1]
    plats = sorted({r["platform"] for r in rows}); G = len(plats); n = len(rows)
    years = sorted({int(r["year"]) for r in rows})
    cols = [[r["x"] for r in rows]]
    if year_fe: cols += [[1.0 if int(r["year"]) == y else 0.0 for r in rows] for y in years[1:]]
    y = [r[ycol] for r in rows]
    gi = [plats.index(r["platform"]) for r in rows]
    def demean(v):
        s = [0.0] * G; c = [0] * G
        for i, g in enumerate(gi): s[g] += v[i]; c[g] += 1
        return [v[i] - s[gi[i]] / c[gi[i]] for i in range(n)]
    cols = [demean(c) for c in cols]; y = demean(y)
    keep = independent(cols)
    if not keep or keep[0] != 0: return {"identified": False, "n": n, "platforms": G}
    cols = [cols[j] for j in keep]; K = len(cols)
    X = [[cols[j][i] for j in range(K)] for i in range(n)]
    XtX = [[sum(X[i][a] * X[i][b] for i in range(n)) for b in range(K)] for a in range(K)]
    A = inv(XtX); a0 = A[0]
    q = [sum(a0[j] * X[i][j] for j in range(K)) for i in range(n)]
    c_adj = G / (G - 1) * (n - 1) / (n - K)
    def fit(yv):
        Xty = [sum(X[i][j] * yv[i] for i in range(n)) for j in range(K)]
        b = [sum(A[a][j] * Xty[j] for j in range(K)) for a in range(K)]
        u = [yv[i] - sum(X[i][j] * b[j] for j in range(K)) for i in range(n)]
        sg = [0.0] * G
        for i in range(n): sg[gi[i]] += q[i] * u[i]
        se = math.sqrt(c_adj * sum(s * s for s in sg))
        return b[0], se
    b1, se1 = fit(y); t0 = b1 / se1 if se1 > 0 else float("nan")
    # restricted model (null imposed): drop the regressor of interest
    if K > 1:
        Xo = [row[1:] for row in X]; Ko = K - 1
        Ao = inv([[sum(Xo[i][a] * Xo[i][b] for i in range(n)) for b in range(Ko)] for a in range(Ko)])
        Xty = [sum(Xo[i][j] * y[i] for i in range(n)) for j in range(Ko)]
        bo = [sum(Ao[a][j] * Xty[j] for j in range(Ko)) for a in range(Ko)]
        fitted = [sum(Xo[i][j] * bo[j] for j in range(Ko)) for i in range(n)]
    else: fitted = [0.0] * n
    ur = [y[i] - fitted[i] for i in range(n)]
    ge = 0
    for _ in range(draws):
        w = [rng.choice((-1.0, 1.0)) for _ in range(G)]
        ys = [fitted[i] + w[gi[i]] * ur[i] for i in range(n)]
        b, se = fit(ys)
        if se > 0 and abs(b / se) >= abs(t0) - 1e-12: ge += 1
    return {"identified": True, "n": n, "platforms": G, "coef": b1, "se": se1, "t": t0, "wild_p": (ge + 1) / (draws + 1), "k_regressors": K}

if __name__ == "__main__":
    DRAWS = 9999; rng = random.Random(20261102)
    samples = {"all 32 platforms": R, "27 foreign": [r for r in R if r["indonesia_region"] == "0"], "5 Indonesian and regional": [r for r in R if r["indonesia_region"] == "1"]}
    out = {"winsor_bounds_ecoratio": [lo5, hi95], "draws": DRAWS, "cells": []}
    for sname, rows in samples.items():
        for ycol, yname in (("take", "TakeRate"), ("eco", "EcoRatio")):
            for fe, fname in ((False, "platform FE"), (True, "platform + year FE")):
                res = run(rows, ycol, fe, DRAWS, rng); res.update({"sample": sname, "outcome": yname, "spec": fname})
                out["cells"].append(res)
                if res["identified"]:
                    pred = 1 if yname == "TakeRate" else -1
                    print(f'{sname:27s} {yname:9s} {fname:19s} n={res["n"]:3d} G={res["platforms"]:2d} b={res["coef"]:9.4f} se={res["se"]:8.4f} p_wild={res["wild_p"]:.3f} sign {"as predicted" if res["coef"]*pred>0 else "opposite"}', flush=True)
                else: print(f'{sname:27s} {yname:9s} {fname:19s} not identified', flush=True)
    json.dump(out, open("tables/h1_within_platform_results.json", "w"), indent=1)
