"""EXPLORATORY (26 Oct 2026): the Indonesian-platform annual sample in the sequence of Prof. Kong's sample tables (sample by year and by platform, summary
statistics, correlations, determinants of the wedge, the ecosystem ratio and the take rate).

Sample: Tokopedia 2022-23, Bukalapak 2020-23, Blibli 2021-25 and GoTo on-demand 2024-25 (13 platform-years): the issuer-reported Indonesian series. GoTo on-demand
before 2024 includes Vietnam and Grab on-demand is regional, so both stay out (her September comment: drop a group figure from the Indonesia sample).
Where her AI-generated template differs from her email or from the standing rules, the email wins: summary statistics are N, mean, P50 and SD; macro variables are
GDP growth, inflation, household spending and the policy rate; standard errors are clustered by platform; the take rate is a dependent variable only; the number of
regressors per column is limited by 13 observations and 4 platforms, so there is no year-effects column (it would absorb the market variables).

Inputs (all committed): tables/regression_panel.csv, tables/src/indonesia_firm_financials.csv (balance-sheet and income items from the companies' statements, with
source file, page and the printed line), ../../data/bps_official/bps_ecommerce_national_indicators_2020_2023.csv, tables/yardsticks_bi_bps.csv,
../../data/asean_context/indonesia_digital_economy_data.xlsx. Founding years: Tokopedia 2009 (GoTo annual reports 2022 and 2023, milestones), Gojek 2010 (GoTo annual
report 2023), Bukalapak 2010 (annual report 2023), Blibli 2011 (prospectus 2022).
Run from this folder: python3 indonesia_determinants.py -> tables/indonesia_*.csv, tables/indonesia_determinants.json, tables/indonesia_table_*.md
"""
import itertools, json, os, sys
import numpy as np, pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
FOUNDED = {"Tokopedia": 2009, "GoTo (on-demand)": 2010, "Bukalapak": 2010, "Blibli": 2011}
FIRM = {"Tokopedia": "GoTo group", "GoTo (on-demand)": "GoTo group", "Bukalapak": "Bukalapak", "Blibli": "Blibli"}   # financials are at group level
KEEP = {("Tokopedia", 2022), ("Tokopedia", 2023), ("GoTo (on-demand)", 2024), ("GoTo (on-demand)", 2025)} | {("Bukalapak", y) for y in range(2020, 2024)} | {("Blibli", y) for y in range(2021, 2026)}

