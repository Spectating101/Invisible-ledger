"""Bounds on the three-platform take rate of Table 5.1 (3 Nov 2026; registered as G2 in PREREGISTRATION.md before this was run).
Shopee Indonesia's revenue is its transaction value times an assumed take rate; Grab Indonesia's transaction value is its revenue over a revenue-to-GMV ratio.
Run from this folder: python3 take_rate_bounds_3nov.py -> tables/take_rate_bounds_3nov.json"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TOK_V, TOK_E = 16.33, 39.296
SHO_V = 21.52
GRAB_V0, GRAB_E = 5.38, 7.895
tok_r = TOK_V / (1 + TOK_E)
grab_r = GRAB_V0 / (1 + GRAB_E)                      # Grab Indonesia revenue implied by Table 5.1
ratio_group = 2359 / 20983                           # Grab company-wide revenue / GMV, 2023 (20-F)
ratio_ondemand = (1194 + 869) / (10173 + 5419)       # Deliveries + Mobility revenue / GMV, 2023 (20-F)
sea_market = 7.9 / 78.5                              # Sea: marketplace revenue / e-commerce GMV, 2023 (6-K, 4 Mar 2024)
sea_total = 9000.8 / 78500                           # Sea: e-commerce revenue / GMV
out = {"inputs": {"tokopedia_revenue": tok_r, "grab_revenue": grab_r, "grab_ratio_group": ratio_group, "grab_ratio_ondemand": ratio_ondemand,
                  "sea_marketplace_rate": sea_market, "sea_ecommerce_rate": sea_total, "grab_gmv_at_group_ratio": grab_r / ratio_group}, "scenarios": []}
for sh_name, sh in (("9 percent", .09), ("10 percent (Table 5.1)", .10), ("Sea marketplace rate", sea_market), ("11.5 percent (Sea e-commerce rate)", .115)):
    for gr_name, gr in (("company-wide ratio (Table 5.1)", ratio_group), ("on-demand ratio", ratio_ondemand)):
        gv = grab_r / gr; V = TOK_V + SHO_V + gv; R = tok_r + SHO_V * sh + grab_r
        out["scenarios"].append({"shopee": sh_name, "grab": gr_name, "total_value": V, "total_revenue": R, "take_rate": R / V, "wedge": V - R, "grab_gmv": gv})
json.dump(out, open("tables/take_rate_bounds_3nov.json", "w"), indent=1)
print(json.dumps(out["inputs"], indent=1))
for s in out["scenarios"]: print(f'{s["shopee"]:36s} {s["grab"]:30s} V={s["total_value"]:.2f} R={s["total_revenue"]:.2f} take={s["take_rate"]:.4f} wedge={s["wedge"]:.2f} grabGMV={s["grab_gmv"]:.2f}')
