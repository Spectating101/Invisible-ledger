"""Claims ledger v16 (28 Oct 2026): the numbers added to the thesis text when Prof. Kong's comments of 28 Oct were applied: column (4) of Table 5.3 (the growth regression with the
platform controls of Table 5.4), the exact three-decimal p-values that replace two-decimal ones, and the simple-percentage-change market-value results that Section 5.3 now reports.
Recomputed from tables/kong_results.json, h1_controls_results.json, h1_quarterly_results.json, h1_points_vs_log.json, m1_market_value_results.json and m1_simple_change_results.json.
Run: python3 claims_ledger_v16.py -> tables/claims_ledger_v16.csv"""
import json
import pandas as pd
T = "tables/"
K = json.load(open(T + "kong_results.json"))["h1_growth"]; c4 = K["all, with group interaction and platform controls"]
C = json.load(open(T + "h1_controls_results.json")); Q = json.load(open(T + "h1_quarterly_results.json")); P = json.load(open(T + "h1_points_vs_log.json"))
M = json.load(open(T + "m1_market_value_results.json")); S = json.load(open(T + "m1_simple_change_results.json"))
b = lambda k: c4["coef"][k]["b"]
def find(d, key):
    if isinstance(d, dict):
        for k, v in d.items():
            if k == key: return v
            r = find(v, key)
            if r is not None: return r
    if isinstance(d, list):
        for v in d:
            r = find(v, key)
            if r is not None: return r
claims = [
 ("K16-01", "Table 5.3 column (4): observations", 179, c4["n"], 0),
 ("K16-02", "Table 5.3 column (4): platforms (clusters)", 31, c4["clusters"], 0),
 ("K16-03", "Table 5.3 column (4): R-squared", 0.759, c4["r2"], 0.0005),
 ("K16-04", "Table 5.3 column (4): slope on TransValueGrowth", 0.971, b("g_V_w"), 0.0005),
 ("K16-05", "Table 5.3 column (4): IndonesiaRegion", 0.329, b("idn"), 0.0005),
 ("K16-06", "Table 5.3 column (4): IndonesiaRegion x TransValueGrowth (the gap, about 0.55 in the text)", -0.552, b("gv_idn"), 0.0005),
 ("K16-07", "Table 5.3 column (4): lnAssets", 0.019, b("ln_assets_usd"), 0.0005),
 ("K16-08", "Table 5.3 column (4): the gap is statistically significant at 1 percent", 1, float(c4["coef"]["gv_idn"]["p"] < 0.01), 0),
 ("K16-09", "Table 5.3 column (4): p-value, slope equal to 1", 0.706, c4["slope_eq_1_p"], 0.0005),
 ("K16-10", "Quarterly test of H1: Mann-Whitney p (Appendix D, Chapter 7)", 0.188, Q["mannwhitney_p"], 0.0005),
 ("K16-11", "Table 5.3 wild-bootstrap p for the interaction, column (1)", 0.428, C["A1_interaction_with_controls"][0]["interaction_p_wild"], 0.0005),
 ("K16-12", "Table 5.3 wild-bootstrap p, slope equal to 1, column (3)", 0.430, C["A2_indonesian_slope"]["p_slope_eq_1_wild_webb"], 0.0005),
 ("K16-13", "Take-rate moves with controls: permutation p (Chapter 7, 'about 2 times')", 0.106, C["A3_move_size_with_controls"]["rows"][2]["p_permutation"], 0.0005),
 ("K16-14", "Take-rate change in points: Mann-Whitney p (Appendix C, Table C2 row)", 0.652, P["mannwhitney_p_points"], 0.0005),
 ("K16-15", "Section 5.3, simple change, main sample: coefficient on transaction value (about 0.5)", 0.48, S["main"]["b1_volume"], 0.005),
 ("K16-17", "Section 5.3, simple change, main sample: coefficient on the take rate (about 0.45)", 0.45, S["main"]["b2_take_rate"], 0.005),
 ("K16-18", "Section 5.3, simple change, main sample: the gap (0.03)", 0.03, S["main"]["b1_minus_b2"], 0.005),
 ("K16-19", "Section 5.3, registered logs, main sample: coefficient on transaction value (about 0.6)", 0.60, M["main"]["b1_volume"], 0.005),
 ("K16-20", "Section 5.3, registered logs, main sample: the gap (0.27)", 0.27, M["main"]["b1_minus_b2"], 0.005),
 ("K16-21", "Section 5.3, second run, registered logs: the gap (0.56)", 0.56, M["robust_with_segments"]["b1_minus_b2"], 0.005),
 ("K16-22", "Section 5.3, second run, simple change: the gap (0.30)", 0.30, S["robust_with_segments"]["b1_minus_b2"], 0.005),
 ("K16-23", "Table D1, M1: second run, simple change: one-sided p", 0.222, S["robust_with_segments"]["p_one_sided_b1_gt_b2"], 0.0005),
 ("K16-16", "M1 main sample in logs: one-sided p that value exceeds take rate (Appendix D)", 0.202, M["main"]["p_one_sided_b1_gt_b2"], 0.0005),
]
L = pd.DataFrame([dict(id=c, claim=t, stated=st, recomputed=round(float(v), 6), status="PASS" if abs(float(v) - st) <= tol else "CHECK") for c, t, st, v, tol in claims])
L.to_csv(T + "claims_ledger_v16.csv", index=False); print(L[L.status != "PASS"].to_string(index=False)); print(L.status.value_counts().to_dict())
