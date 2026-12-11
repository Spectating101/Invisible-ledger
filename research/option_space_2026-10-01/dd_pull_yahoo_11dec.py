import os, re, time, pandas as pd, yfinance as yf
base = "/home/phyrexian/Downloads/Invisible-ledger/_local/licensed_data/"
yf.set_tz_cache_location(os.path.expanduser("~/.cache/yfinance"))
m = pd.read_csv(base + "lseg/mcap_reporting_ccy.csv")
firms = m[["firm", "ric", "currency"]].drop_duplicates()
def ticker(ric):
    if ric == "ZALG.DE": return "ZAL.DE"
    if ric.endswith(".JK") or ric.endswith(".T") and ric[0].isdigit(): return ric
    return re.sub(r"\.(O|N|PK)(\^\w+)?$", "", ric)
def december(t):
    h = yf.Ticker(t).history(start="2012-12-01", end="2026-01-06", auto_adjust=False)
    if h is None or not len(h): return None, None
    cur = yf.Ticker(t).history_metadata.get("currency")
    h.index = h.index.tz_localize(None)
    d = h[(h.index.month == 12) & (h.index.day >= 20) & h.Close.notna()]
    return d.groupby(d.index.year).tail(1)[["Close"]], cur
fx = {}
out, missing = [], []
for f, ric, ccy in firms.itertuples(index=False):
    t = ticker(ric)
    try: d, cur = december(t)
    except Exception as e: d, cur = None, str(e)[:80]
    if d is None or not len(d): missing.append((f, t)); continue
    d = d.assign(year=d.index.year, date=d.index.strftime("%Y-%m-%d"))
    if cur != ccy:
        assert cur == "USD", (f, t, cur, ccy)
        if ccy not in fx:
            x, _ = december(f"{ccy}=X"); fx[ccy] = x.assign(year=x.index.year).set_index("year").Close
        d["Close"] = d.Close * d.year.map(fx[ccy])
    out.append(d.dropna(subset=["Close"]).assign(firm=f, ticker=t, close=lambda x: x.Close)[["firm", "date", "close", "ticker"]])
    time.sleep(0.5)
px = pd.concat(out, ignore_index=True)
os.makedirs(base + "yahoo", exist_ok=True); px.to_csv(base + "yahoo/year_end_close_reporting_ccy.csv", index=False)
print("got", px.firm.nunique(), "of", len(firms), "companies,", len(px), "year-end prices")
print("not on Yahoo:", missing)
