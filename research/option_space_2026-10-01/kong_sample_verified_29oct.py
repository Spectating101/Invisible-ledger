"""Prof. Kong's Indonesian sample rebuilt from the primary filings (29 Oct 2026), and her Table 4 specification re-estimated.

Why: her 27 Oct email says her AI-collected tables "might be sufficient for your main results" only "if the data are correct".
Every input was traced (Codex trace groups A-F, re-checked by Claude); this script uses the issuer value wherever one exists
and labels every row by what it is. Changes against her workbook, each for a stated reason:
  1. ROA uses one definition, total net income (loss) for the year / total assets, as Appendix A defines it. Her workbook mixed
     loss attributable to owners of the parent (GoTo, Bukalapak 2023) with total loss (Bukalapak 2020-22).
  2. GoTo on-demand net revenue 2022 and 2023: the reported third-party segment revenue (GoTo annual report 2023, note 29),
     not the derived values in her workbook.
  3. Exchange rates: World Bank official rate, annual average (PA.NUS.FCRF) for every year, one public source
     (her FRED series differs by less than 0.1 percent).
  4. Sample, as decided by the researcher on 29 Oct: her 7 Sep rule (drop GoTo where it is not Indonesia-only) removes GoTo
     on-demand 2022 and 2023, which include Vietnam -> main sample of 22. Checks: her 24 rows as she sent them, the 24 rebuilt
     rows, and the rows that are company-reported (no allocation estimate).
Unchanged: transaction value and revenue of Tokopedia, Bukalapak, Blibli, GoTo 2024-25, GoPay and Sea; Sea and group balance
sheets; founding years; the market variables (GDP growth, December inflation, August unemployment, December consumer
confidence, e-Conomy GMV), each checked against the World Bank, BPS and Bank Indonesia releases.
Labels: "reported" = company figure for an Indonesian business; "segment" = company segment aligned with Indonesia but not a
country disclosure (Bukalapak group, Blibli 3P incl. tiket.com, GoPay fintech incl. lending revenue);
"estimated" = Shopee Indonesia, regional Sea figures times an estimated Indonesian share (2019 share = 2020; 2021 interpolated).
Run: python3 kong_sample_verified_29oct.py -> tables/src/kong_table4_verified_29oct.csv, tables/kong_sample_verified_29oct.json"""
import itertools, json, os
import numpy as np, pandas as pd
from scipy import stats
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = "tables/src/"
DOCS = "sources/core_public_documents/"

# World Bank official exchange rate, IDR per US$, annual average (sources/kong_sample_trace/wb_IDN_PA.NUS.FCRF.json)
wb = json.load(open("../../sources/kong_sample_trace/wb_IDN_PA.NUS.FCRF.json"))[1]
FX = {int(x["date"]): x["value"] for x in wb}

