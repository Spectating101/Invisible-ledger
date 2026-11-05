#!/usr/bin/env bash
# Rebuilds every committed table from committed inputs, then checks the claims ledgers.  Run from anywhere: bash research/option_space_2026-10-01/rebuild_all.sh
# Needs pandas, numpy, scipy, statsmodels (set PYTHONPATH if they live outside the system python).  Takes about 3 minutes (bootstrap steps).
# Network scripts, run once and committed: fetch_wdi.py (World Bank WDI and BIS policy rates) and fetch_total_assets.py (SEC XBRL); tables/src/total_assets_manual.csv was typed from filings (sources in the file).
# NOT rebuilt here (licensed or scratch inputs, see tables/claims_ledger_v2_NOT_REPRODUCIBLE_FROM_REPO.txt): analyst_extrapolation.py, multiples_dispersion.py,
# event_study*.py, v_definition_map.py, timing_table.py's market column; wb_tests.py, wb_crosscountry.py, bps_microdata_tests.py, bps_descriptives.py, bps_frame_check.py, bps_cohort_check.py, bps_h2_cheap_checks.py, bps_newly_counted_profile.py, bps_returning_check.py, gel_checks.py and part5_checks.py
# (licensed microdata; their committed aggregate outputs are checked by claims_ledger_v4.py to v10).
# Also not run here: cap_prediction.py and score_q3_2026.py (scoring after the 3Q26 releases), l_rule_preregistration.py (the registered rule, text only),
# peers_quarterly.py, mmyt_incentives.py and tokopedia_segment.py (built once from the local filing corpus; outputs committed), verify_extraction.py and
# check_rows.py (acceptance checks used when each extraction was made); m1_market_value.py (licensed LSEG market values; its committed
# coefficients are checked by claims_ledger_v12.py), and m1_upgrade.py (22 Oct: the same licensed market values; run on the researcher's machine, selftest with --selftest).  Extraction CSVs in tables/src are the verified inputs (quote-checked when they were made).
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
step() { echo "== $1"; "$PY" "$1"; }
step build_numbers.py          # proposal numbers, test battery, claims_ledger.csv (49 + payment claims)
step l_panel.py                # discount-leverage panel, pre-registered test, rank tests
step growth_decomposition.py   # revenue growth = volume + fee + discount pull-back
step h1_regional_tier.py       # H1 robustness with the regional tier (bootstrap, about 1 minute)
step blibli_discount_split.py
step shopee_quarterly.py
step bps_bridge.py
step bps_scope_digital_goods.py
step asean_ruler_table.py
step h2_malaysia.py
step repricing_split.py
step grab_quarterly.py
step goto_on_demand.py
step claims_ledger_v2.py       # recomputes the 2 Oct headline numbers; prints any CHECK rows
step three_rulers.py           # official household spending vs platform sales vs revenue, by quarter
step yardsticks.py             # Bank Indonesia vs BPS e-commerce
step tax_base_rulers.py        # marketplace tax base under four rulers
step claims_ledger_v3.py       # recomputes the 3 Oct numbers
step publishable_track/spinoff_tests.py   # 29-firm panel (quote-checked extractions) and the spin-off tests
step h1_extended.py            # H1 vs 27 foreign firms, D measure, leave-one-out, exploratory market-income pattern
step h1_thesis_drops.py     # H1 without Ozon and without Zalando (exploratory, for the thesis appendix)
step h1_points_vs_log.py      # take-rate changes in points vs logs (exploratory, 9 Oct)
step consistency_grid.py       # eleven rulers of the online economy
step exhibits.py               # draft exhibits, one per story layer (exhibits/*.png)
step exhibits_v2.py            # revised exhibit set for the arc (9 Oct): thin slice, Tokopedia, who they are, full-year sellers, tax reach
step claims_ledger_v4.py       # recomputes the 3-4 Oct numbers (World Bank results from committed aggregates)
step h1_quarterly.py           # H1 with quarterly pairs (robustness; falsified)
step wedge_split.py            # wedge changes: volume part vs monetization part
step claims_ledger_v5.py       # BPS microdata aggregates, quarterly H1, wedge split
step h1_groundwork.py          # Part 3 groundwork: Grab pricing vs mix, Tokopedia two views, 2023 verdict
step claims_ledger_v6.py       # Part 3 groundwork numbers
step timing_check.py           # exploratory: were 2022-24 swings specific to Indonesian platforms?
step bps_cohort_2024_published.py  # cohort check 2023->2024 from the published 2024 table
step listing_check.py          # exploratory: do take rates swing more in the first years after listing?
step claims_ledger_v7.py       # cheap checks of 8 Oct (timing; BPS cohorts from committed totals; GoTo 2024)
step claims_ledger_v8.py       # linking checks (gel_checks.json, from licensed data)
step part6_checks.py           # Part 6: reach of each 2026 rule (tax by sellers and value; cap within Grab on-demand)
step claims_ledger_v9.py       # Part 6 numbers
step bps_rise_accounting.py    # 2023 seller rise: new entrants vs sellers counted for the first time (exit sensitivity)
step claims_ledger_v10.py      # rise accounting
step rq_closing_checks.py      # sampling noise vs the 2023 surplus (BPS published RSEs); platform channel share of online value
step claims_ledger_v11.py      # closing checks
step wedge_over_time.py        # Objective 1 over time (descriptive)
step claims_ledger_v12.py      # wedge over time; market-value test (coefficients from tables/m1_market_value_results.json)
step h2_coverage_adjusted.py   # H2 with the extra sellers read as wider coverage (exploratory, 16 Oct)
step h1_exact_inference.py     # H1: exact tests, interval for the size of the gap, Sea as regional, drop two, young platforms (exploratory, 22 Oct)
step event_study_panel_check.py # announcement returns on the committed derived panels (exploratory, 22 Oct)
step claims_ledger_v13.py      # H2 coverage scenarios and H1 exact inference
step build_regression_panel.py # platform-year panel in US dollars for Prof. Kong's regressions (25 Oct; inputs committed: WDI, BIS, SEC total assets)
step kong_regressions.py       # summary statistics, correlations, H1 in growth, OLS with clustered errors and wild bootstrap (exploratory, 25 Oct)
step h1_simple_change.py       # H1 take-rate test with the simple percentage change (exploratory, 25 Oct)
step h1_controls_h2_province.py   # 26 Oct: H1 with controls and small-cluster p-values (public data); the province part (B) needs the licensed BPS files and runs only with --f2023 and --f2024 on the researcher's machine
step h1_slope_randomization.py   # 26 Oct: exact randomization test of the slope gap, because the wild bootstrap fails with five treated clusters
step indonesia_determinants.py        # 26 Oct: the Indonesian-platform sample in annual form (Table 5.5, Tables B7 and B8); needs tables/src/indonesia_firm_financials.csv, committed
step indonesia_sample_sensitivity.py   # 27 Oct: Table 5.5 on wider Indonesian samples (Table C10); needs tables/src/indonesia_extra_rows_kong_27oct.csv
# 27 Oct: m1_simple_change.py (Table C11, the market-value test with simple percentage changes) needs the licensed LSEG market values: python3 m1_simple_change.py <mcap_reporting_ccy.csv>; its committed result is read by the ledger
step claims_ledger_v14.py      # numbers of the three scripts above
step kong_tables_28oct.py      # 28 Oct: Prof. Kong's Tables 4 and 5 (24 and 34 platform-years) with the wild-bootstrap row, Tables B7 and B8, Table C10; inputs tables/src/kong_*_27oct.csv
step claims_ledger_v15.py      # numbers of Tables 5.5, 5.6, B7, B8, C10
step claims_ledger_v16.py      # numbers added on 28 Oct: Table 5.3 column (4), exact p-values, the simple-change market-value results
step table_glance_2nov.py      # 2 Nov: display statistics that put the comparison on the table (Panel B medians and stars, TakeRate, means, CountLead); registered as G1
step claims_ledger_v17.py      # numbers of those display statistics
step take_rate_bounds_3nov.py  # 3 Nov: bounds on the three-platform take rate (Table 5.1 text); registered as G2
step effects_per_sd_3nov.py     # 3 Nov: effects per standard deviation (Table 5.6, column 1); registered as G3
step baseline_applied_3nov.py     # 3 Nov: ROA and DebtRatio in Tables 5.4 and 5.5 (registered as G4; applies W2)
step panelb_controls_4nov.py        # 4 Nov: Panel B regression row with ROA and DebtRatio (registered as G5)
step controls_cols23_4nov.py       # 4 Nov: G6, controls in Table 5.4 columns (2) and (3) and ROA and DebtRatio in Table 5.3 (prepared, not in the thesis yet)
step claims_ledger_v18.py      # numbers of those bounds
echo "== ledgers"; "$PY" - <<'PYEOF'
import pandas as pd
for f in ("tables/claims_ledger.csv", "tables/claims_ledger_v2.csv", "tables/claims_ledger_v3.csv", "tables/claims_ledger_v4.csv", "tables/claims_ledger_v5.csv", "tables/claims_ledger_v6.csv", "tables/claims_ledger_v7.csv", "tables/claims_ledger_v8.csv", "tables/claims_ledger_v9.csv", "tables/claims_ledger_v10.csv", "tables/claims_ledger_v11.csv", "tables/claims_ledger_v12.csv", "tables/claims_ledger_v13.csv", "tables/claims_ledger_v14.csv", "tables/claims_ledger_v15.csv", "tables/claims_ledger_v16.csv", "tables/claims_ledger_v17.csv", "tables/claims_ledger_v18.csv"):
    d = pd.read_csv(f); print(f, d.status.value_counts().to_dict())
PYEOF
