"""Claims ledger v15 (28 Oct 2026): the numbers that Chapter 5 (Tables 5.5 and 5.6), Appendix B (Tables B7 and B8) and Appendix C (Table C10) print about Prof. Kong's 24 and 34 platform-years.
Recomputed from tables/kong_tables_28oct.json (kong_tables_28oct.py) and the committed inputs in tables/src/. Exploratory.
Run: python3 claims_ledger_v15.py -> tables/claims_ledger_v15.csv"""
import json
import numpy as np, pandas as pd
T = "tables/"
R = json.load(open(T + "kong_tables_28oct.json")); t4 = pd.read_csv(T + "src/kong_table4_sample_27oct.csv"); sd = pd.read_csv(T + "src/kong_sample_data_27oct.csv")
t4a, t5a = R["table4"], R["table5"]; N = R["nested"]
age = lambda y, c: t4a[y][str(c)]["coef"]["Age"]["b"]
bp = [t4a[y][str(c)]["age_boot_p"] for y in ("lnWedge", "EcoRatio", "TakeRate") for c in range(1, 7)]
est = int(((t4.Platform == "Shopee")).sum() + (t4.Platform == "GoPay").sum() + ((t4.Platform == "GoTo (on-demand)") & t4.Year.isin([2022, 2023])).sum())
ratios = [N["S1"]["EcoRatio"]["coef"]["Age"]["b"] / N[s]["EcoRatio"]["coef"]["Age"]["b"] for s in ("S2", "S3", "S4")]
nb = [N[s][y]["age_boot_p"] for s in ("S1", "S2", "S3", "S4") for y in ("lnWedge", "EcoRatio", "TakeRate")]
claims = [
 ("K15-01", "Platform-years in Table 5.5", 24, len(t4), 0),
 ("K15-02", "Platform-years not company-reported Indonesian figures (Shopee 7, GoPay 2, GoTo 2022-23 2)", 11, est, 0),
 ("K15-03", "Platform-years in Table 5.6", 34, int((sd["In regression"] == 1).sum()), 0),
 ("K15-04", "Her published Age coefficients reproduced (of 24)", 24, R["self_check"]["passed"], 0),
 ("K15-05", "Age on TakeRate, column (1): points per year of age", 0.014, age("TakeRate", 1), 0.0005),
 ("K15-06", "Sample mean take rate, Table 5.5 sample", 0.061, t4.TakeRate.mean(), 0.0005),
 ("K15-07", "Age on EcoRatio, column (1)", -8.8, age("EcoRatio", 1), 0.05),
 ("K15-08", "Sample mean ecosystem ratio, Table 5.5 sample", 46, t4.EcoRatio.mean(), 0.6),
 ("K15-09", "lnAssets on TakeRate, column (1): points per log point", 0.026, t4a["TakeRate"]["1"]["coef"]["lnAssets"]["b"], 0.0005),
 ("K15-10", "DebtRatio on TakeRate, column (1), times 0.10 (points)", 0.014, 0.10 * t4a["TakeRate"]["1"]["coef"]["DebtRatio"]["b"], 0.0005),
 ("K15-11", "Age on lnWedge, column (1): percent change in the wedge per year", -0.13, float(np.exp(age("lnWedge", 1)) - 1), 0.005),
 ("K15-12", "One log point of assets as a multiple", 2.7, float(np.e), 0.02),
 ("K15-13", "Age on TakeRate with year effects (column 6)", 0.017, age("TakeRate", 6), 0.0005),
 ("K15-14", "Smallest wild-bootstrap p for Age in Table 5.5 (18 columns)", 0.13, min(bp), 0.005),
 ("K15-15", "Largest wild-bootstrap p for Age in Table 5.5 (18 columns)", 0.45, max(bp), 0.005),
 ("K15-16", "Table 5.6 Age on TakeRate, column (5)", 0.012, t5a["TakeRate"]["1"]["coef"]["Age"]["b"], 0.0005),
 ("K15-17", "Table 5.6 Age on TakeRate with year effects, column (6)", 0.017, t5a["TakeRate"]["2"]["coef"]["Age"]["b"], 0.0005),
 ("K15-18", "Table 5.6 Age on EcoRatio, column (3)", -7.4, t5a["EcoRatio"]["1"]["coef"]["Age"]["b"], 0.05),
 ("K15-19", "Table 5.6 Age on EcoRatio with year effects, column (4)", -16.6, t5a["EcoRatio"]["2"]["coef"]["Age"]["b"], 0.05),
 ("K15-20", "Table 5.6 wild-bootstrap p, TakeRate, column (5)", 0.059, t5a["TakeRate"]["1"]["age_boot_p"], 0.0015),
 ("K15-21", "Table 5.6 wild-bootstrap p, TakeRate, column (6)", 0.364, t5a["TakeRate"]["2"]["age_boot_p"], 0.0015),
 ("K15-22", "Table C10: smallest ratio of the company-reported Age coefficient to the others (EcoRatio)", 3, min(ratios), 0.25),
 ("K15-23", "Table C10: largest ratio of the company-reported Age coefficient to the others (EcoRatio)", 5, max(ratios), 0.25),
 ("K15-24", "Table C10: smallest bootstrap p", 0.05, min(nb), 0.005),
 ("K15-25", "Table C10: largest bootstrap p", 0.87, max(nb), 0.005),
 ("K15-26", "Table C10: Age on lnWedge changes sign when Shopee is added (company-reported sample positive)", 1, float(N["S1"]["lnWedge"]["coef"]["Age"]["b"] > 0 and N["S2"]["lnWedge"]["coef"]["Age"]["b"] < 0), 0),
 ("K15-27", "Table 5.5 Age on EcoRatio keeps its negative sign in all six columns", 6, sum(t4a["EcoRatio"][str(c)]["coef"]["Age"]["b"] < 0 for c in range(1, 7)), 0),
]
L = pd.DataFrame([dict(id=c, claim=t, stated=st, recomputed=round(float(v), 6), status="PASS" if abs(float(v) - st) <= tol else "CHECK") for c, t, st, v, tol in claims])
L.to_csv(T + "claims_ledger_v15.csv", index=False); print(L[L.status != "PASS"].to_string(index=False)); print(L.status.value_counts().to_dict())
