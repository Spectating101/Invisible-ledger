"""EXPLORATORY check (29 Oct 2026): does the listing year of Kaspi.kz matter?

YearsListed dates each platform from its first public offering of shares on a stock exchange (an initial public offering, or first trading
after a merger with a listed acquisition company). For Kaspi.kz that is its October 2020 offering in London, but its shares had traded on the
Kazakhstan Stock Exchange since 12 July 2018 (KASE notice, https://kase.kz/en/news/show/1480373). This runner copies this folder to a
temporary directory, sets Kaspi's listing year to 2018 in the regression panel, reruns kong_regressions.py there, and records how the
coefficients of Table 5.5 and column (4) of Table 5.4 change. The committed outputs are not touched.
Run from this folder: python3 listing_year_check_29oct.py -> tables/listing_year_check_29oct.json"""
import json, os, shutil, subprocess, sys, tempfile
import numpy as np, pandas as pd

here = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(here, "tables/kong_results.json")))
with tempfile.TemporaryDirectory() as tmp:
    work = os.path.join(tmp, "research", "option_space_2026-10-01"); shutil.copytree(here, work, ignore=shutil.ignore_patterns(".git"))
    for d in ("sources", "papers"):   # the scripts read some inputs by relative path from the repository root
        os.symlink(os.path.join(here, "..", "..", d), os.path.join(tmp, d))
    p = os.path.join(work, "tables/regression_panel.csv"); L = pd.read_csv(p); k = L.key == "KSPI"
    assert k.sum() > 0
    L.loc[k, "listed"] = 2018; L.loc[k, "years_listed"] = (L.loc[k, "year"] - 2018).clip(lower=0); L.loc[k, "ln1_years_listed"] = np.log1p(L.loc[k, "years_listed"])
    L.to_csv(p, index=False)
    subprocess.run([sys.executable, "kong_regressions.py"], cwd=work, check=True, stdout=subprocess.DEVNULL)
    alt = json.load(open(os.path.join(work, "tables/kong_results.json")))
out = {"kaspi_rows": int(k.sum()), "table_5_5": [], "table_5_4_col4": {}}
for i, (a, b) in enumerate(zip(base["ols"], alt["ols"])):
    out["table_5_5"].append({"column": i + 1, "dep": a["dep"], **{f"{v}_{s}": round(x["coef"][v][key], 4) for v in ("idn", "ln1_years_listed")
                                                                  for s, x in (("2020", a), ("2018", b)) for key in ("b",)},
                             **{f"{v}_p_hc1_{s}": round(x["coef"][v]["p_hc1"], 4) for v in ("idn", "ln1_years_listed") for s, x in (("2020", a), ("2018", b))}})
h = "all, with group interaction and platform controls"
out["table_5_4_col4"] = {"gap_2020": base["h1_growth"][h]["coef"]["gv_idn"]["b"], "gap_2018": alt["h1_growth"][h]["coef"]["gv_idn"]["b"]}
json.dump(out, open(os.path.join(here, "tables/listing_year_check_29oct.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
