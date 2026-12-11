"""Fetch annual cash and cash equivalents, net property and equipment, and total equity from SEC XBRL filings (28 Nov 2026).
Why: Prof. Kong (21 Nov 2026, K268) asks for more firm controls in Table 5, such as market-to-book or Tobin's Q, the cash ratio and tangibility
(fixed assets / total assets), for both the Indonesian and the international samples.
Same rules as fetch_liab_netincome.py: annual filings only (10-K, 20-F, 40-F and amendments); a year is the calendar year of the fiscal period end;
if a value appears in several filings the LATEST filing is used; concept order is a preference.
Cash: CashAndCashEquivalentsAtCarryingValue (us-gaap) or CashAndCashEquivalents (ifrs-full), else the total including restricted cash (flagged).
Fixed assets: PropertyPlantAndEquipmentNet (us-gaap) or PropertyPlantAndEquipment (ifrs-full), else the US-GAAP total including finance-lease
right-of-use assets, or the IFRS total including right-of-use assets (Jumia from 2024), both flagged.
Kaspi.kz tags no property-and-equipment line, so its Tangibility stays missing. Equity: as in fetch_liab_netincome.py.
Request header: a generic client name, no personal contact (owner rule on outside services). Standard library only. Needs network.
Output: tables/src/r7_controls_extraction.csv. Run from this folder: python3 fetch_r7_controls.py"""
import csv, datetime, json, time, urllib.request
UA = {"User-Agent": "Academic thesis research data check"}
from fetch_liab_netincome_cik import CIK  # noqa: E402  (the 26 SEC filers, copied from fetch_liab_netincome.py so that script is not re-run on import)
FORMS = {"10-K", "10-K/A", "20-F", "20-F/A", "40-F", "40-F/A"}
ITEMS = {"cash": (("us-gaap", "CashAndCashEquivalentsAtCarryingValue"), ("ifrs-full", "CashAndCashEquivalents"),
                  ("us-gaap", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"),
                  ("ifrs-full", "CashAndCashEquivalentsIfDifferentFromStatementOfFinancialPosition")),
         "ppe_net": (("us-gaap", "PropertyPlantAndEquipmentNet"), ("ifrs-full", "PropertyPlantAndEquipment"),
                     ("us-gaap", "PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization"),
                     ("ifrs-full", "PropertyPlantAndEquipmentIncludingRightofuseAssets")),
         "equity": (("us-gaap", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"), ("ifrs-full", "Equity"),
                    ("us-gaap", "StockholdersEquity"), ("ifrs-full", "EquityAttributableToOwnersOfParent"))}
today = datetime.date.today().isoformat(); out = []
for ent, cik in CIK.items():
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: facts = json.load(r)["facts"]
    except Exception as e:
        print(ent, "ERROR", e); continue
    n0 = len(out)
    for item, concepts in ITEMS.items():
        best = {}
        for rank, (tax, concept) in enumerate(concepts):
            node = facts.get(tax, {}).get(concept)
            if not node: continue
            for unit, pts in node["units"].items():
                for p in pts:
                    if p.get("form") not in FORMS or "start" in p: continue   # balance-sheet items are instants
                    key = (p["end"], unit); cur = best.get(key)
                    if cur is None or rank < cur["rank"] or (rank == cur["rank"] and p["filed"] > cur["filed"]):
                        best[key] = {**p, "rank": rank, "concept": concept, "taxonomy": tax}
        for (end, unit), p in sorted(best.items()):
            out.append({"entity": ent, "cik": cik, "item": item, "period_end": end, "year": int(end[:4]), "value": p["val"], "unit": unit,
                        "concept": p["concept"], "taxonomy": p["taxonomy"], "fallback": int(p["rank"] >= 2), "form": p["form"],
                        "accession": p["accn"], "filed": p["filed"], "fetched": today})
    print(f"{ent:16s} {len(out) - n0} rows", flush=True); time.sleep(0.2)
with open("tables/src/r7_controls_extraction.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(len(out), "rows written")
