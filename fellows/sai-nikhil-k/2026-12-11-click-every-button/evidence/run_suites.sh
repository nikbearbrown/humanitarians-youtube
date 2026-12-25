#!/usr/bin/env bash
# run_suites.sh — re-run the 15 automated suites from the checklist's
# "Automated" sheet (Gavia-test-checklist-2026-12-14.xlsx), same commands,
# on a fresh clone of github.com/nikhil-kunapareddy/gavia at aba90fa.
# Written for the 2026-12-11 weekly reel ("Click Every Button").
#
# usage: run_suites.sh <clone>      (node_modules copied into <clone>/desktop)
# Prints one line per suite: RESULT | name | command | summary.
set -u
CLONE=$1
D=$CLONE/desktop
T=$D/src-tauri
LOG=$(mktemp -d)

run() {  # run <dir> <name> <command...>
  local dir=$1 name=$2; shift 2
  local out="$LOG/$(echo "$name" | tr ' /' '__').log"
  local t0=$(date +%s)
  (cd "$dir" && "$@") >"$out" 2>&1
  local code=$? t1=$(date +%s)
  local summary
  summary=$(grep -E "Tests +[0-9]+ passed|test result:|skipping" "$out" | sed -E 's/\x1b\[[0-9;]*m//g' | tr -s ' ' | paste -sd ';' -)
  [ -z "$summary" ] && summary="exit $code"
  local result=PASS; [ $code -ne 0 ] && result=FAIL
  echo "$result | $name | $* | $summary | $((t1 - t0)) s"
}

echo "clone: $(git -C "$CLONE" log --oneline -1)"
echo "date: $(date -u +%Y-%m-%dT%H:%M:%SZ)  host: $(uname -m) $(sw_vers -productVersion)"
echo "node $(node --version)  $(cargo --version)"
run "$D" "TypeScript types" npm run typecheck
run "$D" "ESLint" npm run lint
run "$D" "Prettier" npm run format:check
run "$D" "Frontend unit + workflow tests" npm test
run "$T" "Rust unit tests" cargo test --lib
run "$T" "Real loon model export" cargo test --test model
run "$T" "Service end to end" cargo test --test workflow
run "$T" "Settings and storage moves" cargo test --test settings
run "$T" "Shipped sample files vs README" cargo test --test test_files
run "$T" "Vegnet vs Python" cargo test --test plants
run "$T" "Call model, every container" cargo test --test calls
run "$T" "Loon parity vs Python" cargo test --test parity -- --nocapture
run "$T" "Call parity vs Python" cargo test --test call_parity -- --nocapture
run "$T" "Clippy" cargo clippy --all-targets -- -D warnings
run "$T" "rustfmt" cargo fmt --check
echo "logs: $LOG"
