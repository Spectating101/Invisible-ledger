"""Firm controls requested by Prof. Kong on 21 Nov 2026 (K268): Tobin's Q, market-to-book, cash ratio and tangibility (28 Nov 2026).
Definitions (fixed in PREREGISTRATION.md, 28 Nov, before any regression uses them):
  CashRatio   = cash and cash equivalents / total assets
  Tangibility = net property and equipment / total assets
  TobinQ      = (year-end market value of equity + total liabilities) / total assets
  MB          = year-end market value of equity / book equity (missing when book equity is not positive)
All four in the panel's own reporting currency, so no exchange rate enters. Sources: SEC XBRL (fetch_r7_controls.py, fetch_liab_netincome.py) for the
SEC filers; the Indonesian groups' audited statements (tables/src/r7_indonesia_controls.csv, entered by hand with page references); year-end market
value from LSEG (licensed, _local/licensed_data/lseg/mcap_reporting_ccy.csv, pulled 8 Oct 2026). A year is the calendar year of the period end, and
the latest filing wins, as in baseline_coverage.py.
Output: tables/r7_controls.csv (ratios only, no market values in currency). Run from this folder: python3 build_r7_controls.py"""
import collections, csv, os
import pandas as pd
P = pd.read_csv("tables/regression_panel.csv")
sec = collections.defaultdict(dict)
for f in ("tables/src/liab_netincome_extraction.csv", "tables/src/r7_controls_extraction.csv"):
    for r in sorted(csv.DictReader(open(f)), key=lambda r: r["period_end"]):
        sec[(r["entity"], int(r["year"]), r["item"])][r["unit"]] = float(r["value"])
IND = {}
if os.path.exists("tables/src/r7_indonesia_controls.csv"):
    for r in csv.DictReader(open("tables/src/r7_indonesia_controls.csv")):
        IND[(r["entity"], int(r["year"]))] = {k: float(r[k]) if r[k] else None for k in ("total_assets", "total_liabilities", "equity", "cash", "ppe_net")}
IND_ENT = {"Tokopedia": "GoTo group", "GoTo (on-demand)": "GoTo group", "Bukalapak": "Bukalapak", "Blibli": "Blibli"}
LSEG_NAME = {"eBay": "EBAY", "Etsy": "ETSY", "Grab on-demand": "Grab", "Blibli 3P Retail": "Blibli", "GoTo on-demand": "GoTo",
             "Tokopedia e-commerce segment": "GoTo"}
M = pd.read_csv("../../_local/licensed_data/lseg/mcap_reporting_ccy.csv"); M["year"] = M.date.str[:4].astype(int)
M = M.sort_values("date").groupby(["firm", "year"]).tail(1).set_index(["firm", "year"])
rows = []
for r in P.itertuples():
    k, y, cur = r.key, r.year, r.currency
    g = lambda item: sec.get((k, y, item), {}).get(cur)
    a, l, eq, c, ppe = g("assets"), g("liabilities"), g("equity"), g("cash"), g("ppe_net"); src = "SEC" if a is not None else "none"
    if l is None and a is not None and eq is not None: l = a - eq
    ent = IND_ENT.get(r.platform)
    if src == "none" and ent and (ent, y) in IND:
        f = IND[(ent, y)]; a, l, eq, c, ppe = f["total_assets"], f["total_liabilities"], f["equity"], f["cash"], f["ppe_net"]; src = "statements"
    fm = LSEG_NAME.get(k, k); mv = M.mcap[(fm, y)] if (fm, y) in M.index and M.currency[(fm, y)] == cur else None
    if src == "statements" and mv is not None: mv = mv / 1e6    # Indonesian statements are entered in millions of rupiah
    rows.append(dict(key=k, year=y, source=src, CashRatio=c / a if a and c is not None else None, Tangibility=ppe / a if a and ppe is not None else None,
                     TobinQ=(mv + l) / a if a and l is not None and mv is not None else None,
                     MB=mv / eq if mv is not None and eq and eq > 0 else None))
O = pd.DataFrame(rows); O.to_csv("tables/r7_controls.csv", index=False)
print(O.groupby("source").size().to_string()); print(O[["CashRatio", "Tangibility", "TobinQ", "MB"]].notna().sum().to_string())
print(O[["CashRatio", "Tangibility", "TobinQ", "MB"]].describe().round(3).to_string())
print("missing any:", O[O[["CashRatio", "Tangibility", "TobinQ"]].isna().any(axis=1)].groupby("key").year.apply(list).to_string())
