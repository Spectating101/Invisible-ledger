"""Figures for Chapter 5 of the thesis (13 Oct 2026). Built only from committed tables; no licensed data are read.
Palette: reference categorical slots 1 (blue #2a78d6) and 2 (orange #eb6834), validated on a white surface (CVD dE 24.7, normal 33.6, contrast >= 3:1),
plus neutral grey. Colour is not fixed to one entity across figures; inside each figure a legend or a label names every mark, so colour is never the only
cue. Text is neutral ink. Run from the repository root: python3 papers/thesis_2026-10/figures/make_figures.py"""
import json, os, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
T = ROOT / "research/option_space_2026-10-01/tables"
OUT = pathlib.Path(os.environ.get("FIG_OUT") or pathlib.Path(__file__).resolve().parent)
OUT.mkdir(parents=True, exist_ok=True)
FONTS = pathlib.Path(__file__).resolve().parent / "fonts"
BLUE, ORANGE, GREY, INK, INK2, GRID = "#2a78d6", "#eb6834", "#a3a29d", "#0b0b0b", "#52514e", "#e4e3df"
from matplotlib import font_manager as _fm
for _f in [q for q in os.environ.get("FIG_FONT_FILES", "").split(":") if q]:  # extra font files, e.g. Times New Roman for the YZU build
    _fm.fontManager.addfont(_f)
for _f in FONTS.glob("SourceSerif4-*.ttf"):  # the body font of the reading copies (SIL Open Font License)
    _fm.fontManager.addfont(str(_f))
plt.rcParams.update({"font.size": 10, "font.family": [os.environ.get("FIG_FONT", "Source Serif 4"), "DejaVu Sans"], "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
                     "figure.facecolor": "white", "axes.facecolor": "white", "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "savefig.dpi": 300})

def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", facecolor="white"); plt.close(fig)

# ---- Figure 5.1: the thin slice (2 Dec 2026: the S22 groups of Tables 5.2 to 5.6, Prof. Kong's K270) ---------------------------------------
# International sample: the 26 platforms without Sea (its series holds Shopee Indonesia); Ozon has no pair with both years passing the own-goods rule,
# so 25 here. Indonesian platforms: the six businesses of kong_table4_verified_29oct.csv (Main22), one median per platform over its consecutive years.
f = pd.read_csv(T / "h1_points_vs_log_firms.csv")
f = f.merge(pd.read_csv(T / "h1_simple_change_firms.csv")[["firm", "median_abs_simple_pct"]], on="firm", how="left").rename(columns={"median_abs_simple_pct": "change_pct"})
f = f[(f.group == "Foreign") & (f.firm != "Sea / Shopee")][["firm", "share_kept_pct", "change_points", "change_pct"]].assign(group="International")
k = pd.read_csv(T / "src/kong_table4_verified_29oct.csv"); k = k[k.Main22 == 1].sort_values(["Platform", "Year"])
rows_i = []
for plat, g in k.groupby("Platform"):
    g = g.reset_index(drop=True); tr = g.Revenue / g.TV
    pts = [abs(tr[i] - tr[i - 1]) * 100 for i in range(1, len(g)) if g.Year[i] - g.Year[i - 1] == 1]
    pct = [abs(tr[i] / tr[i - 1] - 1) * 100 for i in range(1, len(g)) if g.Year[i] - g.Year[i - 1] == 1]
    rows_i.append({"firm": plat, "share_kept_pct": tr.median() * 100, "change_points": np.median(pts), "change_pct": np.median(pct), "group": "Indonesia"})
f = pd.concat([f, pd.DataFrame(rows_i)], ignore_index=True)
assert f.change_pct.notna().all() and (f.group == "Indonesia").sum() == 6 and (f.group == "International").sum() == 25
rng = np.random.default_rng(7)
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7), sharey=True)
panels = [("share_kept_pct", "What the platform keeps\n(percent of each sale)", True), ("change_points", "Yearly change in what it keeps\n(percentage points)", False),
          ("change_pct", "Yearly change relative to\nwhat it keeps (percent)", False)]
