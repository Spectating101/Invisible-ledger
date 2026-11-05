"""Fetch annual total liabilities, net income (loss) and equity from SEC XBRL filings for the platforms that file with the SEC (2 Nov 2026).
Why: Prof. Kong (1 Nov 2026, email point 3) asks for the same platform characteristics, debt ratio and total assets among them, in Tables 4 and 5 as in Table 6.
The international panel (tables/regression_panel.csv) holds total assets but no liabilities or net income. This script adds them; it changes no existing file.
Rules, the same as for total assets (fetch_total_assets.py): only annual filings (10-K, 20-F, 40-F and amendments); a year is the calendar year of the fiscal period
end; if a value is reported in several filings the LATEST filing is used. Flow items (net income) keep only facts that cover one year (350 to 380 days).
Net income: ProfitLoss (including non-controlling interests, the thesis's definition of ROA), else NetIncomeLoss, else ProfitLossAttributableToOwnersOfParent.
Liabilities: the tagged 'Liabilities'; if a company does not tag it, assets minus equity (flag 'derived').
Output: tables/src/liab_netincome_extraction.csv. Standard library only. Needs network. Run from this folder: python3 fetch_liab_netincome.py"""
import csv, datetime, json, time, urllib.request
UA = {"User-Agent": "Academic research christstrife@gmail.com"}   # the same contact string as fetch_total_assets.py
CIK = {"Grab on-demand": 1855612, "Etsy": 1370637, "eBay": 1065088, "Jumia": 1756708, "Mercado Libre": 1099590, "Sea / Shopee": 1703399, "Shopify": 1594805,
       "ACVA": 1637873, "ASAPQ": 1653247, "BABA": 1577552, "DESP": 1703141, "DIBS": 1600641, "EXPE": 1324424, "FVRR": 1762301, "GrubHub": 1594109,
       "HEPS": 1850235, "KSPI": 1985487, "MOGU": 1743971, "Ozon": 1822829, "PDD": 1737806, "RBA": 1046102, "REAL": 1573221, "SEAT": 1856031,
       "UPWK": 1627475, "VCSA": 1874944, "YTRA": 1516899}
FORMS = {"10-K", "10-K/A", "20-F", "20-F/A", "40-F", "40-F/A"}
ITEMS = {"assets": ("Assets",), "liabilities": ("Liabilities",),
         "equity": ("StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest", "StockholdersEquity", "Equity"),
         "net_income": ("ProfitLoss", "NetIncomeLoss", "ProfitLossAttributableToOwnersOfParent")}
FLOW = {"net_income"}
today = datetime.date.today().isoformat(); out = []
def days(a, b): return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
for ent, cik in CIK.items():
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: facts = json.load(r)["facts"]
    except Exception as e:
        print(ent, "ERROR", e); continue
    n0 = len(out)
    for item, concepts in ITEMS.items():
        best = {}
        for rank, concept in enumerate(concepts):
            for tax in ("us-gaap", "ifrs-full"):
                node = facts.get(tax, {}).get(concept)
                if not node: continue
                for unit, pts in node["units"].items():
                    for p in pts:
                        if p.get("form") not in FORMS: continue
                        if item in FLOW and not ("start" in p and 350 <= days(p["start"], p["end"]) <= 380): continue
                        key = (p["end"], unit)
                        cur = best.get(key)
                        # concept order is a preference (ProfitLoss first); within one concept the latest filing wins
                        if cur is None or rank < cur["rank"] or (rank == cur["rank"] and p["filed"] > cur["filed"]):
                            best[key] = {**p, "rank": rank, "concept": concept, "taxonomy": tax}
        for (end, unit), p in sorted(best.items()):
            out.append({"entity": ent, "cik": cik, "item": item, "period_end": end, "year": int(end[:4]), "value": p["val"], "unit": unit, "concept": p["concept"],
                        "taxonomy": p["taxonomy"], "form": p["form"], "accession": p["accn"], "filed": p["filed"], "fetched": today})
    print(f"{ent:16s} {len(out) - n0} rows", flush=True); time.sleep(0.2)
with open("tables/src/liab_netincome_extraction.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["entity", "cik", "item", "period_end", "year", "value", "unit", "concept", "taxonomy", "form", "accession", "filed", "fetched"])
    w.writeheader(); w.writerows(out)
print(len(out), "rows written")
