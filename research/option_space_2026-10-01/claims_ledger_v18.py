"""Claims ledger v18 (3 Nov 2026): the take-rate bounds stated in Section 5.1 (G2; take_rate_bounds_3nov.py) and the per-standard-deviation effects (G3; effects_per_sd_3nov.py).
NOTE 4 Nov: the columns of Table 5.4 Panel A were reordered Indonesia first; in the labels below "col (1)..(6)" of Table 5.4 are the OLD numbers (old 1,2,3,4,5,6 = new 3,2,1,6,5,4).
Run: python3 claims_ledger_v18.py -> tables/claims_ledger_v18.csv"""
import json
import numpy as np
import pandas as pd
T = "tables/"
G = json.load(open(T + "take_rate_bounds_3nov.json")); S = G["scenarios"]; I = G["inputs"]
tr = [s["take_rate"] for s in S]; wd = [s["wedge"] for s in S]
claims = []
add = lambda i, t, st, v, tol: claims.append((i, t, st, v, tol))
add("K18-1", "Lowest take rate across the eight combinations (text: 6.8 percent)", 0.068, min(tr), 0.0005)
add("K18-2", "Highest take rate across the eight combinations (text: 8.2 percent)", 0.082, max(tr), 0.0005)
add("K18-3", "Smallest wedge across the combinations (text: US$38.9 billion)", 38.9, min(wd), 0.05)
add("K18-4", "Largest wedge across the combinations (text: US$40.3 billion)", 40.3, max(wd), 0.05)
add("K18-5", "Sea 2023 marketplace revenue over e-commerce GMV (text: 10.1 percent)", 0.101, I["sea_marketplace_rate"], 0.0005)
add("K18-6", "Sea 2023 e-commerce revenue over GMV (text: 11.5 percent)", 0.115, I["sea_ecommerce_rate"], 0.0005)
add("K18-7", "Grab Indonesia transaction value at the on-demand ratio (text: US$4.6 billion)", 4.6, [s for s in S if s["grab"].startswith("on-demand")][0]["grab_gmv"], 0.05)
add("K18-8", "Grab on-demand revenue over GMV, 2023 (20-F extract)", 0.1323, I["grab_ratio_ondemand"], 0.0005)
E3 = json.load(open(T + "effects_per_sd_3nov.json"))
add("K18-9", "Table 5.6 col (1), TakeRate: one-SD Age effect in points (text: 4.3; registered as G3)", 0.043, E3["TakeRate"]["Age"]["effect"], 0.0005)
add("K18-10", "Table 5.6 col (1), TakeRate: one-SD Age effect as a share of the mean (text: about three-quarters)", 0.75, E3["TakeRate"]["Age"]["share_of_mean"], 0.01)
add("K18-11", "Table 5.6 col (1), EcoRatio: one-SD Age effect (text: 28 points lower)", -28.1, E3["EcoRatio"]["Age"]["effect"], 0.05)
add("K18-12", "Table 5.6 col (1), TakeRate: one-SD lnAssets effect in points (text: 2.8)", 0.028, E3["TakeRate"]["lnAssets"]["effect"], 0.0005)
B = json.load(open(T + "baseline_applied_3nov.json"))
bm = lambda k, s="baseline": B[k][s]
add("K18-13", "Table 5.4 col (4) with ROA and DebtRatio: interaction (text: 0.528)", -0.528, bm("t54_col4")["coef"]["idnxgV"]["b"], 0.0005)
add("K18-14", "Table 5.4 col (4): p of the interaction is between 5 and 10 percent (text: significant at the 10% level only)", 1.0, float(0.05 < bm("t54_col4")["coef"]["idnxgV"]["p"] < 0.10), 0.0)
add("K18-15", "Table 5.4 col (4), same 172 pairs without ROA and DebtRatio: interaction (text: 0.545, 5% level)", -0.545, bm("t54_col4", "same_sample")["coef"]["idnxgV"]["b"], 0.0005)
add("K18-16", "Table 5.4 col (4): pairs (text: 172)", 172, bm("t54_col4")["n"], 0)
add("K18-17", "Table 5.5 col (1): lnAssets coefficient (text: 0.936)", 0.936, bm("t55_col1")["coef"]["ln_assets_usd"]["b"], 0.0005)
add("K18-18", "Table 5.5 col (1): adjusted R2 (text: 0.849)", 0.849, bm("t55_col1")["adj_r2"], 0.0005)
add("K18-19", "Table 5.5 col (4) IndonesiaRegion on EcoRatio (text: 12.403)", 12.403, bm("t55_col4")["coef"]["idn"]["b"], 0.0005)
add("K18-20", "Table 5.5 col (5) IndonesiaRegion on EcoRatio (text: 10.701)", 10.701, bm("t55_col5")["coef"]["idn"]["b"], 0.0005)
add("K18-21", "Table 5.5 col (6) IndonesiaRegion on EcoRatio (text: 13.901)", 13.901, bm("t55_col6")["coef"]["idn"]["b"], 0.0005)
add("K18-22", "Table 5.5 cols (4)-(6): every wild-bootstrap p below 0.05 (text: stays significant in all three)", 1.0, float(all(bm(f"t55_col{i}")["wild_p"] < 0.05 for i in (4, 5, 6))), 0.0)
add("K18-23", "Table 5.5 cols (1)-(3): no IndonesiaRegion coefficient significant at 5 percent, robust or bootstrap (text)", 1.0, float(all(bm(f"t55_col{i}")["coef"]["idn"]["p"] > 0.05 and bm(f"t55_col{i}")["wild_p"] > 0.05 for i in (1, 2, 3))), 0.0)
add("K18-24", "Table 5.5 col (1): on-demand wedge discount, 1 - exp(b) (text: about 65 percent)", 0.65, 1 - np.exp(bm("t55_col1")["coef"]["T_on-demand"]["b"]), 0.005)
add("K18-25", "Table 5.5 col (1): freelance wedge discount (text: about 62 percent)", 0.62, 1 - np.exp(bm("t55_col1")["coef"]["T_freelance"]["b"]), 0.005)
add("K18-26", "Table 5.5 col (1): resale wedge discount (text: about 47 percent)", 0.47, 1 - np.exp(bm("t55_col1")["coef"]["T_resale"]["b"]), 0.005)
add("K18-27", "Table 5.5 cols (4)-(6): DebtRatio negative and significant at 1 percent (text)", 1.0, float(all(bm(f"t55_col{i}")["coef"]["debt_w"]["b"] < 0 and bm(f"t55_col{i}")["coef"]["debt_w"]["p"] < 0.01 for i in (4, 5, 6))), 0.0)
add("K18-28", "Table 5.5 cols (4)-(6): ROA not significant at 10 percent (text)", 1.0, float(all(bm(f"t55_col{i}")["coef"]["roa_w"]["p"] > 0.10 for i in (4, 5, 6))), 0.0)
add("K18-29", "Table 5.5: none of the four home-market variables significant at 10 percent in any of columns (2), (3), (5), (6) (text)", 1.0, float(all(bm(f"t55_col{i}")["coef"][v]["p"] > 0.10 for i in (2, 3, 5, 6) for v in ("gdp_growth", "inflation", "household_growth", "policy_rate"))), 0.0)
add("K18-30", "Table 5.5: observations (text: 193 and 170)", 193 + 170, bm("t55_col1")["n"] + bm("t55_col2")["n"], 0)
add("K18-31", "Table 5.5 first specification reproduces the published column (4) (self-check)", 15.214, B["t55_col4"]["first"]["coef"]["idn"]["b"], 0.0005)
G5 = json.load(open(T + "panelb_controls_4nov.json")); g5 = {r["spec"]: r for r in G5}
add("K18-32", "Panel B regression row with ROA and DebtRatio: gap in times (text: 1.594, about 1.6)", 1.594, g5["and return on assets and debt"]["gap_times"], 0.0005)
add("K18-33", "Panel B regression row with ROA and DebtRatio: 29 platforms, 5 Indonesian and regional (text)", 29, g5["and return on assets and debt"]["platforms"], 0)
add("K18-34", "Panel B regression row with ROA and DebtRatio: permutation p above 0.10, no star (text)", 1.0, float(g5["and return on assets and debt"]["p_permutation"] > 0.10), 0.0)
add("K18-35", "Panel B first-controls row reproduces Table 5.4 (2.040)", 2.040, g5["and platform type (first controls)"]["gap_times"], 0.0005)
G6 = json.load(open(T + "controls_cols23_4nov.json")); c5 = G6["col2_foreign_controls"]; c6 = G6["col3_indonesian_regional_controls"]
add("K18-36", "Table 5.4 col (5), foreign with controls: slope (text/table 0.953)", 0.953, c5["coef"]["gV"]["b"], 0.0005)
add("K18-37", "Table 5.4 col (5): pairs (157)", 157, c5["n"], 0)
add("K18-38", "Table 5.4 col (5): slope of 1 not rejected at 10 percent (text)", 1.0, float(c5["slope1_p_hc1"] > 0.10), 0.0)
add("K18-39", "Table 5.4 col (6), Indonesian and regional with controls: slope (0.290)", 0.290, c6["coef"]["gV"]["b"], 0.0005)
add("K18-40", "Table 5.4 col (6): 15 pairs, 7 parameters, full rank", 7, c6["rank"], 0)
add("K18-41", "Table 5.4 col (6): wild-bootstrap p of slope 1 (table 0.383)", 0.383, c6["slope1_p_wild_webb"], 0.0006)
add("K18-42", "Table 5.3 (14),(2): ROA with lnTransValue (0.443)", 0.443, G6["correlations"]["ROA"]["lnTransValue"]["r"], 0.0005)
add("K18-43", "Table 5.3 (15),(3): DebtRatio with EcoRatio (-0.380)", -0.380, G6["correlations"]["DebtRatio"]["EcoRatio"]["r"], 0.0005)
W1 = {(c["sample"], c["outcome"], c["spec"]): c for c in json.load(open(T + "h1_within_platform_results.json"))["cells"]}
add("K18-44", "Table C8 / text: take rate on lnYearsListed with platform effects, all platforms (0.020)", 0.020, W1[("all 32 platforms", "TakeRate", "platform FE")]["coef"], 0.0005)
add("K18-45", "Text: same, foreign (0.018)", 0.018, W1[("27 foreign", "TakeRate", "platform FE")]["coef"], 0.0005)
add("K18-46", "Text: same, Indonesian and regional (0.041)", 0.041, W1[("5 Indonesian and regional", "TakeRate", "platform FE")]["coef"], 0.0005)
add("K18-47", "Text: all platforms with year effects (-0.006)", -0.006, W1[("all 32 platforms", "TakeRate", "platform + year FE")]["coef"], 0.0005)
add("K18-48", "Text: significant at 5 percent (wild p) only in the all-platforms platform-effects cell among the three platform-effects cells", 1.0, float(W1[("all 32 platforms", "TakeRate", "platform FE")]["wild_p"] < 0.05 and W1[("27 foreign", "TakeRate", "platform FE")]["wild_p"] >= 0.05 and W1[("5 Indonesian and regional", "TakeRate", "platform FE")]["wild_p"] >= 0.05), 0.0)
add("K18-49", "Text: the ecosystem ratio falls in all six cells, none significant at 5 percent", 1.0, float(all(c["coef"] < 0 and c["wild_p"] >= 0.05 for k, c in W1.items() if k[1] == "EcoRatio")), 0.0)
L = pd.DataFrame([dict(id=i, claim=tx, stated=st, recomputed=round(float(v), 6), status="PASS" if abs(float(v) - st) <= tol else "CHECK") for i, tx, st, v, tol in claims])
L.to_csv(T + "claims_ledger_v18.csv", index=False); print(L[L.status != "PASS"].to_string(index=False)); print(L.status.value_counts().to_dict())
