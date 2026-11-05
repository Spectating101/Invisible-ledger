"""Figure B1 of the thesis (26 Oct 2026): the Indonesian-platform sample by year. Built only from committed tables (tables/indonesia_panel.csv).
Panel A: the aggregate transaction value of the platforms in the sample each year, with the number of observations. Panel B: the take rate of each platform, and the
aggregate. The aggregate is drawn dashed because it changes with the make-up of the sample (Tokopedia leaves after 2023, GoTo on-demand enters in 2024), so its jump
in 2024 is not a pricing move; each platform's own line is the evidence on pricing.
Same conventions as make_figures.py (env FIG_OUT, FIG_FONT, FIG_FONT_FILES). Run from the repository root: python3 papers/thesis_2026-10/figures/make_fig_indonesia_sample.py"""
import os, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager as _fm

ROOT = pathlib.Path(__file__).resolve().parents[3]
P = pd.read_csv(ROOT / "research/option_space_2026-10-01/tables/indonesia_panel.csv")
OUT = pathlib.Path(os.environ.get("FIG_OUT") or pathlib.Path(__file__).resolve().parent); OUT.mkdir(parents=True, exist_ok=True)
BLUE, ORANGE, GREY, INK, INK2, GRID, GREEN, PLUM = "#2a78d6", "#eb6834", "#a3a29d", "#0b0b0b", "#52514e", "#e4e3df", "#2f8f5b", "#7a4fa3"
for _f in [q for q in os.environ.get("FIG_FONT_FILES", "").split(":") if q]: _fm.fontManager.addfont(_f)
for _f in (pathlib.Path(__file__).resolve().parent / "fonts").glob("SourceSerif4-*.ttf"): _fm.fontManager.addfont(str(_f))
plt.rcParams.update({"font.size": 9, "font.family": [os.environ.get("FIG_FONT", "Source Serif 4"), "DejaVu Sans"], "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "figure.facecolor": "white", "axes.facecolor": "white",
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "savefig.dpi": 300})
yr = P.groupby("year").agg(N=("TV", "size"), TV=("TV", "sum"), R=("Revenue", "sum")); yr["tr"] = 100 * yr.R / yr.TV
fig, (a, b) = plt.subplots(2, 1, figsize=(5.6, 6.0))
a.bar(yr.index, yr.TV / 1000, color=BLUE, width=0.6, zorder=3)
for x, v, n in zip(yr.index, yr.TV / 1000, yr.N): a.text(x, v + 0.8, f"{v:.1f}\n(N = {n})", ha="center", va="bottom", fontsize=8, color=INK)
a.set_ylim(0, (yr.TV / 1000).max() * 1.28); a.set_ylabel("US$ billion"); a.set_title("Panel A. Aggregate transaction value", loc="left", fontweight="bold", fontsize=9.5); a.set_xticks(yr.index)
cols = {"Tokopedia": ORANGE, "Bukalapak": BLUE, "Blibli": GREEN, "GoTo (on-demand)": PLUM}
for name, d in P.groupby("platform"):
    b.plot(d.year, 100 * d.TakeRate, color=cols[name], marker="o", ms=4, lw=1.6, zorder=3, label=name)
b.plot(yr.index, yr.tr, color=INK2, ls="--", lw=1.3, marker="s", ms=3.5, zorder=3, label="Aggregate (changes with the sample)")
b.set_ylabel("Take rate (percent of transaction value)"); b.set_xticks(yr.index); b.set_title("Panel B. Take rate", loc="left", fontweight="bold", fontsize=9.5)
b.legend(frameon=False, fontsize=8, loc="upper left"); b.set_ylim(0, max(yr.tr.max(), 100 * P.TakeRate.max()) * 1.12)
fig.tight_layout(h_pad=2.0); fig.savefig(OUT / "figB1_indonesia_sample.png", bbox_inches="tight", facecolor="white"); plt.close(fig)
print("wrote", OUT / "figB1_indonesia_sample.png")
