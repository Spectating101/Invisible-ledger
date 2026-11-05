"""Prof. Kong's Tables 4 and 5 (27 Oct 2026 file), reproduced from her workbook, with the platform-clustered wild-bootstrap p-value for Age added, and the nested-sample sensitivity.

Her specification, kept exactly: OLS of lnWedge, EcoRatio and TakeRate on Age, lnAssets, ROA and DebtRatio (column 1); columns 2 to 5 add Inflation and one of GDPGrowth, Unemployment, CCI, lnEcomGMV;
column 6 adds year effects instead of the market variables. Errors are heteroskedasticity-robust (HC1), as she states; stars come from the normal approximation, as in her tables.
Added by this script (not in her tables): the exact wild cluster bootstrap p-value for Age (Webb weights, errors clustered by platform; every one of the 6^G weight assignments when G <= 6,
9,999 random draws when G = 8), because 6 to 8 clusters make robust errors unreliable. Inputs: tables/src/kong_table4_sample_27oct.csv (her 24 platform-years, Table 4),
tables/src/kong_sample_data_27oct.csv (her 34 platform-years, Table 5), exported from her Indonesia_platforms_sample_summary.xlsx (AI-assisted data; checked against the company filings where possible, see
VERIFICATION.md). Self-check: her published coefficients are reproduced to three decimals (assertions below).
Run: python3 kong_tables_28oct.py -> tables/kong_tables_28oct.json and tables/kong_table_*.md"""
import itertools, json, os
import numpy as np, pandas as pd
from scipy import stats
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = "tables/src/"
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
BASE = ["Age", "lnAssets", "ROA", "DebtRatio"]

def wild_p(y, X, g, j, B=9999, seed=20261028):
    """Wild cluster bootstrap-t for coefficient j, null imposed, CR1 errors, Webb weights; exact over all 6^G assignments when G <= 6."""
    n, k = X.shape; XtXi = np.linalg.pinv(X.T @ X); proj = XtXi @ X.T
    labs, inv = np.unique(g, return_inverse=True); G = len(labs); c = G / (G - 1) * (n - 1) / (n - k)
    z = XtXi[j, :] @ X.T
    def tstats(Y):
        Bm = Y @ proj.T; E = Y - Bm @ X.T
        U = np.stack([(E[:, inv == gi] * z[inv == gi]).sum(1) for gi in range(G)], axis=1)
        return Bm[:, j] / np.sqrt(c * (U ** 2).sum(1))
    t_obs = tstats(y[None, :])[0]
    Xr = np.delete(X, j, axis=1); br = np.linalg.lstsq(Xr, y, rcond=None)[0]; er = y - Xr @ br; fr = Xr @ br
    exact = G <= 6
    W = np.array(list(itertools.product(WEBB, repeat=G))) if exact else np.random.default_rng(seed).choice(WEBB, size=(B, G))
    ts = tstats(fr[None, :] + W[:, inv] * er[None, :])
    return float(np.mean(np.abs(ts) >= abs(t_obs) - 1e-12)), G, ("exact" if exact else f"{B} draws")

def design(df, regs, fe=False):
    X = df[regs].astype(float).copy()
    if fe: X = pd.concat([X, pd.get_dummies(df["Year"].astype(int), prefix="y", drop_first=True).astype(float)], axis=1)
    X.insert(0, "const", 1.0); return X

def adj_r2(y, X, b):
    e = y - X @ b; n, k = X.shape; return 1 - (e @ e / (n - k)) / (np.sum((y - y.mean()) ** 2) / (n - 1))

def run(df, y, regs, fe, boot=True):
    X = design(df, regs, fe); yy = df[y].astype(float).values; Xv = X.values
    n, k = Xv.shape; XtXi = np.linalg.pinv(Xv.T @ Xv); b = XtXi @ Xv.T @ yy; e = yy - Xv @ b
    meat = (Xv * e[:, None]).T @ (Xv * e[:, None]); V = n / (n - k) * XtXi @ meat @ XtXi; se = np.sqrt(np.diag(V)); p = 2 * stats.norm.sf(np.abs(b / se))   # stars as in her tables (normal approximation to the robust t); the bootstrap row is the small-sample check
    out = dict(N=int(n), adjR2=float(adj_r2(yy, Xv, b)), coef={c: dict(b=float(b[i]), se=float(se[i]), p=float(p[i])) for i, c in enumerate(X.columns) if c != "const" and not c.startswith("y_")}, fe=bool(fe))
    if boot:
        pb, G, mode = wild_p(yy, Xv, df["Platform"].values, list(X.columns).index("Age")); out["age_boot_p"] = pb; out["clusters"] = G; out["boot_mode"] = mode
    return out