P = pd.read_csv("tables/regression_panel.csv")
P = P[[(p, y) in KEEP for p, y in zip(P.platform, P.year)]].copy().sort_values(["platform", "year"]).reset_index(drop=True)
assert len(P) == 13, len(P)
F = pd.read_csv("tables/src/indonesia_firm_financials.csv").pivot_table(index=["entity", "fiscal_year"], columns="field", values="value")
P["firm"] = P.platform.map(FIRM)
for c in ("total_assets", "total_liabilities", "net_income"): P[c] = [F.loc[(f, y), c] for f, y in zip(P.firm, P.year)]
P["ROA"] = P.net_income / P.total_assets; P["DebtRatio"] = P.total_liabilities / P.total_assets
# the filings' assets in US$ must reproduce the panel's assets_usd (World Bank average rate), to within 1 percent
chk = (P.total_assets / P.fx / P.assets_usd - 1).abs(); assert chk.max() < 0.01, chk.max()
P["lnAssets"] = np.log(P.assets_usd); P["Age"] = P.year - P.platform.map(FOUNDED); P["YearsListed"] = P.years_listed
P["TV"] = P.V_usd; P["Revenue"] = P.R_usd; P["Wedge"] = P.wedge_usd; P["lnWedge"] = np.log(P.wedge_usd)
P["TakeRate"] = P.R_usd / P.V_usd; P["EcoRatio"] = P.ecosystem_ratio; assert np.allclose(P.EcoRatio, 1 / P.TakeRate - 1, rtol=1e-6)
P["TVGrowth"] = P.g_V; P["RevGrowth"] = P.g_R; P["Divergence"] = P.g_R - P.g_V
# GoTo on-demand reports Indonesia only from 2024 (2022-23 include Vietnam), so its 2024 growth rates compare unlike scopes and are left missing
break_ = (P.platform == "GoTo (on-demand)") & (P.year == 2024); P.loc[break_, ["TVGrowth", "RevGrowth", "Divergence"]] = np.nan
P["GDPGrowth"] = P.gdp_growth; P["Inflation"] = P.inflation; P["HHGrowth"] = P.household_growth; P["PolicyRate"] = P.policy_rate
# market size: BPS count of online businesses (published), e-Conomy digital-economy GMV, Bank Indonesia e-commerce value
N = pd.read_csv("../../data/bps_official/bps_ecommerce_national_indicators_2020_2023.csv"); N = N[N.indicator == "estimated_number_of_ecommerce_businesses"]
cnt = {int(y): float(v) for y, v in zip(N.reference_year, N.value)}; cnt.setdefault(2020, 2361423.0)      # 2020: the published count the 2021 survey file is checked against
P["lnOnlineBiz"] = P.year.map(lambda y: np.log(cnt[y] / 1e6) if y in cnt else np.nan)
G = pd.read_excel("../../data/asean_context/indonesia_digital_economy_data.xlsx", sheet_name="Digital Economy GMV"); G = {int(y): float(v) for y, v in zip(G.Year, G.GMV_USD_billion) if int(y) <= 2024}
P["lnDigitalGMV"] = P.year.map(lambda y: np.log(G[y]) if y in G else np.nan)
BI = pd.read_csv("tables/yardsticks_bi_bps.csv", index_col=0)["BI"].to_dict(); P["BIEcom"] = P.year.map(lambda y: BI.get(y, np.nan))
P.to_csv("tables/indonesia_panel.csv", index=False)
res = {"n": int(len(P)), "platforms": int(P.platform.nunique()), "counts_used": cnt, "digital_gmv_used": G}

# ------------------------------------------------------------ Figure 1 and Table 1 (sample by year and by platform)
by_year = P.groupby("year").agg(N=("TV", "size"), TV_bn=("TV", lambda s: s.sum() / 1000), R_bn=("Revenue", lambda s: s.sum() / 1000))
by_year["agg_take_rate"] = by_year.R_bn / by_year.TV_bn; by_year.to_csv("tables/indonesia_sample_by_year.csv")
t1 = P.groupby("platform").agg(segment=("type", "first"), first=("year", "min"), last=("year", "max"), N=("TV", "size"), TV=("TV", "mean"), Revenue=("Revenue", "mean"), TakeRate=("TakeRate", "mean"), EcoRatio=("EcoRatio", "mean"))
t1.to_csv("tables/indonesia_table1_sample_by_platform.csv")

# ------------------------------------------------------------ Table 2: summary statistics (N, mean, P50, SD, as in her email)
A = [("TakeRate", "TakeRate", 3), ("EcoRatio", "EcoRatio", 2), ("Wedge", "Wedge, US$ million", 0), ("TV", "Transaction value, US$ million", 0), ("TVGrowth", "TVGrowth", 3), ("RevGrowth", "RevGrowth", 3), ("Divergence", "Divergence", 3),
     ("Age", "Age, years since founding", 1), ("YearsListed", "YearsListed", 1), ("lnAssets", "lnAssets", 2), ("ROA", "ROA", 3), ("DebtRatio", "DebtRatio", 3)]
B = [("GDPGrowth", "GDPGrowth, percent", 2), ("Inflation", "Inflation, percent", 2), ("HHGrowth", "HouseholdGrowth, percent", 2), ("PolicyRate", "PolicyRate, percent", 2), ("lnOnlineBiz", "lnOnlineBiz", 3), ("lnDigitalGMV", "lnDigitalGMV", 3), ("BIEcom", "Bank Indonesia e-commerce value, Rp trillion", 1)]
def summ(rows):
    out = []
    for v, lab, d in rows:
        s = P[v].dropna(); out.append({"Variable": lab, "N": int(len(s)), "Mean": round(s.mean(), d), "P50": round(s.median(), d), "SD": round(s.std(), d)})
    return pd.DataFrame(out)
