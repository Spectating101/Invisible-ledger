"""Feasibility of Prof. Kong's request (1 Nov 2026, email point 3): the same platform characteristics, total assets and debt ratio among them, in the
international tables (5.4 and 5.5) as in the Indonesian table (5.6). Reads tables/regression_panel.csv, tables/src/liab_netincome_extraction.csv (SEC, from
fetch_liab_netincome.py) and tables/src/indonesia_firm_financials.csv (the Indonesian companies' statements). Standard library only. Writes
tables/baseline_coverage.csv and tables/baseline_coverage_summary.json. Run from this folder: python3 baseline_coverage.py"""
import csv, json, collections
P = list(csv.DictReader(open("tables/regression_panel.csv")))
X = list(csv.DictReader(open("tables/src/liab_netincome_extraction.csv")))
F = list(csv.DictReader(open("tables/src/indonesia_firm_financials.csv")))
sec = collections.defaultdict(dict)                       # (entity, year, item) -> {unit: value}
for r in X: sec[(r["entity"], int(r["year"]), r["item"])][r["unit"]] = float(r["value"])
ind = collections.defaultdict(dict)                       # (entity, year) -> field -> value (millions of IDR)
for r in F:
    try: ind[(r["entity"], int(r["fiscal_year"]))][r["field"]] = float(r["value"])
    except ValueError: pass
IND_ENT = {"Tokopedia": "GoTo group", "GoTo (on-demand)": "GoTo group", "Bukalapak": "Bukalapak", "Blibli": "Blibli"}
rows = []
for r in P:
    key, yr, cur = r["key"], int(r["year"]), r["currency"]
    a = l = n = None; how = ""
    if key in {e for (e, y, i) in sec}:
        a = sec.get((key, yr, "assets"), {}).get(cur); l = sec.get((key, yr, "liabilities"), {}).get(cur); n = sec.get((key, yr, "net_income"), {}).get(cur)
        eq = sec.get((key, yr, "equity"), {}).get(cur)
        if l is None and a is not None and eq is not None: l = a - eq; how = "derived"
        else: how = "tagged" if l is not None else ""
        src = "SEC"
    else:
        src = "none"
        ent = IND_ENT.get(r["platform"])
        if ent and (ent, yr) in ind:
            f = ind[(ent, yr)]; a = f.get("total_assets"); l = f.get("total_liabilities"); n = f.get("net_income"); src = "statements"
    gp = bool(r["g_V"]) and bool(r["g_R"])
    rows.append(dict(platform=r["platform"], key=key, year=yr, group="Indonesian and regional" if r["indonesia_region"] == "1" else "foreign", panel_assets=bool(r["assets_usd"]),
                     growth_pair=gp, source=src, assets=a is not None, liabilities=l is not None, liabilities_how=how, net_income=n is not None,
                     debt_ratio=(l / a) if (a and l is not None) else "", roa=(n / a) if (a and n is not None) else ""))
cols = list(rows[0]); w = csv.DictWriter(open("tables/baseline_coverage.csv", "w", newline=""), fieldnames=cols); w.writeheader(); w.writerows(rows)
def cnt(sel, name):
    s = [r for r in rows if sel(r)]; full = [r for r in s if r["panel_assets"] and r["debt_ratio"] != "" and r["roa"] != ""]
    return {"rows": len(s), "with_assets": sum(r["panel_assets"] for r in s), "with_liabilities": sum(r["liabilities"] for r in s), "with_net_income": sum(r["net_income"] for r in s),
            "with_assets_debt_ratio_and_roa": len(full), "platforms_in_sample": len({r["platform"] for r in s}), "platforms_complete": len({r["platform"] for r in full})}
summ = {"all 213 platform-years": cnt(lambda r: True, ""), "foreign": cnt(lambda r: r["group"] == "foreign", ""), "Indonesian and regional": cnt(lambda r: r["group"] != "foreign", ""),
        "growth pairs (Table 5.4, rows with both growth rates)": cnt(lambda r: r["growth_pair"], ""),
        "derived liabilities (assets minus equity), share of rows with liabilities": sum(r["liabilities_how"] == "derived" for r in rows) / max(1, sum(r["liabilities"] for r in rows))}
miss = collections.defaultdict(list)
for r in rows:
    if r["panel_assets"] and (r["debt_ratio"] == "" or r["roa"] == ""): miss[r["platform"]].append(r["year"])
summ["platforms with assets but no complete debt ratio and ROA (years)"] = {k: v for k, v in sorted(miss.items())}
dr = [float(r["debt_ratio"]) for r in rows if r["debt_ratio"] != ""]; ro = [float(r["roa"]) for r in rows if r["roa"] != ""]
summ["range check"] = {"debt_ratio min/max": [round(min(dr), 3), round(max(dr), 3)], "roa min/max": [round(min(ro), 3), round(max(ro), 3)], "debt ratio above 1.5": sum(x > 1.5 for x in dr), "ROA below -1 or above 1": sum(abs(x) > 1 for x in ro)}
json.dump(summ, open("tables/baseline_coverage_summary.json", "w"), indent=1)
print(json.dumps(summ, indent=1))