# platform, year, TV, revenue (IDR bn, or US$ m for Shopee), label, source of TV and revenue
P = [
 ("Tokopedia", 2022, 273146.166, 4030.919, "reported", "GoTo AR 2023 PDF p.144 (GTV); note 29 third-party segment revenue"),
 ("Tokopedia", 2023, 248836.156, 6175.190, "reported", "GoTo AR 2023 PDF p.144 (GTV); note 29 third-party segment revenue"),
 ("Bukalapak", 2020, 85081.843, 1351.664, "segment", "TPV: IPO prospectus as reported (Katadata 2021); revenue: Bukalapak AR 2021 comparatives"),
 ("Bukalapak", 2021, 122618.794, 1869.122, "segment", "Bukalapak AR 2021 PDF p.8 (TPV Rp122.6tn); financial highlights"),
 ("Bukalapak", 2022, 153738.958, 3618.366, "segment", "Bukalapak AR 2022 PDF p.35; financial highlights"),
 ("Bukalapak", 2023, 164380.065, 4438.269, "segment", "TPV: FY2023 results as reported (Rp164.38tn); revenue: Bukalapak AR 2023"),
 ("Blibli", 2021, 15746, 122, "segment", "Blibli FY2022 release p.2"),
 ("Blibli", 2022, 37050, 199, "segment", "Blibli FY2022 release p.2"),
 ("Blibli", 2023, 49912, 1125, "segment", "Blibli FY2024 release p.2"),
 ("Blibli", 2024, 54210, 1384, "segment", "Blibli FY2025 release p.2"),
 ("Blibli", 2025, 53187, 1551, "segment", "Blibli FY2025 release p.2"),
 ("GoTo (on-demand)", 2022, 59655.819, 5867.724, "includes Vietnam", "GoTo AR 2023 PDF p.144 (GTV, aligned 2022); note 29 PDF p.476 (revenue)"),
 ("GoTo (on-demand)", 2023, 54336.138, 5769.999, "includes Vietnam", "GoTo AR 2023 PDF p.144 (GTV); note 29 PDF p.475 (revenue)"),
 ("GoTo (on-demand)", 2024, 61873.0, 10880.0, "reported", "GoTo FY2025 release (excl. Vietnam)"),
 ("GoTo (on-demand)", 2025, 66534.265, 12596.143, "reported", "GoTo FY2025 release; AR 2025"),
 ("GoPay", 2024, 494590.217, 3557.143, "segment", "GoTo FY2025 release, financial technology (revenue incl. lending)"),
 ("GoPay", 2025, 659608.185, 5780.606, "segment", "GoTo FY2025 release, financial technology (revenue incl. lending)"),
]
FOUNDED = {"Tokopedia": 2009, "Bukalapak": 2010, "Blibli": 2011, "GoTo (on-demand)": 2010, "GoPay": 2016, "Shopee": 2015}

# group balance sheet and total net income (loss) for the year: (assets, liabilities, net income, unit, source)
G = {
 ("GoTo", 2022): (139216570, 16493226, -40408492, "IDR m", "GoTo AR 2022 PDF pp.18-20"),
 ("GoTo", 2023): (54097256, 18377256, -90518726, "IDR m", "GoTo AR 2023 PDF pp.18-20"),
 ("GoTo", 2024): (43207884, 12804083, -5464855, "IDR m", "GoTo AR 2025 PDF pp.19-21"),
 ("GoTo", 2025): (45757642, 17045985, -1501685, "IDR m", "GoTo AR 2025 PDF pp.19-21"),
 ("Bukalapak", 2020): (2593657, 985822, -1349042, "IDR m", "Bukalapak AR 2021 comparatives"),
 ("Bukalapak", 2021): (26615550, 3119931, -1675744, "IDR m", "Bukalapak AR 2021"),
 ("Bukalapak", 2022): (27406405, 907921, 1977594, "IDR m", "Bukalapak AR 2022"),
 ("Bukalapak", 2023): (26124777, 792029, -1377544, "IDR m", "Bukalapak AR 2023 PDF p.11"),
 ("Blibli", 2021): (18389454, 8304395, -3356939, "IDR m", "Blibli prospectus PDF pp.388-391"),
 ("Blibli", 2022): (14077000, 3595000, -5536305, "IDR m", "Blibli FY2022 release p.4; audited loss for the year (statements quoted in indonesia_firm_financials.csv)"),
 ("Blibli", 2023): (12841000, 4999000, -3681262, "IDR m", "Blibli FY2024 release p.4; audited loss for the year (quoted; Rp3.68tn also reported by Fortune IDN)"),
 ("Blibli", 2024): (16163000, 6348000, -2530715, "IDR m", "Blibli FY2024 release p.4; audited loss for the year (quoted; Rp2.53tn also reported by Bisnis.com)"),
 ("Blibli", 2025): (17801000, 8346000, -2301882, "IDR m", "Blibli FY2025 release p.4; audited loss for the year (quoted)"),
 ("Sea", 2019): (5224169, 4051517, -1457722, "US$ k", "Sea 20-F FY2019"), ("Sea", 2020): (10455671, 7035432, -1624157, "US$ k", "Sea 20-F FY2020"),
 ("Sea", 2021): (18756025, 11331616, -2043030, "US$ k", "Sea 20-F FY2021"), ("Sea", 2022): (17002796, 11191972, -1657772, "US$ k", "Sea 20-F FY2022"),
 ("Sea", 2023): (18883232, 12185647, 162682, "US$ k", "Sea 20-F FY2023"), ("Sea", 2024): (22625469, 14147893, 447827, "US$ k", "Sea 20-F FY2025"),
 ("Sea", 2025): (29370979, 16722651, 1610894, "US$ k", "Sea 20-F FY2025"),
}
GROUP = {"Tokopedia": "GoTo", "GoTo (on-demand)": "GoTo", "GoPay": "GoTo", "Bukalapak": "Bukalapak", "Blibli": "Blibli", "Shopee": "Sea"}