SA, SB = summ(A), summ(B); SA.to_csv("tables/indonesia_table2_panelA.csv", index=False); SB.to_csv("tables/indonesia_table2_panelB.csv", index=False)

# ------------------------------------------------------------ Table 3: pairwise correlations (lower triangle, stars)
CV = [("TVGrowth", "TVGrowth"), ("RevGrowth", "RevGrowth"), ("TakeRate", "TakeRate"), ("EcoRatio", "EcoRatio"), ("lnWedge", "lnWedge"), ("Age", "Age"), ("lnAssets", "lnAssets"), ("ROA", "ROA"), ("DebtRatio", "DebtRatio"), ("GDPGrowth", "GDPGrowth")]
k = len(CV); C = np.full((k, k), np.nan); PV = np.full((k, k), np.nan); NN = np.zeros((k, k), int)
for i in range(k):
    for j in range(i + 1):
        d = P[[CV[i][0], CV[j][0]]].dropna(); NN[i, j] = len(d)
        if i == j: C[i, j] = 1; continue
        r, p = stats.pearsonr(d.iloc[:, 0], d.iloc[:, 1]); C[i, j], PV[i, j] = r, p
star = lambda p: "∗∗∗" if p < .01 else ("∗∗" if p < .05 else ("∗" if p < .10 else ""))
res["corr_min_n"] = int(NN[np.tril_indices(k)].min())

# ------------------------------------------------------------ Table 4: OLS, clustered by platform (CR1, t with G-1 df), exact wild-cluster bootstrap p for Age
def ols(y, X, g):
    n, kk = X.shape; XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b
    labs, inv = np.unique(g, return_inverse=True); Gc = len(labs); meat = np.zeros((kk, kk))
    for gi in range(Gc):
        s = X[inv == gi].T @ e[inv == gi]; meat += np.outer(s, s)
    c = Gc / (Gc - 1) * (n - 1) / (n - kk); V = c * XtXi @ meat @ XtXi
    se = np.sqrt(np.diag(V)); t = b / se; p = 2 * stats.t.sf(np.abs(t), Gc - 1)
    return b, se, t, p, e, Gc, 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
def exact_wild_p(y, X, g, j):
    """every assignment of the six Webb weights to the platforms (6^G of them), null imposed: the exact wild cluster bootstrap p-value."""
    b, se, t, p, e, Gc, r2 = ols(y, X, g); t_obs = t[j]; Xr = np.delete(X, j, axis=1); br = np.linalg.lstsq(Xr, y, rcond=None)[0]; er = y - Xr @ br; fr = Xr @ br
    labs, inv = np.unique(g, return_inverse=True); cnt = tot = 0
    for w in itertools.product(WEBB, repeat=Gc):
        bb, ss, tt, *_ = ols(fr + np.array(w)[inv] * er, X, g); tot += 1; cnt += abs(tt[j]) >= abs(t_obs) - 1e-12
    return cnt / tot
SPEC = [("(1)", ["Age"]), ("(2)", ["Age", "lnAssets", "ROA", "DebtRatio"]), ("(3)", ["Age", "GDPGrowth"]), ("(4)", ["Age", "PolicyRate"]), ("(5)", ["Age", "lnOnlineBiz"]), ("(6)", ["Age", "lnDigitalGMV"])]
DEPS = [("lnWedge", "Panel A. Dependent variable: lnWedge"), ("EcoRatio", "Panel B. Dependent variable: EcoRatio"), ("TakeRate", "Panel C. Dependent variable: TakeRate")]
out4 = {}
for dep, _ in DEPS:
    out4[dep] = []
    for lab, cols in SPEC:
        d = P.dropna(subset=[dep] + cols); X = np.column_stack([np.ones(len(d))] + [d[c].values for c in cols]); y = d[dep].values; g = d.platform.values
        b, se, t, p, e, Gc, r2 = ols(y, X, g)
        out4[dep].append({"col": lab, "n": int(len(d)), "clusters": int(Gc), "r2": float(r2), "coef": {n: {"b": float(bb), "se": float(s), "p": float(pp)} for n, bb, s, pp in zip(["const"] + cols, b, se, p)}, "age_p_wild_exact": float(exact_wild_p(y, X, g, 1))})
