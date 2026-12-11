"""Robustness checks on H2-ENTRY, chosen after seeing its result (PREREGISTRATION.md, 11 Dec 2026). National aggregates and province counts only."""
import json, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "h2_entry_split.py")).read().split("res = {")[0].replace("__file__", repr(os.path.abspath("h2_entry_split.py"))))
out = {}
k0t, k1t = num(a["kategori_p"]), num(b["kategori_p"])
out["rows_in_top_bracket"] = {"2020": int((k0t == 4).sum()), "2022": int((k1t == 4).sum())}
for scen in ("low", "mid", "high"):
    v0, v1 = sales("B", scen)
    a0 = np.where(k0t == 4, np.nan, v0); a1 = np.where(k1t == 4, np.nan, v1)
    c1 = split(a0, a1, w0, w1, new)
    c2 = split(v0, v1, w0, w1, (start1 >= 2020) & (start1 <= 2022))
    out[scen] = {"without_top_bracket": {k: c1[k] for k in ("sales_growth", "extensive_share_of_change")},
                 "2020_starters_as_new": {k: c2[k] for k in ("sales_growth", "extensive_share_of_change")}}
v0, v1 = sales("B", "mid"); p0, p1 = np.array(a["prov"]), np.array(b["prov"])
shares, fell = [], 0
for p in np.intersect1d(p0, p1):
    i, j = p0 == p, p1 == p
    if i.sum() < 30 or j.sum() < 30: continue
    s = split(v0[i], v1[j], w0[i], w1[j], new[j])["extensive_share_of_change"]
    if s is None: fell += 1
    else: shares.append(s)
out["provinces_mid"] = {"sales_rose": len(shares), "sales_did_not_rise": fell, "extensive_below_half": int(sum(s < 0.5 for s in shares)), "median_share": float(np.median(shares))}
json.dump(out, open("tables/h2_entry_checks.json", "w"), indent=1)
print(json.dumps(out, indent=1))