rows = [("Indonesian (6)", f[f.group == "Indonesia"], ORANGE, 1), ("International (25)", f[f.group == "International"], BLUE, 0)]
for ax, (col, lab, logx) in zip(axes, panels):
    for name, d, c, y in rows:
        jit = y + rng.uniform(-0.16, 0.16, len(d))
        ax.scatter(d[col], jit, s=22, color=c, edgecolor="white", linewidth=0.8, zorder=3)
        m = d[col].median()
        ax.plot([m, m], [y - 0.32, y + 0.32], color=INK, lw=2, zorder=4)
        ax.text(m, y + 0.38, f"median {m:.1f}", ha="center", va="bottom", fontsize=9, color=INK)
    if logx: ax.set_xscale("log"); ax.set_xticks([1, 3, 10, 30, 100]); ax.set_xticklabels(["1", "3", "10", "30", "100"])
    ax.text(0.0, 1.04, "ABC"[list(axes).index(ax)], transform=ax.transAxes, fontsize=11, fontweight="bold", color=INK, ha="left", va="bottom")
    ax.set_xlabel(lab); ax.set_ylim(-0.6, 1.8); ax.set_yticks([0, 1]); ax.tick_params(axis="y", length=0); ax.grid(axis="y", visible=False)
axes[0].set_yticklabels(["International (25)", "Indonesian (6)"])
fig.tight_layout(); save(fig, "fig5_1_thin_slice.png")

# ---- Figure 5.2: Blibli, take rate, incentive rate and wedge, 2022 to 2025 (Prof. Kong K258: a line chart with a bar chart, the platform with the most data) ----
# 2 Dec 2026, after the second reader: Blibli alone, the Indonesian platform with the most years of incentive data inside the sample of Table 5.2 (GoTo
# on-demand 2022-2023 include Vietnam and are outside it; K270). One axis per part (no dual axis): rates as lines above, the wedge as bars below.
# Wedge and take rate from kong_table4_verified_29oct.csv (US$ million, the sample values); incentive rate = incentives / transaction value from
# l_panel.csv (a ratio, so no exchange rate).
lp = pd.read_csv(T / "l_panel.csv")
kk = pd.read_csv(T / "src/kong_table4_verified_29oct.csv")
yrs = [2022, 2023, 2024, 2025]
s = kk[kk.Platform == "Blibli"].set_index("Year").loc[yrs]; l = lp[(lp.firm == "Blibli") & (lp.seg == "3P Retail")].set_index("year").loc[yrs]
take = 100 * s.Revenue / s.TV; inc = 100 * l.I / l.V; wedge = (s.TV - s.Revenue) / 1000
fig, (top, bot) = plt.subplots(2, 1, figsize=(5.2, 4.2), sharex=True, gridspec_kw={"height_ratios": [1.25, 1]})
top.plot(yrs, take, color=ORANGE, lw=2, marker="o", ms=7, mec="white", mew=1.5, zorder=3, label="Take rate")
top.plot(yrs, inc, color=BLUE, lw=2, marker="o", ms=7, mec="white", mew=1.5, zorder=3, label="Incentive rate")
off = 0.025 * 6.5
for x, v1, v2 in zip(yrs, take, inc):      # the higher of the two is labelled above its point, the lower below, so labels never collide
    for v, up in ((v1, v1 >= v2), (v2, v2 > v1)):
        top.text(x, v + (off if up else -off), f"{v:.1f}", ha="center", va="bottom" if up else "top", fontsize=8.5, color=INK)
top.set_ylim(0, 6.5); top.set_ylabel("Percent of\ntransaction value"); top.legend(loc="upper left", frameon=False, fontsize=9); top.grid(axis="x", visible=False)
bot.bar(yrs, wedge, width=0.55, color=GREY, zorder=3)
for x, v in zip(yrs, wedge): bot.text(x, v + wedge.max() * 0.04, f"{v:.1f}", ha="center", va="bottom", fontsize=8.5, color=INK)
bot.set_ylim(0, wedge.max() * 1.3); bot.set_xticks(yrs); bot.set_ylabel("Wedge\n(US$ billion)"); bot.grid(axis="x", visible=False)
fig.tight_layout(); save(fig, "fig5_2_take_rate_incentives_blibli.png")

