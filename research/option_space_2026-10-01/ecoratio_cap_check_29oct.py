"""EXPLORATORY check (29 Oct 2026): does capping the ecosystem ratio change column (1) of Table 5.6, Panel B?

Tables 5.6 and 5.7 keep EcoRatio uncapped, as in the 22-row Indonesian workbook, so that Panels B and C stay exact views of one variable
(EcoRatio = 1/TakeRate - 1). Tables 5.2, 5.3 and 5.5 cap it at its 5th and 95th percentiles. This runner caps EcoRatio the same way on the
22 main rows and re-estimates column (1) of Panel B (Age, lnAssets, ROA, DebtRatio; heteroskedasticity-robust HC1 errors, as in Table 5.6).
Reads tables/src/kong_table4_verified_29oct.csv (written by kong_sample_verified_29oct.py); writes tables/ecoratio_cap_check_29oct.json.
Run from this folder: python3 ecoratio_cap_check_29oct.py"""
import json, os
import pandas as pd, statsmodels.api as sm

here = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(os.path.join(here, "tables/src/kong_table4_verified_29oct.csv"))
d = d[d.Main22 == 1].reset_index(drop=True); assert len(d) == 22
X = sm.add_constant(d[["Age", "lnAssets", "ROA", "DebtRatio"]])
lo, hi = d.EcoRatio.quantile([0.05, 0.95]); capped = d.EcoRatio.clip(lo, hi)
out = {"rows_changed": int((capped != d.EcoRatio).sum()), "cap_low": float(lo), "cap_high": float(hi), "max_uncapped": float(d.EcoRatio.max())}
for name, y in (("uncapped", d.EcoRatio), ("capped", capped)):
    r = sm.OLS(y, X).fit(cov_type="HC1")
    out[name] = {v: {"b": float(r.params[v]), "se": float(r.bse[v]), "p": float(r.pvalues[v])} for v in ("Age", "lnAssets", "ROA", "DebtRatio")}
json.dump(out, open(os.path.join(here, "tables/ecoratio_cap_check_29oct.json"), "w"), indent=1)
print(json.dumps({k: (round(v["Age"]["b"], 3), round(v["Age"]["p"], 3)) if isinstance(v, dict) else v for k, v in out.items()}))
