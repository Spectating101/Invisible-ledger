#!/usr/bin/env bash
# Reruns every script behind the thesis tables and checks that each output is the same as the committed one (5 Nov 2026).
#
# Run from anywhere:   bash research/option_space_2026-10-01/rerun_all_tables.sh
# Takes about 5 minutes. Uses the thesis Python environment /home/phyrexian/.venvs/thesis if it exists (or the python named in $PYTHON):
# the thesis numbers were made with numpy 2.5.4, pandas 3.1.0, scipy 1.18.1 and statsmodels 0.15.0, and the wild-bootstrap p-values that use
# random draws (seeded) can move in the fourth decimal under other versions (5 Nov: numpy 2.4.2 moved one appendix cell from 0.109 to 0.108).
#
# It works in a throwaway copy of the repository (a git worktree of the last commit), so your own files are never changed.
# The scripts that need the licensed BPS survey files and LSEG market values read them from _local/licensed_data on this
# machine; if those files are missing, those scripts are skipped and the summary says so.
# At the end it prints one line per output file that differs from the committed version (numbers are compared with a
# tolerance of one part in a billion, far below anything printed in the thesis), the claims-ledger results, and a verdict.
# What a pass shows: every table script ran, every output it writes equals the committed version, and the claims ledgers (which
# check the numbers stated in the text) pass. What it does not show: that each number typed into the thesis tables equals its
# output. That was checked cell by cell on 5 Nov 2026 (Codex for Tables 1 to 6 and the appendix, Claude for Tables 8, C4 and C9);
# redo that check after any change to a table. The script exits with status 1 if anything fails, is skipped or cannot be compared.
#
# Which table comes from which script:
#   Table 1                  build_numbers.py
#   Tables 2, 3, 4 and C2    kong_regressions.py, controls_cols23_4nov.py, baseline_applied_3nov.py, panelb_controls_4nov.py
#   Table 5, B2, B3, C5      kong_sample_verified_29oct.py, kong_tables_28oct.py (World Bank series in sources/kong_sample_trace)
#   Table 6 and C7           baseline_applied_3nov.py
#   Table 7                  build_numbers.py (published BPS statistics), h2_coverage_adjusted.py, bps_rise_accounting.py
#   Table 8                  h1_controls_h2_province.py with the 2023 and 2024 survey files (licensed)
#   Tables B1, C1            h1_simple_change.py, h1_simple_checks_29oct.py
#   Table C3                 h1_controls_h2_province.py (part A), h1_slope_randomization.py
#   Table C4                 m1_simple_change.py with the LSEG market values (licensed)
#   Table C6                 take_rate_bounds_3nov.py
#   Table C8                 h1_within_platform.py
#   Table C9                 h2_province_sales_regression.py with the 2021 and 2023 survey files (licensed)
#   Figure 6, Section 5.5    bps_descriptives.py, bps_microdata_tests.py, bps_frame_check.py (licensed)
set -uo pipefail
ROOT=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
LIC="$ROOT/_local/licensed_data"
F21="$LIC/bps_silastik/716 Survei E-commerce 2021/survei_ecommerce_2021.dbf"
F23="$LIC/bps_silastik/Data/ecom2023.dbf"
F24="$LIC/bps_silastik/e_commerce2024.dbf"
MCAP="$LIC/lseg/mcap_reporting_ccy.csv"
TMP=$(mktemp -d); W="$TMP/copy"; LOGS="$TMP/logs"; mkdir -p "$LOGS"
cleanup() { git -C "$ROOT" worktree remove --force "$W" >/dev/null 2>&1; git -C "$ROOT" worktree prune; rm -rf "$TMP"; }
trap cleanup EXIT
git -C "$ROOT" worktree add --detach "$W" HEAD >/dev/null 2>&1 || { echo "could not make a working copy (git worktree)"; exit 1; }
echo "Working copy of commit $(git -C "$W" log --oneline -1)"
cd "$W/research/option_space_2026-10-01"
VENV=/home/phyrexian/.venvs/thesis/bin/python
PY="${PYTHON:-$([ -x "$VENV" ] && echo "$VENV" || echo python3)}"
VERS=$("$PY" -c "import numpy, pandas, scipy, statsmodels; print(numpy.__version__, pandas.__version__, scipy.__version__, statsmodels.__version__)" 2>/dev/null)
echo "Python: $PY (numpy, pandas, scipy, statsmodels: $VERS)"
if [ "$VERS" != "2.5.4 3.1.0 1.18.1 0.15.0" ]; then
  echo "NOTE: these are not the versions that made the thesis numbers (2.5.4 3.1.0 1.18.1 0.15.0); bootstrap p-values may differ in the fourth decimal."
