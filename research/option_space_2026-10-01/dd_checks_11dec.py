"""DD1 (11 Dec 2026, exploratory; PREREGISTRATION.md). Due-diligence checks, not in the thesis. Reads only; prints to screen."""
import os, json
import numpy as np, pandas as pd
os.chdir("/home/phyrexian/Downloads/Invisible-ledger/research/option_space_2026-10-01")
exec(open("round7_tables.py").read().split('\nR = {}\nfor v in ("S20", "S22"):')[0])   # definitions and data only, writes nothing
D = build("S22")
rng = np.random.default_rng(20261211)

def cmp(a, b, B=100000):
    a, b = np.asarray(a, float), np.asarray(b, float); pool = np.concatenate([a, b]); n = len(a); dm = a.mean() - b.mean(); hit = 0
    for _ in range(B):
        rng.shuffle(pool); hit += abs(pool[:n].mean() - pool[n:].mean()) >= abs(dm) - 1e-12
    return f"{len(a)} v {len(b)} | mean move {a.mean():.3f} v {b.mean():.3f} ({a.mean()/b.mean():.1f}x) | p {(hit+1)/(B+1):.4f}"

# yearly take-rate moves
T = pd.read_csv("tables/transitions_master.csv"); S = pd.read_csv("tables/spinoff_panel.csv")
ext = T[T.set == "EXT_clean"].rename(columns={"y1": "year"})[["firm", "year", "dlnm"]]
new = S[(S.flag_1p != "exclude") & S.g_m.notna()].rename(columns={"entity": "firm", "g_m": "dlnm"})[["firm", "year", "dlnm"]]
X = pd.concat([ext, new]); X = X[~X.firm.isin(["Sea / Shopee", "Ozon"])].assign(move=lambda d: (np.exp(d.dlnm) - 1).abs())[["firm", "year", "move"]]
rows = []
for p, g in D[D.idn == 1].sort_values(["platform", "year"]).groupby("platform"):
    g = g.reset_index(drop=True)
    rows += [{"firm": p, "year": int(g.year[i]), "move": abs(g.TakeRate[i] / g.TakeRate[i-1] - 1)} for i in range(1, len(g)) if g.year[i] - g.year[i-1] == 1]
I = pd.DataFrame(rows)
med = lambda d: d.groupby("firm").move.median()
print("BASE (thesis Table 5)      ", cmp(med(I), med(X)))
print("indo pair years:", sorted(I.year.unique().tolist()), "| intl:", int(X.year.min()), "-", int(X.year.max()))
print("(b) pairs ending 2021+     ", cmp(med(I[I.year >= 2021]), med(X[X.year >= 2021])))
print("(b) pairs ending 2022-2024 ", cmp(med(I[I.year.between(2022, 2024)]), med(X[X.year.between(2022, 2024)])))
GOTO = ["Tokopedia", "GoTo (on-demand)", "GoPay"]
Io = I.assign(firm=I.firm.where(~I.firm.isin(GOTO), "GoTo group"))
print("(c) GoTo as one owner      ", cmp(med(Io), med(X)))

# five missing platforms
q = pd.read_csv("tables/peers_quarterly.csv"); q = q[q.status != "FAIL"].assign(year=lambda d: d.quarter.str[:4].astype(int))
a = q.groupby(["firm", "year"]).agg(V=("V", "sum"), R=("R", "sum"), n=("quarter", "count")).reset_index()
a = a[(a.n == 4) & a.firm.isin(["ABNB", "BKNG", "DASH", "LYFT", "UBER"]) & ~((a.firm == "DASH") & (a.year >= 2025))].sort_values(["firm", "year"])
a["m"] = a.R / a.V; prev = a.groupby("firm").shift(); ok = a.year - prev.year == 1
a["gV"] = np.where(ok, a.V / prev.V - 1, np.nan); a["gR"] = np.where(ok, a.R / prev.R - 1, np.nan); a["move"] = np.where(ok, (a.m / prev.m - 1).abs(), np.nan)
five = a.dropna(subset=["move"])
print("five added, own median moves:", {k: round(v, 3) for k, v in med(five).items()}, "| years", int(five.year.min()), "-", int(five.year.max()))
print("(d) with the five added    ", cmp(med(I), pd.concat([med(X), med(five)])))

def slope(Dx, label):
    r = t4(Dx)
    for c in ("(1) Indonesian", "(2) International", "(3) Pooled"):
        m = r[c]; co = m["coef"]
        extra = f"slope=1 p {m.get('p_slope_eq_1'):.3f}" if "p_slope_eq_1" in m else ""
        inter = f"interaction {co['IxTVG']['b']:.3f} (p {co['IxTVG']['p']:.3f})" if "IxTVG" in co else ""
        print(f"  {label:8s} {c:18s} n {m['n']:3d} slope {co['gV']['b']:.3f} {extra} {inter} wild p {m.get('wild',{}).get('p','-')}")
print("(d) growth regression, before and after adding the five")
slope(D, "thesis")
add = pd.DataFrame({"platform": a.firm, "year": a.year, "idn": 0, "market": "US", "type": "marketplace", "V": a.V, "R": a.R, "gV": a.gV, "gR": a.gR})
D5 = pd.concat([D, add], ignore_index=True)
for c in ("gV", "gR"):
    lo, hi = D5[c].quantile([.05, .95]); D5[c + "_w"] = D5[c].clip(lo, hi)
slope(D5, "plus 5")

# pooled take-rate gap
ty = ["OnDemand", "Travel", "Freelance", "Resale", "Payments"]
regs = ["Age", "lnAssets", "ROA_w", "DebtRatio_w", "TobinQ_w", "CashRatio", "Tangibility", "idn"] + ty
D["owner"] = D.platform.where(~D.platform.isin(GOTO), "GoTo group")
D["lnTake"] = np.log(D.TakeRate_raw)
def gap(y, g, label):
    d = D.dropna(subset=[y] + regs); Xd = design(d, regs); yv = d[y].values.astype(float); b, se, p, r2, adj = hc1(yv, Xd.values)
    j = list(Xd.columns).index("idn"); wp, G, B = wild_p(yv, Xd.values, d[g].values, j)
    print(f"{label:40s} n {len(d)} Indonesia {b[j]:+.3f} (robust p {p[j]:.4f}) wild p {wp:.4f}, {G} clusters")
gap("TakeRate_w", "platform", "BASE (thesis Table 6, take rate)")
gap("TakeRate_w", "owner", "(c) clustered by owner")
gap("lnTake", "platform", "(e) ln take rate, no clipping")
gap("lnTake", "owner", "(e) ln take rate, by owner")
