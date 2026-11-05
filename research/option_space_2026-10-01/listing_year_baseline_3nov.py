"""Kaspi.kz listing year 2018 instead of 2020, on the 3 Nov baseline (ROA and DebtRatio added): how do column (4) of Table 5.5 and column (4) of Table 5.4 change?
Reuses baseline_applied_3nov.py with the Kaspi rows re-dated; writes only tables/listing_year_baseline_3nov.json. Run from this folder."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = open("baseline_applied_3nov.py", encoding="utf8").read()
src = src.replace('P = P.merge(C, on=["key", "year"], how="left")', 'P = P.merge(C, on=["key", "year"], how="left")\nk = P.key == "KSPI"; assert k.sum() > 0\nP.loc[k, "years_listed"] = (P.loc[k, "year"] - 2018).clip(lower=0); P.loc[k, "ln1_years_listed"] = np.log1p(P.loc[k, "years_listed"])')
src = re.sub(r'tables/baseline_applied_[^"]+', 'tables/_scratch_listing.tmp', src).replace('open("tables/baseline_applied_3nov.json", "w")', 'open("tables/_scratch_listing.tmp", "w")')
ns = {"__name__": "listing_check", "__file__": os.path.abspath("baseline_applied_3nov.py")}
import io, contextlib
src = re.sub(r'pub = \{.*?\n(for k, \(v, x\) in pub.items\(\):.*?\n)', '', src, flags=re.S)  # the published-value self-check does not apply to the re-dated panel
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, "baseline_applied_3nov(listing 2018)", "exec"), ns)
R = ns["R"]; base = json.load(open("tables/baseline_applied_3nov.json"))
out = {k: {"idn_or_gap_2020": base[k]["baseline"]["coef"][base[k]["baseline"]["key"]]["b"], "idn_or_gap_2018": R[k]["baseline"]["coef"][R[k]["baseline"]["key"]]["b"],
           "lnYearsListed_2020": base[k]["baseline"]["coef"]["ln1_years_listed"]["b"], "lnYearsListed_2018": R[k]["baseline"]["coef"]["ln1_years_listed"]["b"]} for k in ("t54_col4", "t55_col4")}
json.dump(out, open("tables/listing_year_baseline_3nov.json", "w"), indent=1); print(json.dumps(out, indent=1))
if os.path.exists("tables/_scratch_listing.tmp"): os.remove("tables/_scratch_listing.tmp")
