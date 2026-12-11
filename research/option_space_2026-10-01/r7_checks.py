"""EXPLORATORY checks (2 Dec 2026), declared before running in PREREGISTRATION.md (R7 checks, K1 to K3).
Reuses the frames, estimators and tests of round7_tables.py on S22. Run from this folder: python3 r7_checks.py -> tables/r7_checks.json"""
import json, numpy as np
src = open("round7_tables.py").read()
exec(src.split("R = {}\nfor v in")[0])          # frames, fit(), t4/t5/moves definitions; nothing is rerun
D = build("S22")
new = ["Age", "lnAssets", "ROA_w", "DebtRatio_w", "TobinQ_w", "CashRatio", "Tangibility"]
ty = ["OnDemand", "Travel", "Freelance", "Resale", "Payments"]
out = {"K1": {}, "K2": {}, "K3": {}}
for y in ("lnWedge_w", "EcoRatio_w", "TakeRate_w"):
    for lab, fe in (("(7) no FE", ()), ("(8) year FE", ("year",))):
        m = fit(D, y, new + ["idn"] + ty, fe=fe, boot="idn"); out["K1"][f"{y}|{lab}"] = {"b": m["coef"]["idn"], "wild": m.get("wild"), "n": m["n"]}
ID = D[D.idn == 1]
for drop in ("Shopee", "GoPay"):
    for y in ("lnWedge_w", "EcoRatio_raw", "TakeRate_raw"):
        m = fit(ID[ID.platform != drop], y, new, boot="Age"); out["K2"][f"Indonesian (1) without {drop}|{y}"] = {"Age": m["coef"]["Age"], "wild": m.get("wild"), "n": m["n"]}
for y in ("lnWedge_w", "EcoRatio_w", "TakeRate_w"):
    for lab, fe in (("(7) no FE", ()), ("(8) year FE", ("year",))):
        m = fit(D[D.platform != "Shopee"], y, new + ["idn"] + ty, fe=fe); out["K2"][f"Pooled without Shopee {lab}|{y}"] = {"idn": m["coef"]["idn"], "n": m["n"]}
# K3: take-rate moves dropping each Indonesian platform, and marketplaces only
base = moves("S22", D); idn = base["indonesian_platforms"]
fm = FM[FM.group != "Indonesia"].set_index("firm").median_abs.drop("Sea / Shopee")
import types
def cmp(a, b):
    g = {"RNG": RNG, "np": np, "stats": stats}
    # same permutation routine as moves(): rebuild by calling moves' inner compare through a tiny wrapper
    a, b = np.asarray(a, float), np.asarray(b, float); pool = np.concatenate([a, b]); n = len(a); B = 200000
    dm, dmed = a.mean() - b.mean(), np.median(a) - np.median(b); two_m = one_md = 0
    for _ in range(B):
        RNG.shuffle(pool); x, y = pool[:n], pool[n:]
        two_m += abs(x.mean() - y.mean()) >= abs(dm) - 1e-12; one_md += np.median(x) - np.median(y) >= dmed - 1e-12
    return {"n_idn": n, "n_intl": len(b), "mean_idn": a.mean(), "mean_intl": b.mean(), "diff_means": dm, "perm_p_two_sided_mean": (two_m + 1) / (B + 1),
            "median_idn": np.median(a), "median_intl": np.median(b), "ratio_medians": np.median(a) / np.median(b), "perm_p_one_sided_median": (one_md + 1) / (B + 1),
            "mannwhitney_p_one_sided": stats.mannwhitneyu(a, b, alternative="greater").pvalue}
for p in idn: out["K3"][f"without {p}"] = cmp([v for k, v in idn.items() if k != p], fm.values)
MKT_INTL = ["Etsy", "Jumia", "Mercado Libre", "Rakuten", "Shopify", "Zalando", "eBay", "BABA", "HEPS", "KSPI", "MOGU", "Ozon", "PDD"]
missing = [m for m in MKT_INTL if m not in fm.index]
out["K3"]["marketplaces only"] = cmp([idn[k] for k in ("Tokopedia", "Blibli", "Bukalapak", "Shopee")], fm[[m for m in MKT_INTL if m in fm.index]].values)
out["K3"]["marketplaces only, without Shopee"] = cmp([idn[k] for k in ("Tokopedia", "Blibli", "Bukalapak")], fm[[m for m in MKT_INTL if m in fm.index]].values)
out["K3"]["_missing_marketplace_names"] = missing

# K5: column (1) of Table 4 dropping each Indonesian platform in turn
T = D.rename(columns={"gV_w": "TVG", "gR_w": "RG"}).assign(gV=lambda d: d.TVG); IDT = T[T.idn == 1]
out["K5"] = {}
for p in sorted(IDT.platform.unique()):
    m = fit(IDT[IDT.platform != p], "RG", ["gV"], boot="gV", null=1.0)
    out["K5"][f"without {p}"] = {"b": m["coef"]["gV"], "n": m["n"], "p_slope_eq_1": m.get("p_slope_eq_1"), "wild": m.get("wild")}

# K6: discount-booking rows (lists from h1_simple_checks_29oct.py)
EXPENSES = ["eBay", "DIBS", "PDD", "MOGU", "BABA", "Rakuten", "Shopify", "Etsy"]
DEDUCTS = ["ACVA", "ASAPQ", "DESP", "EXPE", "GrubHub", "HEPS", "Jumia", "KSPI", "REAL", "SEAT", "Zalando"]
out["K6"] = {"without the 8 that expense discounts": cmp(list(idn.values()), fm[[i for i in fm.index if i not in EXPENSES]].values),
             "only the 11 that deduct discounts": cmp(list(idn.values()), fm[DEDUCTS].values)}

