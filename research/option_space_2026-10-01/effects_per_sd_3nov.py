"""Effects per one standard deviation and as a share of the mean for Table 5.6, column (1) (3 Nov 2026; registered as G3 in PREREGISTRATION.md before this was run).
Run from this folder: python3 effects_per_sd_3nov.py -> tables/effects_per_sd_3nov.json"""
import json, os
import numpy as np, pandas as pd
import statsmodels.api as sm
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = pd.read_csv("tables/src/kong_table4_verified_29oct.csv"); S = S[S.Main22 == 1]; assert len(S) == 22
X = sm.add_constant(S[["Age", "lnAssets", "ROA", "DebtRatio"]]); out = {}
for dep in ("lnWedge", "EcoRatio", "TakeRate"):
    m = sm.OLS(S[dep], X).fit(cov_type="HC1")
    r = {"mean": float(S[dep].mean())}
    for v in ("Age", "lnAssets"):
        b, sd = float(m.params[v]), float(S[v].std())
        r[v] = {"coef": b, "sd": sd, "effect": b * sd, "share_of_mean": b * sd / r["mean"], "pct_change_wedge": float(np.exp(b * sd) - 1) if dep == "lnWedge" else None}
    out[dep] = r
json.dump(out, open("tables/effects_per_sd_3nov.json", "w"), indent=1); print(json.dumps(out, indent=1))
