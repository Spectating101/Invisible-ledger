"""Figure 5.3 extended to 2025 (11 Dec 2026, Prof. Kong K259: value and transaction counts, 2019-2025). Copy-only variant of the block in
figures/make_figures.py; the main figure is untouched. Extra data, Bank Indonesia as reported by Kontan, 6 Sep 2026 (Deputy Governor
F. Hendarta; a proxy from the four largest e-commerce firms): value 2024 Rp512.06 trillion (first published as Rp487.01), 2025 Rp589.08;
transactions 2024 3.23 billion, 2025 4.22 billion. No official BPS total for 2025 was found.
Run from the repository root with FIG_FONT and FIG_FONT_FILES as in reading/build_yzu_docx.sh."""
import os, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Patch
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[4]
T = ROOT / "research/option_space_2026-10-01/tables/src"
BLUE, ORANGE, INK, INK2, GRID = "#2a78d6", "#eb6834", "#0b0b0b", "#52514e", "#e4e3df"
for f in [q for q in os.environ.get("FIG_FONT_FILES", "").split(":") if q]:
    fm.fontManager.addfont(f)
plt.rcParams.update({"font.size": 10, "font.family": [os.environ.get("FIG_FONT", "Times New Roman"), "DejaVu Sans"], "axes.edgecolor": GRID,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.spines.left": False, "figure.facecolor": "white", "axes.facecolor": "white", "axes.grid": True, "grid.color": GRID,
                     "grid.linewidth": 0.6, "axes.axisbelow": True, "savefig.dpi": 300, "hatch.linewidth": 0.8})
ev = pd.read_csv(T / "ecommerce_value_count_2019_2024.csv")
wdi = pd.read_csv(T / "wdi_extraction.csv"); fx = wdi[(wdi.country == "ID") & (wdi.indicator == "PA.NUS.FCRF")].set_index("year").value
later_value = {2024: 512.06, 2025: 589.08}
later_count = {2024: 3.23, 2025: 4.22}
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.1), gridspec_kw={"width_ratios": [1.2, 1.15]})
for src, col in (("Bank Indonesia", BLUE), ("BPS", ORANGE)):
    d = ev[(ev.source == src) & (ev.measure == "value")].sort_values("year")
    usd = d.value.values * 1e3 / fx.loc[d.year].values
    a.plot(d.year, usd, color=col, lw=2, marker="o", ms=7, mec="white", mew=1.5, zorder=3, label=src)
    for x, v in zip(d.year, usd):
        below = src == "Bank Indonesia" and x == 2024
        a.text(x, v - 3.0 if below else v + 2.4, f"{v:.0f}", ha="center", va="top" if below else "bottom", fontsize=8.5, color=INK)
yrs = sorted(later_value); usd = [later_value[y] * 1e3 / fx.loc[y] for y in yrs]
a.plot(yrs, usd, color=BLUE, lw=2, ls=(0, (3, 2)), marker="o", ms=7, mfc="white", mec=BLUE, mew=1.5, zorder=4, label="Bank Indonesia, 2026 report")
for x, v in zip(yrs, usd): a.text(x, v + 2.4, f"{v:.0f}", ha="center", va="bottom", fontsize=8.5, color=INK)
a.set_xticks(range(2019, 2026)); a.set_xlim(2018.6, 2025.5); a.set_ylim(0, 105); a.set_ylabel("US$ billion"); a.grid(axis="x", visible=False)
a.set_title("A. Online sales value", fontsize=10, color=INK, loc="left", fontweight="bold"); a.legend(loc="upper left", frameon=False, fontsize=8.5, handlelength=3.4, markerscale=0.8)
c = ev[ev.measure == "count"].sort_values("year")
cols = [ORANGE if s.startswith("BPS") else BLUE for s in c.source]
both = set(c.year[c.source.str.startswith("BPS")]) & set(c.year[~c.source.str.startswith("BPS")])
xs = [y + ((-0.21 if s.startswith("BPS") else 0.21) if y in both else 0) for y, s in zip(c.year, c.source)]
b.bar(xs, c.value, width=0.4, color=cols, zorder=3)
for x, y, v in zip(xs, c.year, c.value): b.text(x + (1.6 * (x - y) if y in both else 0) * 0.3, v + 0.08, f"{v:.2f}", ha="center", va="bottom", fontsize=8.5, color=INK)
b.bar(list(later_count), list(later_count.values()), width=0.4, color="white", edgecolor=BLUE, hatch="////", linewidth=1.2, zorder=3)
for x, v in later_count.items(): b.text(x, v + 0.08, f"{v:.2f}", ha="center", va="bottom", fontsize=8.5, color=INK)
b.set_xticks(range(2019, 2026)); b.set_xlim(2018.5, 2025.5); b.set_ylim(0, 6.2); b.set_ylabel("Billion transactions"); b.grid(axis="x", visible=False)
b.set_title("B. Number of transactions", fontsize=10, color=INK, loc="left", fontweight="bold")
b.legend(handles=[Patch(color=BLUE, label="Bank Indonesia"), Patch(facecolor="white", edgecolor=BLUE, hatch="////", label="Bank Indonesia, 2026 report"),
                  Patch(color=ORANGE, label="BPS survey files")], loc="upper left", frameon=False, fontsize=8.5)
for ax in (a, b): ax.tick_params(axis="x", labelsize=8.5)
fig.tight_layout()
for out in (ROOT / "papers/thesis_2026-10/figures_yzu", ROOT / "papers/thesis_2026-10/figures"):
    fig.savefig(out / "fig5_3_value_and_transactions_2025.png", bbox_inches="tight", facecolor="white")