mk = pd.read_csv(SRC + "kong_market_variables_27oct.csv").dropna(subset=["Year"])
mk = mk[pd.to_numeric(mk["Year"], errors="coerce").notna()].astype({"Year": int}).set_index("Year")
shop = pd.read_csv(SRC + "kong_shopee_indonesia_27oct.csv"); shop = shop[pd.to_numeric(shop["Year"], errors="coerce").notna() & (shop["Platform"] == "Shopee")]


def group_vars(plat, year):
    a, l, ni, unit, src = G[(GROUP[plat], year)]
    a_usd = a / FX[year] if unit == "IDR m" else a / 1000.0
    return np.log(a_usd), ni / a, l / a, src


rows = []
for plat, yr, tv, rev, lab, src in P:
    tv_u, rev_u = tv * 1000 / FX[yr], rev * 1000 / FX[yr]
    lnA, roa, dr, gsrc = group_vars(plat, yr)
    rows.append(dict(Platform=plat, Year=yr, TV=tv_u, Revenue=rev_u, Label=lab, Source=src, FinSource=gsrc,
                     lnAssets=lnA, ROA=roa, DebtRatio=dr))
for _, s in shop.iterrows():
    yr = int(s["Year"])
    tv_u = float(s["Indonesia transaction value (US$ m)"]); rev_u = float(s["Indonesia revenue (US$ m)"])
    lnA, roa, dr, gsrc = group_vars("Shopee", yr)
    basis = str(s["Share basis"])
    rows.append(dict(Platform="Shopee", Year=yr, TV=tv_u, Revenue=rev_u, Label="estimated",
                     Source=f"Sea 20-F e-commerce GMV and segment revenue x Indonesian share ({basis})", FinSource=gsrc,
                     lnAssets=lnA, ROA=roa, DebtRatio=dr))
d = pd.DataFrame(rows)
d["TakeRate"] = d.Revenue / d.TV; d["EcoRatio"] = 1 / d.TakeRate - 1; d["lnWedge"] = np.log(d.TV - d.Revenue)
d["Age"] = d.Year - d.Platform.map(FOUNDED)
for v in ["GDPGrowth", "Inflation", "Unemployment", "CCI", "lnEcomGMV"]: d[v] = d.Year.map(mk[v].astype(float))
d["Main22"] = (d.Label != "includes Vietnam").astype(int)
d["Reported"] = d.Label.isin(["reported", "segment"]).astype(int) & d.Main22
d = d.sort_values(["Platform", "Year"]).reset_index(drop=True)
d.to_csv(SRC + "kong_table4_verified_29oct.csv", index=False)

# ---------- comparison with her workbook values ----------
her = pd.read_csv(SRC + "kong_table4_sample_27oct.csv")
cmp = d.merge(her, on=["Platform", "Year"], suffixes=("", "_her"))
diffs = {}
for v in ["lnWedge", "EcoRatio", "TakeRate", "Age", "lnAssets", "ROA", "DebtRatio"]:
    rel = (cmp[v] - cmp[v + "_her"]) / cmp[v + "_her"].abs()
    big = cmp.loc[rel.abs() > 0.005, ["Platform", "Year", v, v + "_her"]]
    diffs[v] = [dict(platform=r["Platform"], year=int(r["Year"]), rebuilt=float(r[v]), hers=float(r[v + "_her"])) for _, r in big.iterrows()]

# ---------- her specification on each sample (same estimator as kong_tables_28oct.py) ----------
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
BASE = ["Age", "lnAssets", "ROA", "DebtRatio"]


