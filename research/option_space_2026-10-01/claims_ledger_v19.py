"""Claims ledger v19 (4 Nov 2026): the numbers stated about the provincial sales regression (G7; h2_province_sales_regression.py) in Section 5.5 and Appendix C.6 (Table C9).
Run: python3 claims_ledger_v19.py -> tables/claims_ledger_v19.csv"""
import json
import pandas as pd
T = "tables/"
R = json.load(open(T + "h2_province_sales_results.json")); C = R["cells"]
claims = []
add = lambda i, t, st, v, tol: claims.append((i, t, st, v, tol))
b2 = [c["M2"]["coef"]["gN"]["b"] for c in C]; p2 = [c["M2"]["coef"]["gN"]["p"] for c in C]
add("K19-1", "Lowest column (2) coefficient on CountGrowth20to22 (text: 1.3)", 1.3, min(b2), 0.01)
add("K19-2", "Highest column (2) coefficient (text: 1.6)", 1.6, max(b2), 0.01)
add("K19-3", "Readings significant at 5 percent in column (2) (text: four of six)", 4, sum(p < .05 for p in p2), 0)
add("K19-4", "Readings significant at 10 percent but not 5 percent in column (2) (text: the other two)", 2, sum(.05 <= p < .10 for p in p2), 0)
add("K19-5", "Provinces in every reading (text: 34)", 34, min(c["provinces"] for c in C), 0)
add("K19-6", "Provinces in every reading, maximum", 34, max(c["provinces"] for c in C), 0)
g = [c["M2"]["coef"]["gR"]["p"] for c in C]
add("K19-7", "Smallest p-value of SampleGrowth20to22 in column (2) (text: never significant, so above 0.10)", 0.27, min(g), 0.005)
sh = [c["share_of_gS_variance_that_is_gN"] for c in C]; sp = [c["share_that_is_sales_per_seller"] for c in C]
add("K19-8", "Lowest share of variance from CountGrowth20to22 (text: 12 percent)", 0.12, min(sh), 0.005)
add("K19-9", "Highest share of variance from CountGrowth20to22 (text: 21 percent)", 0.21, max(sh), 0.005)
add("K19-10", "Lowest share from sales per seller (text: 79 percent)", 0.79, min(sp), 0.005)
add("K19-11", "Highest share from sales per seller (text: 88 percent)", 0.88, max(sp), 0.005)
add("K19-12", "The two shares sum to one in every reading", 1.0, min(a + b for a, b in zip(sh, sp)), 1e-9)
import numpy as np
t_vs_one = [abs(c["M2"]["coef"]["gN"]["b"] - 1) / c["M2"]["coef"]["gN"]["se_hc3"] for c in C]
add("K19-13", "No column (2) slope differs from one at the 5 percent level (largest |t| against 1 is below 2; the text does not claim more than one for one)", 0.0, max(t_vs_one) if max(t_vs_one) < 2.0 else 99, 2.0)

b1 = [c["M1"]["coef"]["gN"]["b"] for c in C]; p1 = [c["M1"]["coef"]["gN"]["p"] for c in C]
b3 = [c["M3"]["coef"]["gN"]["b"] for c in C]; p3 = [c["M3"]["coef"]["gN"]["p"] for c in C]
add("K19-14", "Column (3) slopes: lowest (text: 1.30)", 1.30, min(b3), 0.005)
add("K19-15", "Column (3) slopes: highest (text: 1.61)", 1.61, max(b3), 0.005)
add("K19-16", "Column (3): readings at 5 percent (text: two)", 2, sum(p < .05 for p in p3), 0)
add("K19-17", "Column (3): readings at 10 percent but not 5 (text: three)", 3, sum(.05 <= p < .10 for p in p3), 0)
add("K19-18", "Column (3): readings not significant at 10 percent (text: one)", 1, sum(p >= .10 for p in p3), 0)
add("K19-19", "Column (1) slopes: lowest (text: 1.31)", 1.31, min(b1), 0.005)
add("K19-20", "Column (1) slopes: highest (text: 1.66)", 1.66, max(b1), 0.005)
add("K19-21", "Column (1): readings at 5 percent (text: five)", 5, sum(p < .05 for p in p1), 0)
add("K19-22", "Column (1): readings at 10 percent but not 5 (text: one)", 1, sum(.05 <= p < .10 for p in p1), 0)
add("K19-23", "Bracket total of the 2023 file over BPS's published 2022 value (text: 1.9 times)", 1.9, R["bracket_validation_mid_total_over_783tn"], 0.06)

S = pd.read_csv(T + "src/kong_table4_verified_29oct.csv"); S = S[S.Main22 == 1].copy()
LISTED = {"Tokopedia": 2022, "GoTo (on-demand)": 2022, "GoPay": 2022, "Bukalapak": 2021, "Blibli": 2022, "Shopee": 2017}   # the groups that listed in 2021 or 2022 (Sea, Shopee's parent, in 2017)
S["yl"] = (S.Year - S.Platform.map(LISTED)).clip(lower=0)
add("K19-24", "Correlation of Age (years since founding) with years since listing among the 22 Indonesian platform-years (text: -0.33)", -0.33, float(S.Age.corr(S.yl)), 0.01)
add("K19-25", "Observations in that correlation (text: 22)", 22, len(S), 0)
L = pd.DataFrame([dict(id=i, claim=t, stated=s, recomputed=v, status="PASS" if abs(s - v) <= tol else "FAIL") for i, t, s, v, tol in claims])
L.to_csv(T + "claims_ledger_v19.csv", index=False); print(L[L.status != "PASS"].to_string(index=False)); print(L.status.value_counts().to_dict())