fi
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
failed=(); skipped=()
run() {
  local name="$1"; shift
  printf '  %-34s' "$name"
  local s=$(date +%s)
  if "$PY" "$@" > "$LOGS/$name.log" 2>&1; then echo "ok ($(( $(date +%s) - s ))s)"
  else echo "FAILED (last lines below)"; tail -4 "$LOGS/$name.log" | sed 's/^/      /'; failed+=("$name"); fi
}
echo; echo "1. Scripts that use committed data only"
run build_numbers               build_numbers.py
run kong_regressions            kong_regressions.py
run baseline_applied_3nov       baseline_applied_3nov.py
run controls_cols23_4nov        controls_cols23_4nov.py
run panelb_controls_4nov        panelb_controls_4nov.py
run kong_tables_28oct           kong_tables_28oct.py
run kong_sample_verified_29oct  kong_sample_verified_29oct.py
run h1_simple_change            h1_simple_change.py
run h1_simple_checks_29oct      h1_simple_checks_29oct.py
run h1_slope_randomization      h1_slope_randomization.py
run h1_within_platform          h1_within_platform.py
run take_rate_bounds_3nov       take_rate_bounds_3nov.py
run table_glance_2nov           table_glance_2nov.py
run h2_coverage_adjusted        h2_coverage_adjusted.py
run bps_rise_accounting         bps_rise_accounting.py

echo; echo "2. Scripts that use the licensed files on this machine"
if [ -f "$F21" ] && [ -f "$F23" ] && [ -f "$F24" ]; then
  run bps_microdata_tests          bps_microdata_tests.py --f2021 "$F21" --f2023 "$F23" --f2024 "$F24"
  run bps_descriptives             bps_descriptives.py --f2021 "$F21" --f2023 "$F23" --f2024 "$F24"
  run bps_frame_check              bps_frame_check.py --f2023 "$F23" --f2024 "$F24"
  run h1_controls_h2_province      h1_controls_h2_province.py --f2023 "$F23" --f2024 "$F24"
  run h2_province_sales_regression h2_province_sales_regression.py --f2021 "$F21" --f2023 "$F23"
else
  echo "  BPS survey files not found in $LIC/bps_silastik: Tables 8 and C9 and the Section 5.5 numbers are skipped"
  skipped+=("BPS survey scripts (Tables 8, C9)")
  run h1_controls_h2_province      h1_controls_h2_province.py
fi
if [ -f "$MCAP" ]; then run m1_simple_change m1_simple_change.py "$MCAP"
else echo "  LSEG file not found: Table C4 is skipped"; skipped+=("m1_simple_change (Table C4)"); fi

echo; echo "3. Outputs compared with the committed versions"
"$PY" - "$W" <<'PY'
import sys, subprocess, json, io, math
W = sys.argv[1]
status = subprocess.run(["git", "-C", W, "status", "--porcelain", "--untracked-files=all"], capture_output=True, text=True).stdout.splitlines()
changed = [l[3:] for l in status if l.startswith(" M")]
deleted = [l[3:] for l in status if l.startswith(" D")]
new_files = [l[3:] for l in status if l.startswith("??") and "/tables/" in l]
def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        return a == b or (math.isnan(a) and math.isnan(b)) or abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b
def num(x):
    try: return float(x)
    except ValueError: return x