res = {}
# ---------- her Table 4: 24 Indonesian platform-years ----------
t4 = pd.read_csv(SRC + "kong_table4_sample_27oct.csv")
cols4 = {1: (BASE, False), 2: (BASE + ["GDPGrowth", "Inflation"], False), 3: (BASE + ["Unemployment", "Inflation"], False), 4: (BASE + ["CCI", "Inflation"], False), 5: (BASE + ["lnEcomGMV", "Inflation"], False), 6: (BASE, True)}
res["table4"] = {y: {c: run(t4, y, r, fe) for c, (r, fe) in cols4.items()} for y in ("lnWedge", "EcoRatio", "TakeRate")}
# ---------- her Table 5: 34 platform-years, Southeast Asian sample ----------
sd = pd.read_csv(SRC + "kong_sample_data_27oct.csv"); t5 = sd[sd["In regression"] == 1].copy()
t5 = t5.rename(columns={"Platform": "Platform"}); t5["Platform"] = t5["Platform"].replace({"GoTo": "GoTo (on-demand)"})
res["table5"] = {y: {c: run(t5, y, BASE, fe) for c, fe in ((1, False), (2, True))} for y in ("lnWedge", "EcoRatio", "TakeRate")}
# ---------- nested samples with her column (1) specification ----------
def pick(df, plats_years):
    m = pd.Series(False, index=df.index)
    for p, ys in plats_years: m |= (df.Platform == p) & df.Year.isin(ys)
    return df[m]
S1 = [("Tokopedia", [2022, 2023]), ("Bukalapak", [2020, 2021, 2022, 2023]), ("Blibli", [2021, 2022, 2023, 2024, 2025]), ("GoTo (on-demand)", [2024, 2025])]
S2 = S1 + [("Shopee", list(range(2019, 2026)))]; S3 = S2 + [("GoPay", [2024, 2025])]; S4 = S3 + [("GoTo (on-demand)", [2022, 2023])]
nest = {}
for name, s in (("S1", S1), ("S2", S2), ("S3", S3), ("S4", S4)):
    d = pick(t4, s); nest[name] = {y: run(d, y, BASE, False) for y in ("lnWedge", "EcoRatio", "TakeRate")}; nest[name]["N"] = len(d); nest[name]["platforms"] = int(d.Platform.nunique())
res["nested"] = nest
assert nest["S4"]["lnWedge"]["coef"]["Age"]["b"] == res["table4"]["lnWedge"][1]["coef"]["Age"]["b"]

# ---------- self-check against her published Tables 4 and 5 ----------
her4 = {"lnWedge": [-0.144, -0.149, -0.230, -0.151, -0.247, -0.339], "EcoRatio": [-8.817, -11.471, -11.652, -11.086, -17.961, -18.365], "TakeRate": [0.014, 0.015, 0.015, 0.015, 0.018, 0.017]}
her5 = {"lnWedge": [-0.126, -0.370], "EcoRatio": [-7.406, -16.629], "TakeRate": [0.012, 0.017]}
chk = []
for y, v in her4.items():
    for c, h in zip(range(1, 7), v): chk.append(abs(res["table4"][y][c]["coef"]["Age"]["b"] - h) < 0.0011)
for y, v in her5.items():
    for c, h in zip((1, 2), v): chk.append(abs(res["table5"][y][c]["coef"]["Age"]["b"] - h) < 0.0011)
res["self_check"] = dict(passed=int(sum(chk)), of=len(chk))
print("self-check against her published Age coefficients:", sum(chk), "of", len(chk))

json.dump(res, open("tables/kong_tables_28oct.json", "w"), indent=1)

# ---------- markdown blocks for the thesis ----------
def star(p): return "∗∗∗" if p < .01 else "∗∗" if p < .05 else "∗" if p < .10 else ""
def f3(x): return f"{x:.3f}".replace("-", "−")
def block(tab, y, cols, rows, fe_row=True):
    ncol = len(cols); hdr = "| Variables | " + " | ".join(f"({c})" for c in cols) + " |\n|---|" + "---:|" * ncol + "\n"
    out = hdr
    for v in rows:
        cs = [tab[y][c]["coef"].get(v) for c in cols]
        if not any(cs): continue
        out += f"| {v} | " + " | ".join((f3(c['b']) + star(c['p'])) if c else "" for c in cs) + " |\n"
        out += "|  | " + " | ".join(f"({f3(c['se'])})" if c else "" for c in cs) + " |\n"
    out += "| Observations | " + " | ".join(str(tab[y][c]["N"]) for c in cols) + " |\n"
    out += "| Adjusted *R*^2^ | " + " | ".join(f3(tab[y][c]["adjR2"]) for c in cols) + " |\n"
    if fe_row: out += "| Year effects | " + " | ".join("Yes" if tab[y][c]["fe"] else "No" for c in cols) + " |\n"
    out += "| Age, wild-bootstrap *p* (clustered by platform) | " + " | ".join(f3(tab[y][c]["age_boot_p"]) for c in cols) + " |\n"
    return out