def wild_p(y, X, g, j, B=9999, seed=20261028):
    n, k = X.shape; XtXi = np.linalg.pinv(X.T @ X); proj = XtXi @ X.T
    labs, inv = np.unique(g, return_inverse=True); G_ = len(labs); c = G_ / (G_ - 1) * (n - 1) / (n - k)
    z = XtXi[j, :] @ X.T
    def tstats(Y):
        Bm = Y @ proj.T; E = Y - Bm @ X.T
        U = np.stack([(E[:, inv == gi] * z[inv == gi]).sum(1) for gi in range(G_)], axis=1)
        return Bm[:, j] / np.sqrt(c * (U ** 2).sum(1))
    t_obs = tstats(y[None, :])[0]
    Xr = np.delete(X, j, axis=1); br = np.linalg.lstsq(Xr, y, rcond=None)[0]; er = y - Xr @ br; fr = Xr @ br
    W = np.array(list(itertools.product(WEBB, repeat=G_))) if G_ <= 6 else np.random.default_rng(seed).choice(WEBB, size=(B, G_))
    ts = tstats(fr[None, :] + W[:, inv] * er[None, :])
    return float(np.mean(np.abs(ts) >= abs(t_obs) - 1e-12)), G_


def run(df, y, regs, fe=False):
    X = df[regs].astype(float).copy()
    if fe: X = pd.concat([X, pd.get_dummies(df["Year"].astype(int), prefix="y", drop_first=True).astype(float)], axis=1)
    X.insert(0, "const", 1.0); Xv = X.values; yy = df[y].astype(float).values
    n, k = Xv.shape; XtXi = np.linalg.pinv(Xv.T @ Xv); b = XtXi @ Xv.T @ yy; e = yy - Xv @ b
    meat = (Xv * e[:, None]).T @ (Xv * e[:, None]); V = n / (n - k) * XtXi @ meat @ XtXi; se = np.sqrt(np.diag(V))
    p = 2 * stats.norm.sf(np.abs(b / se))
    r2a = 1 - (e @ e / (n - k)) / (np.sum((yy - yy.mean()) ** 2) / (n - 1))
    pb, Gc = wild_p(yy, Xv, df["Platform"].values, list(X.columns).index("Age"))
    return dict(N=int(n), adjR2=float(r2a), clusters=Gc, age_boot_p=pb,
                coef={c_: dict(b=float(b[i]), se=float(se[i]), p=float(p[i])) for i, c_ in enumerate(X.columns) if c_ != "const" and not c_.startswith("y_")})


COLS = {1: (BASE, False), 2: (BASE + ["GDPGrowth", "Inflation"], False), 3: (BASE + ["Unemployment", "Inflation"], False),
        4: (BASE + ["CCI", "Inflation"], False), 5: (BASE + ["lnEcomGMV", "Inflation"], False), 6: (BASE, True)}
samples = {"main22": d[d.Main22 == 1], "rebuilt24": d, "hers24": her, "reported": d[d.Reported == 1],
           "main22_without_gopay": d[(d.Main22 == 1) & (d.Platform != "GoPay")]}   # 29 Oct: GoPay is payment volume with lending-inclusive revenue, not a marketplace commission
res = dict(fx="World Bank PA.NUS.FCRF", n={k: int(len(v)) for k, v in samples.items()}, diffs_vs_her=diffs, tables={})
for name, df in samples.items():
    cols = COLS if name == "main22" else {1: COLS[1]}
    res["tables"][name] = {y: {c: run(df.reset_index(drop=True), y, r, fe) for c, (r, fe) in cols.items()} for y in ("lnWedge", "EcoRatio", "TakeRate")}
json.dump(res, open("tables/kong_sample_verified_29oct.json", "w"), indent=1)

# ---------- print the comparison that matters ----------
print("N:", res["n"])
for v, lst in diffs.items():
    if lst: print(f"{v}: {len(lst)} rows differ >0.5% from her values:", [(x['platform'], x['year'], round(x['hers'], 4), round(x['rebuilt'], 4)) for x in lst])