# ---- Figure 5.3: online sales value and transactions, 2019 to 2024 (Prof. Kong K259: dollar amount and transaction counts) -------------------
# tables/src/ecommerce_value_count_2019_2024.csv: Bank Indonesia's e-commerce value (2019-2024) and BPS's online sales value (2022-2024), in US$ at
# the World Bank's average rate for the year; transactions from the BPS survey files (2020, 2022; the 2024 file asks no such question) and Bank Indonesia (2022 and 2023).
ev = pd.read_csv(T / "src/ecommerce_value_count_2019_2024.csv")
wdi = pd.read_csv(T / "src/wdi_extraction.csv"); fx = wdi[(wdi.country == "ID") & (wdi.indicator == "PA.NUS.FCRF")].set_index("year").value
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw={"width_ratios": [1.35, 1]})
for src, col in (("Bank Indonesia", BLUE), ("BPS", ORANGE)):
    d = ev[(ev.source == src) & (ev.measure == "value")].sort_values("year")
    usd = d.value.values * 1e3 / fx.loc[d.year].values            # Rp trillion -> US$ billion
    a.plot(d.year, usd, color=col, lw=2, marker="o", ms=7, mec="white", mew=1.5, zorder=3, label=src)
    for x, v in zip(d.year, usd): a.text(x, v + 2.2, f"{v:.0f}", ha="center", va="bottom", fontsize=8.5, color=INK)
a.set_xticks(range(2019, 2025)); a.set_ylim(0, 100); a.set_ylabel("US$ billion"); a.grid(axis="x", visible=False)
a.set_title("A. Online sales value", fontsize=10, color=INK, loc="left", fontweight="bold"); a.legend(loc="upper left", frameon=False, fontsize=9)
c = ev[ev.measure == "count"].sort_values("year")
cols = [ORANGE if s.startswith("BPS") else BLUE for s in c.source]
both = set(c.year[c.source.str.startswith("BPS")]) & set(c.year[~c.source.str.startswith("BPS")])   # 4 Dec: 2022 has a bar from each source (Bank Indonesia's 2022 count added)
xs = [y + ((-0.21 if s.startswith("BPS") else 0.21) if y in both else 0) for y, s in zip(c.year, c.source)]
b.bar(xs, c.value, width=0.4, color=cols, zorder=3)
for x, y, v in zip(xs, c.year, c.value): b.text(x + (1.6 * (x - y) if y in both else 0) * 0.3, v + 0.08, f"{v:.2f}", ha="center", va="bottom", fontsize=8.5, color=INK)   # paired bars: nudge each label outward so it clears the neighbouring bar
b.set_xticks(range(2019, 2025)); b.set_xlim(2018.5, 2024.5); b.set_ylim(0, 4.6); b.set_ylabel("Billion transactions"); b.grid(axis="x", visible=False)
b.set_title("B. Number of transactions", fontsize=10, color=INK, loc="left", fontweight="bold")
from matplotlib.patches import Patch
b.legend(handles=[Patch(color=BLUE, label="Bank Indonesia"), Patch(color=ORANGE, label="BPS survey files")], loc="upper left", frameon=False, fontsize=9)
fig.tight_layout(); save(fig, "fig5_3_value_and_transactions.png")

# ---- Figure 5.4: who the extra sellers were ------------------------------------------------------------------------------------------
p = json.load(open(T / "bps_newly_counted_profile.json"))["profile"]
sec = p["sector"]
groups = [("Business opened before 2010", p["business opened"]["before 2010"]["share_of_2022_count_pct"], p["business opened"]["before 2010"]["share_of_beyond_normal_pct"]),
          ("Owner aged 50 or over", p["owner age"]["50 and over"]["share_of_2022_count_pct"], p["owner age"]["50 and over"]["share_of_beyond_normal_pct"]),
          ("Outside Java", p["island"]["outside Java"]["share_of_2022_count_pct"], p["island"]["outside Java"]["share_of_beyond_normal_pct"]),
          ("Food and lodging, or making goods", sec["food and lodging"]["share_of_2022_count_pct"] + sec["making goods"]["share_of_2022_count_pct"],
           sec["food and lodging"]["share_of_beyond_normal_pct"] + sec["making goods"]["share_of_beyond_normal_pct"])]