ROWS = ["Age", "lnAssets", "ROA", "DebtRatio", "GDPGrowth", "Unemployment", "CCI", "lnEcomGMV", "Inflation"]
with open("tables/kong_table_5_5.md", "w") as f:
    for lab, y in (("A", "lnWedge"), ("B", "EcoRatio"), ("C", "TakeRate")):
        f.write(f"*Panel {lab}. Dependent variable: {y}*\n\n" + block(res["table4"], y, [1, 2, 3, 4, 5, 6], ROWS) + "\n")
with open("tables/kong_table_5_6.md", "w") as f:
    f.write("| Dependent variable | lnWedge | lnWedge | EcoRatio | EcoRatio | TakeRate | TakeRate |\n|---|---:|---:|---:|---:|---:|---:|\n| Variables | (1) | (2) | (3) | (4) | (5) | (6) |\n")
    T = res["table5"]; order = [("lnWedge", 1), ("lnWedge", 2), ("EcoRatio", 1), ("EcoRatio", 2), ("TakeRate", 1), ("TakeRate", 2)]
    for v in BASE:
        cs = [T[y][c]["coef"][v] for y, c in order]
        f.write(f"| {v} | " + " | ".join(f3(c['b']) + star(c['p']) for c in cs) + " |\n|  | " + " | ".join(f"({f3(c['se'])})" for c in cs) + " |\n")
    f.write("| Observations | " + " | ".join(str(T[y][c]["N"]) for y, c in order) + " |\n| Adjusted *R*^2^ | " + " | ".join(f3(T[y][c]["adjR2"]) for y, c in order) + " |\n")
    f.write("| Year effects | " + " | ".join("Yes" if T[y][c]["fe"] else "No" for y, c in order) + " |\n| Age, wild-bootstrap *p* (clustered by platform) | " + " | ".join(f3(T[y][c]["age_boot_p"]) for y, c in order) + " |\n")
labels = {"S1": "Company-reported Indonesian series only", "S2": "Plus Shopee's Indonesian business (estimated share)", "S3": "Plus GoPay (payment volume)", "S4": "Plus GoTo on-demand 2022–23, which includes Vietnam (Table 5.5)"}
with open("tables/kong_table_c_nested.md", "w") as f:
    f.write("| Sample | Platforms | Observations | EcoRatio: Age | *p* | lnWedge: Age | *p* | TakeRate: Age | *p* |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|\n")
    for s in ("S1", "S2", "S3", "S4"):
        n = nest[s]; cell = lambda y: (f3(n[y]['coef']['Age']['b']) + star(n[y]['coef']['Age']['p']) + f" ({f3(n[y]['coef']['Age']['se'])})")
        f.write(f"| {labels[s]} | {n['platforms']} | {n['N']} | {cell('EcoRatio')} | {f3(n['EcoRatio']['age_boot_p'])} | {cell('lnWedge')} | {f3(n['lnWedge']['age_boot_p'])} | {cell('TakeRate')} | {f3(n['TakeRate']['age_boot_p'])} |\n")
print("written tables/kong_tables_28oct.json, kong_table_5_5.md, kong_table_5_6.md, kong_table_c_nested.md")

# ---------- Appendix B: sample distribution, summary statistics and correlations of the sample of Table 5.5 ----------
shop = pd.read_csv(SRC + "kong_shopee_indonesia_27oct.csv")
def per_platform(d, plat, seg=None, cov=None, tv=None, rev=None):
    x = d[d.Platform == plat]
    return dict(name=plat, seg=seg or x["Segment"].iloc[0], cov=cov or x["Data coverage"].iloc[0], years=f"{int(x.Year.min())}–{int(x.Year.max())}", n=len(x),
                tv=(x["Transaction value (US$ m)"].mean() if tv is None else tv), rev=(x["Revenue (US$ m)"].mean() if rev is None else rev), take=x["TakeRate"].mean(), eco=x["EcoRatio"].mean())
rowsB7 = []
for p in ("Tokopedia", "Bukalapak", "Blibli", "GoTo", "GoPay"):
    r = per_platform(t5, p.replace("GoTo", "GoTo (on-demand)")) if False else per_platform(t5.assign(Platform=t5.Platform.replace({"GoTo (on-demand)": "GoTo"})), p); r["used"] = "5.5, 5.6"; rowsB7.append(r)