print("\nColumn (1), coefficient (robust SE) [wild-bootstrap p for Age]:")
for y in ("lnWedge", "EcoRatio", "TakeRate"):
    for name in samples:
        t = res["tables"][name][y][1]
        cs = "  ".join(f"{k} {t['coef'][k]['b']:.3f}({t['coef'][k]['se']:.3f})" for k in BASE)
        print(f"{y:9} {name:9} N={t['N']:2} {cs}  adjR2={t['adjR2']:.3f}  bootp(Age)={t['age_boot_p']:.3f} G={t['clusters']}")

# ---------- markdown tables for the thesis (her form: three decimals, robust SE in parentheses, stars from the normal approximation) ----------
def star(p): return "∗∗∗" if p < .01 else "∗∗" if p < .05 else "∗" if p < .10 else ""
def f3(x): return f"{x:.3f}".replace("-", "−")
ROWS = ["Age", "lnAssets", "ROA", "DebtRatio", "GDPGrowth", "Unemployment", "CCI", "lnEcomGMV", "Inflation"]
def block(tab, y, cols):
    out = "| Variables | " + " | ".join(f"({c})" for c in cols) + " |\n|---|" + "---:|" * len(cols) + "\n"
    for v in ROWS:
        cs = [tab[y][c]["coef"].get(v) for c in cols]
        if not any(cs): continue
        out += f"| {v} | " + " | ".join((f3(c['b']) + star(c['p'])) if c else "" for c in cs) + " |\n"
        out += "|  | " + " | ".join(f"({f3(c['se'])})" if c else "" for c in cs) + " |\n"
    out += "| Observations | " + " | ".join(str(tab[y][c]["N"]) for c in cols) + " |\n"
    out += "| Adjusted *R*^2^ | " + " | ".join(f3(tab[y][c]["adjR2"]) for c in cols) + " |\n"
    out += "| Year FE | " + " | ".join("Yes" if c == 6 else "No" for c in cols) + " |\n"
    out += "| Age, wild-bootstrap *p* (clustered by platform) | " + " | ".join(f3(tab[y][c]["age_boot_p"]) for c in cols) + " |\n"
    return out
M = res["tables"]["main22"]
with open("tables/kong_table_5_5_v2.md", "w") as f:
    for lab, y in (("A", "lnWedge"), ("B", "EcoRatio"), ("C", "TakeRate")):
        f.write(f"*Panel {lab}. Dependent variable: {y}*\n\n" + block(M, y, [1, 2, 3, 4, 5, 6]) + "\n")
# robustness: column (1) of Table 5.5 on four samples; the Southeast Asian sample is her Table 5 as she sent it
t5r = json.load(open("tables/kong_tables_28oct.json"))["table5"]
S = [("main22", "Main sample"), ("hers24", "24 rows, as first collected"), ("reported", "Company-reported rows"), ("sea34", "Southeast Asian sample")]
with open("tables/kong_table_5_6_v2.md", "w") as f:
    for lab, y in (("A", "lnWedge"), ("B", "EcoRatio"), ("C", "TakeRate")):
        get = lambda s: (t5r[y]["1"] if s == "sea34" else res["tables"][s][y][1])
        f.write(f"*Panel {lab}. Dependent variable: {y}*\n\n| Variables | " + " | ".join(f"({i + 1})" for i in range(4)) + " |\n|---|" + "---:|" * 4 + "\n")
        for v in BASE:
            cs = [get(s)["coef"][v] for s, _ in S]
            f.write(f"| {v} | " + " | ".join(f3(c['b']) + star(c['p']) for c in cs) + " |\n|  | " + " | ".join(f"({f3(c['se'])})" for c in cs) + " |\n")
        f.write("| Sample | " + " | ".join(n for _, n in S) + " |\n")
        f.write("| Observations | " + " | ".join(str(get(s)["N"]) for s, _ in S) + " |\n| Adjusted *R*^2^ | " + " | ".join(f3(get(s)["adjR2"]) for s, _ in S) + " |\n")
        f.write("| Age, wild-bootstrap *p* (clustered by platform) | " + " | ".join(f3(get(s)["age_boot_p"]) for s, _ in S) + " |\n\n")