fig, ax = plt.subplots(figsize=(7.2, 2.9)); y0 = np.arange(len(groups))[::-1]; h = 0.34
ax.barh(y0 + h / 2, [g_[2] for g_ in groups], height=h, color=ORANGE, zorder=3, label="Share of the extra sellers counted in 2023")
ax.barh(y0 - h / 2, [g_[1] for g_ in groups], height=h, color=BLUE, zorder=3, label="Share of all sellers in the 2022 count")
for y, g_ in zip(y0, groups):
    ax.text(g_[2] + 1, y + h / 2, f"{g_[2]:.1f}", va="center", color=INK, fontsize=9.5); ax.text(g_[1] + 1, y - h / 2, f"{g_[1]:.1f}", va="center", color=INK, fontsize=9.5)
ax.set_yticks(y0); ax.set_yticklabels([g_[0] for g_ in groups]); ax.tick_params(axis="y", length=0); ax.grid(axis="y", visible=False)
ax.set_xlim(0, 70); ax.set_xlabel("Percent"); ax.legend(loc="lower left", bbox_to_anchor=(-0.02, 1.0), ncol=1, frameon=False, fontsize=9.5)
fig.tight_layout(); save(fig, "fig5_4_extra_sellers.png")

# ---- Figure 5.5: marketplace use and financial statements --------------------------------------------------------------------------------
d = json.load(open(T / "bps_descriptives.json"))
yrs_m = [2020, 2022, 2023, 2024]; mk = [d["marketplace_share"]["2020"], d["marketplace_share"]["2022"], d["marketplace_share"]["2023"], d["marketplace_share"]["2024_published"]]
yrs_b = [2020, 2022, 2023]; bk = [d["books_share"]["2020"], d["books_share"]["2022"], d["books_share"]["2023"]]
fig, ax = plt.subplots(figsize=(6.2, 3.1))
# the files describe activity in 2020, 2022 and 2023 (rounds of 2021, 2023 and 2024), none describes 2021, so the step from 2020 to 2022 is dashed and the 2021 tick says so
for xs, ys, col, lab in ((yrs_m, mk, BLUE, "Sellers who use a marketplace"), (yrs_b, bk, ORANGE, "Sellers who keep complete financial statements")):
    ax.plot(xs[:2], ys[:2], color=col, lw=2, ls="--", marker="o", ms=7, mec="white", mew=1.5, zorder=2)
    ax.plot(xs[1:], ys[1:], color=col, lw=2, marker="o", ms=7, mec="white", mew=1.5, zorder=3, label=lab)
for x, v in zip(yrs_m, mk):
    up = x == 2023
    ax.text(x, v + (0.8 if up else -0.8), f"{v:.1f}", ha="center", va="bottom" if up else "top", color=INK, fontsize=9.5)
for x, v in zip(yrs_b, bk):
    down = x == 2023
    ax.text(x, v + (-0.8 if down else 0.8), f"{v:.1f}", ha="center", va="top" if down else "bottom", color=INK, fontsize=9.5)
ax.set_xticks([2020, 2021, 2022, 2023, 2024]); ax.set_xticklabels(["2020", "2021\n(no data)", "2022", "2023", "2024"]); ax.set_ylim(10, 28); ax.set_ylabel("Percent of online sellers")
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=2.5, ls="-", label="Sellers who use a marketplace"), Line2D([0], [0], color=ORANGE, lw=2.5, ls="-", label="Sellers who keep complete financial statements")], loc="upper right", frameon=False, fontsize=9.5)
ax.grid(axis="x", visible=False)
fig.tight_layout(); save(fig, "fig5_5_marketplace_and_records.png")
print("ok")
