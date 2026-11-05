"""Figure B1 of the V2 draft (29 Oct 2026): the 22 platform-years of Table 5.6 by year, with Shopee's estimated rows marked.
Her comment asks that the Indonesia platform figure be updated for the extended sample; the earlier figure showed only the 13 platform-years
that rest on neither an estimated share nor a segment outside commerce. Built from research/option_space_2026-10-01/tables/src/kong_table4_verified_29oct.csv.
Same conventions as figures/make_fig_indonesia_sample.py (env FIG_OUT, FIG_FONT, FIG_FONT_FILES). Run from the repository root."""
import os, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager as _fm

ROOT = pathlib.Path(__file__).resolve().parents[3]
P = pd.read_csv(ROOT / "research/option_space_2026-10-01/tables/src/kong_table4_verified_29oct.csv")
P = P[P.Main22 == 1].copy(); assert len(P) == 22
OUT = pathlib.Path(os.environ.get("FIG_OUT") or pathlib.Path(__file__).resolve().parent); OUT.mkdir(parents=True, exist_ok=True)
BLUE, ORANGE, GREY, INK, INK2, GRID, GREEN, PLUM, TEAL = "#2a78d6", "#eb6834", "#a3a29d", "#0b0b0b", "#52514e", "#e4e3df", "#2f8f5b", "#7a4fa3", "#1b9aaa"
for _f in [q for q in os.environ.get("FIG_FONT_FILES", "").split(":") if q]: _fm.fontManager.addfont(_f)
for _f in (ROOT / "papers/thesis_2026-10/figures/fonts").glob("SourceSerif4-*.ttf"): _fm.fontManager.addfont(str(_f))   # same face as the other figures
plt.rcParams.update({"font.size": 9, "font.family": [os.environ.get("FIG_FONT", "Source Serif 4"), "Liberation Serif", "DejaVu Sans"], "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "figure.facecolor": "white", "axes.facecolor": "white",
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "savefig.dpi": 300})
P["est"] = P.Label == "estimated"
yr = P.groupby("year" if "year" in P else "Year").agg(N=("TV", "size"), TV=("TV", "sum"), R=("Revenue", "sum"))
est = P[P.est].groupby("Year").TV.sum().reindex(yr.index, fill_value=0); rep = yr.TV - est
fig, (a, b) = plt.subplots(2, 1, figsize=(5.6, 6.2))
a.bar(yr.index, rep / 1000, color=BLUE, width=0.6, zorder=3, label="Company data")
a.bar(yr.index, est / 1000, bottom=rep / 1000, color=BLUE, alpha=0.35, hatch="///", edgecolor=BLUE, linewidth=0, width=0.6, zorder=3, label="Shopee, estimated")
for x, v, n in zip(yr.index, yr.TV / 1000, yr.N): a.text(x, v + 0.8, f"{v:.1f}\n(N = {n})", ha="center", va="bottom", fontsize=8, color=INK)
a.set_ylim(0, (yr.TV / 1000).max() * 1.30); a.set_ylabel("US$ billion"); a.set_xticks(yr.index)
a.set_title("Panel A. Aggregate transaction value", loc="left", fontweight="bold", fontsize=9.5); a.legend(frameon=False, fontsize=8, loc="upper left")
cols = {"Tokopedia": ORANGE, "Bukalapak": BLUE, "Blibli": GREEN, "GoTo (on-demand)": PLUM, "GoPay": TEAL, "Shopee": GREY}
for name, d in P.groupby("Platform"):
    d = d.sort_values("Year")
    b.plot(d.Year, 100 * d.TakeRate, color=cols[name], marker="o", ms=4, lw=1.6, ls="--" if d.est.all() else "-", zorder=3,
           label=name + (" (estimated)" if d.est.all() else ""))
b.set_ylabel("Take rate (percent of transaction value)"); b.set_xticks(yr.index); b.set_yscale("log")
b.set_yticks([0.5, 1, 2, 5, 10, 20]); b.set_yticklabels(["0.5", "1", "2", "5", "10", "20"])
b.set_title("Panel B. Take rate of each platform (log scale)", loc="left", fontweight="bold", fontsize=9.5)
b.legend(frameon=False, fontsize=7.5, loc="upper left", ncol=2)
fig.tight_layout(h_pad=2.0); fig.savefig(OUT / "figB1_indonesia_sample_v2.png", bbox_inches="tight", facecolor="white"); plt.close(fig)
print("wrote", OUT / "figB1_indonesia_sample_v2.png")