# the main sample: distribution, summary statistics, correlations (two tables, as in her 26-27 Oct example)
m22 = d[d.Main22 == 1]
lab = {"reported": "Company-reported", "segment": "Company segment", "estimated": "Estimated"}
with open("tables/kong_table_sample_v2.md", "w") as f:
    f.write("| Platform | Years | N | Data | Transaction value (US$ million) | Revenue (US$ million) | TakeRate | EcoRatio |\n|---|---|---:|---|---:|---:|---:|---:|\n")
    for p, x in m22.groupby("Platform", sort=False):
        f.write(f"| {p} | {x.Year.min()}–{x.Year.max()} | {len(x)} | {lab[x.Label.iloc[0]]} | {x.TV.mean():,.0f} | {x.Revenue.mean():,.0f} | {x.TakeRate.mean():.3f} | {x.EcoRatio.mean():.1f} |\n")
    f.write(f"| Total | 2019–2025 | {len(m22)} | | {m22.TV.mean():,.0f} | {m22.Revenue.mean():,.0f} | {m22.TakeRate.mean():.3f} | {m22.EcoRatio.mean():.1f} |\n")
VA = ["TakeRate", "EcoRatio", "lnWedge", "Age", "lnAssets", "ROA", "DebtRatio"]; VM = ["GDPGrowth", "Inflation", "Unemployment", "CCI", "lnEcomGMV"]
def ss(v):
    s = m22[v].astype(float); nm = {"TV": "TransValue"}.get(v, v)
    if v in ("TV", "Revenue"): return f"| {nm} | {s.count()} | {s.mean():,.0f} | {s.std(ddof=1):,.0f} | {s.min():,.0f} | {s.median():,.0f} | {s.max():,.0f} |"   # US$ million, whole numbers
    return f"| {nm} | {s.count()} | {s.mean():.3f} | {s.std(ddof=1):.3f} | {s.min():.3f} | {s.median():.3f} | {s.max():.3f} |".replace("-", "−")
with open("tables/kong_table_b6_main22_v2.md", "w") as f:
    f.write("*Panel A. Platform variables*\n\n| Variables | N | Mean | Std. dev. | Min | P50 | Max |\n|---|---:|---:|---:|---:|---:|---:|\n" + "\n".join(ss(v) for v in ["TV", "Revenue"] + VA) + "\n\n")
    f.write("*Panel B. Indonesian market variables*\n\n| Variables | N | Mean | Std. dev. | Min | P50 | Max |\n|---|---:|---:|---:|---:|---:|---:|\n" + "\n".join(ss(v) for v in VM) + "\n")
with open("tables/kong_table_b7_main22_v2.md", "w") as f:
    cv = VA + ["Inflation"]; f.write("| Variables | " + " | ".join(f"({i + 1})" for i in range(len(cv))) + " |\n|---|" + "---:|" * len(cv) + "\n")
    for i, a in enumerate(cv):
        cells = []
        for j, b in enumerate(cv):
            if j > i: cells.append("")
            elif j == i: cells.append("1")
            else:
                rr, pp = stats.pearsonr(m22[a].astype(float), m22[b].astype(float)); cells.append((f"{rr:.3f}" + star(pp)).replace("-", "−"))
        f.write(f"| ({i + 1}) {a} | " + " | ".join(cells) + " |\n")
# magnitudes for the interpretation (one standard deviation, share of the mean), main sample, column (1)
mag = {}
for y in ("lnWedge", "EcoRatio", "TakeRate"):
    for v in BASE:
        b = M[y][1]["coef"][v]["b"]; sd = m22[v].std(ddof=1); mean_y = m22[y].mean()
        mag[f"{y}~{v}"] = dict(b=b, sd_x=float(sd), effect_1sd=float(b * sd), mean_y=float(mean_y), share_of_mean=float(b * sd / mean_y) if y != "lnWedge" else None)
res["magnitudes_main22"] = mag
json.dump(res, open("tables/kong_sample_verified_29oct.json", "w"), indent=1)
print("written tables/kong_table_5_5_v2.md, kong_table_5_6_v2.md, kong_table_sample_v2.md, kong_table_b6_main22_v2.md, kong_table_b7_main22_v2.md")
for k, m in mag.items(): print(k, {a: round(b, 4) if isinstance(b, float) else b for a, b in m.items()})
