"""Claims ledger v17 (2 Nov 2026): the numbers added to Tables 5.1, 5.2, 5.4 (Panel B), 5.5, 5.6 and 5.8 when the comparison was put on the table itself
(Prof. Kong, 1 Nov #494, #718, #938). Recomputed from tables/table_glance_2nov.json (table_glance_2nov.py; registered as G1 in PREREGISTRATION.md).
Run: python3 claims_ledger_v17.py -> tables/claims_ledger_v17.csv"""
import json
import pandas as pd
T = "tables/"
G = json.load(open(T + "table_glance_2nov.json"))
B = {r["label"]: r for r in G["panelB"]["rows"]}; R = {r["label"]: r for r in G["panelB"]["regression_rows"]}
pc = lambda x: 100 * x
claims = []
add = lambda i, t, st, v, tol: claims.append((i, t, st, v, tol))
for k, lab in enumerate(["Main test", "Against the 8 foreign platforms chosen first", "Sea counted as regional", "Marketplaces only", "All platforms except on-demand"], 1):
    r = B[lab]
    st = {"Main test": (22.4, 6.2, 3.641, 0.020), "Against the 8 foreign platforms chosen first": (22.4, 5.6, 4.024, 0.075), "Sea counted as regional": (23.1, 6.1, 3.796, 0.0008),
          "Marketplaces only": (22.4, 7.6, 2.949, 0.196), "All platforms except on-demand": (22.4, 5.9, 3.827, 0.070)}[lab]
    add(f"K17-{k}a", f"Panel B, {lab}: typical yearly move, Indonesian and regional (percent)", st[0], pc(r["median_idn"]), 0.05)
    add(f"K17-{k}b", f"Panel B, {lab}: typical yearly move, foreign (percent)", st[1], pc(r["median_foreign"]), 0.05)
    add(f"K17-{k}c", f"Panel B, {lab}: gap (times)", st[2], r["ratio"], 0.0005)
    add(f"K17-{k}d", f"Panel B, {lab}: equal-tailed two-sided exact permutation p (stars; 2 Nov amendment to G1)", st[3], r["p_two_sided"], 0.0005)
for k, (lab, st) in enumerate([("Regression, no controls", 0.015), ("Regression, with lnYearsListed and lnAssets", 0.046), ("Regression, and platform type", 0.106)], 6):
    add(f"K17-{k}d", f"Panel B, {lab}: two-sided permutation p (stars)", st, R[lab]["p_two_sided"], 0.0005)
t = G["table51_takerate"]
for k, (lab, st) in enumerate([("Tokopedia", 0.025), ("Shopee, Indonesia", 0.100), ("Grab, Indonesia", 0.112), ("Total", 0.073)], 1):
    add(f"K17-T51-{k}", f"Table 5.1 TakeRate, {lab}", st, t[lab], 0.0005)
t = G["table52_takerate"]
for g, st in (("idn", (20, 0.066, 0.028, 0.055)), ("foreign", (193, 0.189, 0.154, 0.127))):
    for nm, s, v in zip(("N", "Mean", "P50", "SD"), st, (t[g]["N"], t[g]["Mean"], t[g]["P50"], t[g]["SD"])):
        add(f"K17-T52-{g}-{nm}", f"Table 5.2 TakeRate row, {g}, {nm}", s, v, 0.0005 if nm != "N" else 0)
# 3 Nov: the mean-of-the-dependent-variable rows of Tables 5.5 and 5.6 were withdrawn (G1 note in PREREGISTRATION.md); their checks are removed
c = G["table58_countlead"]
for k, (lab, st) in enumerate([("2022 to 2023", [17.042]), ("2023 to 2024, first count for 2023", [13.767]), ("2023 to 2024, other count for 2023", [7.156]),
                               ("Panel B, no seller stopped", [3.032, 2.287]), ("Panel B, sellers stopped at 5 percent a year", [-4.216, -5.384])], 1):
    for j, s in enumerate(st):
        add(f"K17-T58-{k}{'ab'[j]}", f"Table 5.8 CountLead, {lab} ({'upper' if j == 0 else 'lower'} end)", s, c[lab][j], 0.0005)
A4 = json.load(open(T + "h1_controls_results.json"))["A4_like_with_like"]
for k, (key, med_f, mw, sh) in enumerate([("marketplaces_only", 0.076, 0.029, 0.098), ("all_except_on_demand", 0.059, 0.008, 0.035)], 1):
    add(f"K17-C1-{k}a", f"Table C1 new row {k}: Indonesian and regional median", 0.224, A4[key]["median_idn"], 0.0005)
    add(f"K17-C1-{k}b", f"Table C1 new row {k}: foreign median", med_f, A4[key]["median_foreign"], 0.0005)
    add(f"K17-C1-{k}c", f"Table C1 new row {k}: one-sided Mann-Whitney p", mw, A4[key]["p_mann_whitney_one_sided"], 0.0005)
    add(f"K17-C1-{k}d", f"Table C1 new row {k}: one-sided shuffle p", sh, A4[key]["p_exact_permutation"], 0.0005)
add("K17-main-p", "Main test exact one-sided permutation p (printed 0.010 in Table C1)", 0.00997, B["Main test"]["p_one_sided"], 0.000005)
L = pd.DataFrame([dict(id=i, claim=tx, stated=st, recomputed=round(float(v), 6), status="PASS" if abs(float(v) - st) <= tol else "CHECK") for i, tx, st, v, tol in claims])
L.to_csv(T + "claims_ledger_v17.csv", index=False); print(L[L.status != "PASS"].to_string(index=False)); print(L.status.value_counts().to_dict())