res["ols"] = out4
json.dump(res, open("tables/indonesia_determinants.json", "w"), indent=1, default=float)

# ------------------------------------------------------------ markdown for the thesis (one file per table block)
def fmt(x, d): return f"{x:,.{d}f}".replace("-", "−")
def summ_md(S, rows): return "| Variable | N | Mean | P50 | SD |\n|---|---:|---:|---:|---:|\n" + "\n".join(f"| {r.Variable} | {r.N} | {fmt(r.Mean, d)} | {fmt(r.P50, d)} | {fmt(r.SD, d)} |" for r, (_, _, d) in zip(S.itertuples(), rows)) + "\n"
open("tables/indonesia_table_summaryA.md", "w").write(summ_md(SA, A)); open("tables/indonesia_table_summaryB.md", "w").write(summ_md(SB, B))
hdr = "| Variables | " + " | ".join(f"({i + 1})" for i in range(k)) + " |\n|---|" + "---:|" * k
rows = []
for i in range(k):
    cells = [("1" if i == j else f"{C[i, j]:.3f}".replace("-", "−") + star(PV[i, j])) if j <= i else "" for j in range(k)]
    rows.append(f"| ({i + 1}) {CV[i][1]} | " + " | ".join(cells) + " |")
open("tables/indonesia_table_corr.md", "w").write(hdr + "\n" + "\n".join(rows) + "\n")
t1m = "| Platform | Business segment | Period | N | Transaction value | Revenue | TakeRate | EcoRatio |\n|---|---|---|---:|---:|---:|---:|---:|\n" + "\n".join(
    f"| {name} | {r.segment} | {r['first']}–{r['last']} | {r.N} | {fmt(r.TV, 0)} | {fmt(r.Revenue, 0)} | {r.TakeRate:.3f} | {fmt(r.EcoRatio, 1)} |" for name, r in t1.iterrows()) + \
    f"\n| Total | | 2020–2025 | {len(P)} | {fmt(P.TV.mean(), 0)} | {fmt(P.Revenue.mean(), 0)} | {P.TakeRate.mean():.3f} | {fmt(P.EcoRatio.mean(), 1)} |\n"
open("tables/indonesia_table_sample.md", "w").write(t1m)
order = ["Age", "lnAssets", "ROA", "DebtRatio", "GDPGrowth", "PolicyRate", "lnOnlineBiz", "lnDigitalGMV"]
lines = []
for dep, title in DEPS:
    lines.append(f"*{title}*\n\n| Variables | (1) | (2) | (3) | (4) | (5) | (6) |\n|---|---:|---:|---:|---:|---:|---:|")
    for v in order:
        cb, cs = [], []
        for m in out4[dep]:
            c = m["coef"].get(v); d = 3 if dep != "EcoRatio" else 2
            cb.append("" if c is None else fmt(c["b"], d) + star(c["p"])); cs.append("" if c is None else "(" + fmt(c["se"], d) + ")")
        lines.append(f"| {v} | " + " | ".join(cb) + " |\n|  | " + " | ".join(cs) + " |")
    lines.append("| Observations | " + " | ".join(str(m["n"]) for m in out4[dep]) + " |\n| *R*^2^ | " + " | ".join(f"{m['r2']:.3f}" for m in out4[dep]) + " |\n| Wild-bootstrap *p*, Age | " + " | ".join(f"{m['age_p_wild_exact']:.2f}" for m in out4[dep]) + " |\n")
open("tables/indonesia_table_determinants.md", "w").write("\n".join(lines))
print(json.dumps({"n": res["n"], "corr_min_n": res["corr_min_n"]}), "\nwritten: tables/indonesia_panel.csv, indonesia_sample_by_year.csv, indonesia_table*.csv, indonesia_table_*.md, indonesia_determinants.json")
