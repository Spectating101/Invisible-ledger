"""H1 slope gap by exact randomization inference (26 Oct 2026; exploratory, defined before it was run).
With five treated platforms the wild cluster bootstrap of Table 5.3 is unreliable (MacKinnon and Webb 2018), so the gap in the growth slope between the Indonesian and regional
platforms and the rest (equation (6), the interaction) is also tested by listing every way of labelling k of the N platforms that have a pair of consecutive years as Indonesian and
regional, and counting the labellings whose gap (foreign slope minus Indonesian slope) is at least the observed gap. One-sided, as H1 predicts a lower Indonesian slope.
Variants, all reported: (A) all platforms, k = 5; (B) marketplaces only, k = 3; (C) without Blibli, k = 4.
Inputs: tables/regression_panel.csv, tables/kong_results.json (self-check). Run: python3 h1_slope_randomization.py -> tables/h1_slope_randomization.json"""
import itertools, json
import numpy as np, pandas as pd

def wins(s, lo=.05, hi=.95):
    a, b = s.quantile([lo, hi]); return s.clip(a, b)
P = pd.read_csv("tables/regression_panel.csv"); P["gV"], P["gR"] = wins(P.g_V), wins(P.g_R)
d = P.dropna(subset=["gV", "gR"]).copy(); d["idn"] = d.indonesia_region
def sums(df):
    return df.groupby("key").apply(lambda x: pd.Series({"n": len(x), "sx": x.gV.sum(), "sy": x.gR.sum(), "sxy": (x.gV * x.gR).sum(), "sxx": (x.gV ** 2).sum()}), include_groups=False)
def slope(a): return (a[0] * a[3] - a[1] * a[2]) / (a[0] * a[4] - a[1] ** 2)
def test(df, k, label):
    S = sums(df); keys = list(S.index); I = [kk for kk in keys if df[df.key == kk].idn.iloc[0] == 1]; assert len(I) == k, (label, len(I), k)
    arr = S[["n", "sx", "sy", "sxy", "sxx"]].values; tot = arr.sum(0); a_obs = S.loc[I].values.sum(0)
    bI, bF = slope(a_obs), slope(tot - a_obs); obs = bF - bI; cnt = N = 0
    for comb in itertools.combinations(range(len(keys)), k):
        a = arr[list(comb)].sum(0); b = tot - a
        if a[0] * a[4] - a[1] ** 2 < 1e-12 or b[0] * b[4] - b[1] ** 2 < 1e-12: continue
        N += 1; cnt += (slope(b) - slope(a)) >= obs - 1e-12
    return {"label": label, "platforms": len(keys), "indonesian_platforms": k, "indonesian_slope": float(bI), "foreign_slope": float(bF), "gap": float(obs), "labellings": int(N), "p_exact_one_sided": float(cnt / N)}
out = {"A_all_platforms": test(d, 5, "all platforms"), "B_marketplaces_only": test(d[d.type == "marketplace"], 3, "marketplaces only"), "C_without_Blibli": test(d[~d.key.str.startswith("Blibli")], 4, "without Blibli")}
K = json.load(open("tables/kong_results.json"))["h1_growth"]
out["selfcheck_vs_table_5_3"] = {"foreign_slope_diff": abs(out["A_all_platforms"]["foreign_slope"] - K["foreign"]["coef"]["g_V_w"]["b"]), "indonesian_slope_diff": abs(out["A_all_platforms"]["indonesian_slope"] - K["Indonesian and regional"]["coef"]["g_V_w"]["b"])}
json.dump(out, open("tables/h1_slope_randomization.json", "w"), indent=1); print(json.dumps(out, indent=1))