# K8: home-market variables and regulatory events (K164 to K167)
RP = pd.read_csv("tables/regression_panel.csv")
mac = RP.groupby(["market", "year"])[["gdp_growth", "inflation", "household_growth", "policy_rate"]].first().reset_index()
D8 = D.merge(mac, on=["market", "year"], how="left")
KI = pd.read_csv("tables/src/kong_table4_verified_29oct.csv"); KI = KI[KI.Main22 == 1].rename(columns={"Platform": "platform", "Year": "year"})
D8 = D8.merge(KI[["platform", "year", "GDPGrowth", "Inflation", "Unemployment", "CCI", "lnEcomGMV"]], on=["platform", "year"], how="left")
D8["post23"] = ((D8.idn == 1) & (D8.year >= 2023)).astype(float)
MAC = ["gdp_growth", "inflation", "household_growth", "policy_rate"]
out["K8"] = {}
for y in ("lnWedge_w", "EcoRatio_w", "TakeRate_w"):
    for lab, d, extra in (("home-market variables", D8, MAC), ("Indonesia from 2023", D8, ["post23"]), ("years up to 2022", D8[D8.year <= 2022], [])):
        m = fit(d, y, new + ["idn"] + ty + extra, boot="idn")
        out["K8"][f"{lab}|{y}"] = {"idn": m["coef"]["idn"], "wild": m.get("wild"), "n": m["n"], "added": {c: m["coef"][c] for c in extra if c in m["coef"]}}
ID8 = D8[D8.idn == 1]
for mk in ("GDPGrowth", "Unemployment", "CCI", "lnEcomGMV"):
    m = fit(ID8, "TakeRate_raw", new + ["Inflation", mk])
    out["K8"][f"Indonesian (1) TakeRate + Inflation + {mk}"] = {"Age": m["coef"]["Age"], "n": m["n"], "added": {c: m["coef"][c] for c in ("Inflation", mk) if c in m["coef"]}}

# K9: Indonesian columns winsorized as the pooled ones; take-rate moves on platform means (K280)
out["K9"] = {}
for y in ("lnWedge_w", "EcoRatio_w", "TakeRate_w"):
    m = fit(D[D.idn == 1], y, new, boot="Age"); out["K9"][f"Indonesian (1) winsorized|{y}"] = {"Age": m["coef"]["Age"], "wild": m.get("wild"), "n": m["n"]}
im = json.load(open("tables/round7_results.json"))["S22"]["moves"]["check_platform_means_indonesian"]["platform_means"]
xm = json.load(open("tables/r7_platform_mean_moves_intl.json")); xm.pop("Sea / Shopee", None)
out["K9"]["platform means"] = cmp(list(im.values()), list(xm.values()))
# K10 (4 Dec): Indonesian column (1) with the two type dummies (Prof. Kong's K273 read at its anchor, the platform-type rows)
out["K10"] = {}
for y in ("lnWedge_w", "EcoRatio_raw", "TakeRate_raw"):
    m = fit(D[D.idn == 1], y, new + ["OnDemand", "Payments"], boot="Age")
    out["K10"][f"Indonesian (1) with OnDemand and Payments|{y}"] = {"Age": m["coef"]["Age"], "wild": m.get("wild"), "n": m["n"], "added": {c: m["coef"][c] for c in ("OnDemand", "Payments") if c in m["coef"]}, "adj_r2": m.get("adj_r2")}
# K10b (4 Dec): which dummy moves the coefficient on Age in K10 (descriptive)
out["K10b"] = {}
IDN = D[D.idn == 1]
for y in ("lnWedge_w", "EcoRatio_raw", "TakeRate_raw"):
    for lab, d, extra in (("OnDemand alone", IDN, ["OnDemand"]), ("Payments alone", IDN, ["Payments"]), ("without GoTo on-demand", IDN[IDN.OnDemand != 1], [])):
        m = fit(d, y, new + extra, boot="Age"); out["K10b"][f"{lab}|{y}"] = {"Age": m["coef"]["Age"], "wild": m.get("wild"), "n": m["n"]}
# K11 (4 Dec): (a) wild-bootstrap p for the pooled columns without Shopee; (b) Table 5.5 without Ozon (to inform a decision)
out["K11"] = {}
for y in ("lnWedge_w", "EcoRatio_w", "TakeRate_w"):
    for lab, fe in (("(7) no FE", ()), ("(8) year FE", ("year",))):
        m = fit(D[D.platform != "Shopee"], y, new + ["idn"] + ty, fe=fe, boot="idn"); out["K11"][f"Pooled without Shopee {lab}|{y}"] = {"idn": m["coef"]["idn"], "wild": m.get("wild"), "n": m["n"]}
assert "Ozon" in fm.index, list(fm.index)
out["K11"]["moves without Ozon"] = cmp(list(idn.values()), fm.drop("Ozon").values)
out["K11"]["moves without Ozon and without Shopee"] = cmp([v for k_, v in idn.items() if k_ != "Shopee"], fm.drop("Ozon").values)
json.dump(out, open("tables/r7_checks.json", "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
