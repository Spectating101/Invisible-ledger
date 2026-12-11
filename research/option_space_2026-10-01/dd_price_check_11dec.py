"""DD1a post hoc (11 Dec 2026, exploratory): Table C4's simple-change regression with the share-price change as the outcome, and the
market-value change on exactly the same firm-years. Reads licensed/local files; prints coefficients only. Run from research/option_space_2026-10-01."""
import sys, io, contextlib, numpy as np, pandas as pd
B = "../../_local/licensed_data/"
src = open("m1_simple_change.py").read(); head = src[: src.index("main = D[D.group == \"main\"]")]
sys.argv = ["x", B + "lseg/mcap_reporting_ccy.csv"]; ns = {}; exec(head, ns)
D, P, run, wins = ns["D"], ns["P"], ns["run"], ns["wins"]
px = pd.read_csv(B + "yahoo/year_end_close_reporting_ccy.csv", parse_dates=["date"])
px = px[px.date.dt.month == 12].assign(year=lambda d: d.date.dt.year)[["firm", "year", "close"]]
Q = P.merge(px, on=["firm", "year"], how="inner").sort_values(["firm", "year"]); g = Q.groupby("firm").shift(); ok = Q.year - g.year == 1
E = pd.DataFrame({"firm": Q.firm, "year": Q.year, "dPrice": Q.close / g.close - 1})[ok].dropna()
J = D.merge(E, on=["firm", "year"], how="inner"); J = J[J.group == "main"]
def show(label, d):
    r = run(d, label)
    print(f"{label:46s} firms {r['firms']} years {r['firm_years']} | volume {r['b1_volume']:.3f} (SE {r['se_b1']:.3f}) take rate {r['b2_take_rate']:.3f} (SE {r['se_b2']:.3f}) | volume>0 p {r['p_one_sided_b1_gt_0']:.3f} | volume>take p {r['p_one_sided_b1_gt_b2']:.3f}")
show("thesis Table C4 (market value)", D[D.group == "main"])
show("market value, same firm-years as prices", J)
show("SHARE PRICE", J.assign(dlnMV=J.dPrice))
show("market value, same firm-years, clipped 5/95", wins(J))
show("SHARE PRICE, clipped 5/95", wins(J.assign(dlnMV=J.dPrice)))