bad = []
for f in changed:
    old = subprocess.run(["git", "-C", W, "show", "HEAD:" + f], capture_output=True, text=True).stdout
    new = open(W + "/" + f, encoding="utf8", errors="replace").read()
    if f.endswith(".json"):
        try: ok = same(json.loads(old), json.loads(new))
        except ValueError: ok = old == new
    elif f.endswith(".csv"):
        a = [[num(c) for c in r.split(",")] for r in old.splitlines()]; b = [[num(c) for c in r.split(",")] for r in new.splitlines()]
        ok = same(a, b)
    else:   # formatted tables (.md, .txt): compare the numbers they print, so a raw float in a header line cannot flag a table whose printed values are the same
        import re
        tok = lambda s: [num(x) for x in re.findall(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", s.replace("\u2212", "-"))]
        ta, tb = tok(old), tok(new)
        ok = len(ta) == len(tb) and all(same(x, y) for x, y in zip(ta, tb))
        if not ok:
            for la, lb in zip(old.splitlines(), new.splitlines()):
                if la != lb and not (len(tok(la)) == len(tok(lb)) and all(same(x, y) for x, y in zip(tok(la), tok(lb)))): print("      was: " + la[:150]); print("      now: " + lb[:150])
    if not ok: bad.append(f)
    print(f"  {'same up to rounding noise' if ok else 'DIFFERENT'}: {f}")
for f in deleted: print(f"  DELETED by a script: {f}"); bad.append(f)
for f in new_files: print(f"  new output, not committed (not compared): {f}")
if not changed and not deleted: print("  every committed output file is byte-identical to the committed version")
open(W + "/../different.txt", "w").write("\n".join(bad))
open(W + "/../compared.ok", "w").write("ok")
PY

echo; echo "4. Claims ledgers (each checks the numbers stated in the thesis against the results)"
ledger_bad=0
for n in 13 14 15 16 17 18 19; do
  out=$("$PY" "claims_ledger_v$n.py" 2>&1 | tail -1)
  printf '  claims_ledger_v%s  %s\n' "$n" "$out"
  echo "$out" | grep -q "FAIL" && ledger_bad=1
  echo "$out" | grep -q "PASS" || ledger_bad=1
done

echo; echo "== Verdict"
diffs=$(cat "$TMP/different.txt" 2>/dev/null)
compared_ok=0; [ -f "$TMP/compared.ok" ] && compared_ok=1
[ $compared_ok -eq 0 ] && echo "The comparison of outputs did not finish, so nothing can be confirmed (see section 3)."
if [ ${#failed[@]} -eq 0 ] && [ -z "$diffs" ] && [ $ledger_bad -eq 0 ] && [ $compared_ok -eq 1 ] && [ ${#skipped[@]} -eq 0 ]; then
  echo "ALL TABLES REPRODUCED: every script ran, every output matches the committed version, every claims ledger passes."
  verdict=0
elif [ ${#failed[@]} -eq 0 ] && [ -z "$diffs" ] && [ $ledger_bad -eq 0 ] && [ $compared_ok -eq 1 ]; then
  echo "NOT COMPLETE: everything that ran was reproduced, but some scripts were skipped (listed below)."
  verdict=1
else
  verdict=1
  [ ${#failed[@]} -gt 0 ] && echo "Scripts that failed: ${failed[*]}"
  [ -n "$diffs" ] && echo "Outputs that differ from the committed version: $diffs"
  [ $ledger_bad -ne 0 ] && echo "A claims ledger reported a FAIL or did not finish (see section 4)."
fi
[ ${#skipped[@]} -gt 0 ] && echo "Skipped (licensed file missing on this machine): ${skipped[*]}"
echo "Your own files were not touched; the working copy is deleted now."
exit $verdict