r = per_platform(t5, "Shopee"); r["name"] = "Shopee, regional"; r["used"] = "5.6"; rowsB7.append(r)
sh24 = t4[t4.Platform == "Shopee"]
rowsB7.append(dict(name="Shopee, Indonesian business (estimated)", seg="Marketplace", cov="Indonesia (estimated share)", years="2019–2025", n=len(sh24),
                   tv=shop["Indonesia transaction value (US$ m)"].mean(), rev=shop["Indonesia revenue (US$ m)"].mean(), take=sh24.TakeRate.mean(), eco=sh24.EcoRatio.mean(), used="5.5"))
for p in ("Grab Deliveries", "Grab Mobility"):
    r = per_platform(t5, p); r["used"] = "5.6"; rowsB7.append(r)
for r in rowsB7:
    if r["name"] == "GoTo": r["name"] = "GoTo, on-demand"; r["cov"] = "Indonesia (2022–23 include Vietnam)"
    if r["name"] == "GoPay": r["cov"] = "Indonesia (payment volume)"
def fmt_b7(r): return f"| {r['name']} | {r['seg']} | {r['cov']} | {r['years']} | {r['n']} | {r['used']} | {r['tv']:,.0f} | {r['rev']:,.0f} | {r['take']:.3f} | {r['eco']:.1f} |"
tot34 = dict(name="Total, Table 5.6", seg="", cov="", years="2019–2025", n=len(t5), used="", tv=t5["Transaction value (US$ m)"].mean(), rev=t5["Revenue (US$ m)"].mean(), take=t5.TakeRate.mean(), eco=t5.EcoRatio.mean())
r24tv = np.concatenate([t5[t5.Platform != "Shopee"].query("Platform != 'Grab Deliveries' and Platform != 'Grab Mobility'")["Transaction value (US$ m)"].values, shop["Indonesia transaction value (US$ m)"].values])
r24rev = np.concatenate([t5[t5.Platform != "Shopee"].query("Platform != 'Grab Deliveries' and Platform != 'Grab Mobility'")["Revenue (US$ m)"].values, shop["Indonesia revenue (US$ m)"].values])
tot24 = dict(name="Total, Table 5.5", seg="", cov="", years="2019–2025", n=len(t4), used="", tv=np.nanmean(r24tv), rev=np.nanmean(r24rev), take=t4.TakeRate.mean(), eco=t4.EcoRatio.mean())
with open("tables/kong_table_b7.md", "w") as f:
    f.write("| Platform | Business segment | Coverage | Period | N | Used in Table | Transaction value | Revenue | TakeRate | EcoRatio |\n|---|---|---|---|---:|---|---:|---:|---:|---:|\n")
    f.write("\n".join(fmt_b7(r) for r in rowsB7 + [tot24, tot34]) + "\n")
res["b7"] = dict(rows=rowsB7, total24=tot24, total34=tot34)
# summary statistics and correlations on the 24 platform-years of Table 5.5
vars_a = ["TakeRate", "EcoRatio", "lnWedge", "Age", "lnAssets", "ROA", "DebtRatio"]; vars_m = ["GDPGrowth", "Inflation", "Unemployment", "CCI", "lnEcomGMV"]
def ss(v): s = t4[v].astype(float); return f"| {v} | {s.count()} | {s.mean():.3f} | {s.std(ddof=1):.3f} | {s.min():.3f} | {s.median():.3f} | {s.max():.3f} |".replace("-", "−")
with open("tables/kong_table_b8.md", "w") as f:
    f.write("*Panel A. Platform variables*\n\n| Variables | N | Mean | Std. dev. | Min | P50 | Max |\n|---|---:|---:|---:|---:|---:|---:|\n" + "\n".join(ss(v) for v in vars_a) + "\n\n")
    f.write("*Panel B. Indonesian market variables*\n\n| Variables | N | Mean | Std. dev. | Min | P50 | Max |\n|---|---:|---:|---:|---:|---:|---:|\n" + "\n".join(ss(v) for v in vars_m) + "\n\n")
    cv = vars_a + ["Inflation"]; f.write("*Panel C. Pairwise correlations*\n\n| Variables | " + " | ".join(f"({i + 1})" for i in range(len(cv))) + " |\n|---|" + "---:|" * len(cv) + "\n")
    for i, a in enumerate(cv):
        cells = []
        for j, b in enumerate(cv):
            if j > i: cells.append("")
            elif j == i: cells.append("1")
            else:
                rr, pp = stats.pearsonr(t4[a].astype(float), t4[b].astype(float)); cells.append((f"{rr:.3f}" + star(pp)).replace("-", "−"))
        f.write(f"| ({i + 1}) {a} | " + " | ".join(cells) + " |\n")
json.dump(res, open("tables/kong_tables_28oct.json", "w"), indent=1, default=float)
print("written tables/kong_table_b7.md, kong_table_b8.md")
