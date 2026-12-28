#!/usr/bin/env bash
# repo_state.sh — the facts the plan rests on, read from Gavia's source at the commit tested.
# usage: bash repo_state.sh ~/Documents/gavia
set -euo pipefail
G="${1:?path to the gavia repo}"
cd "$G"
git fetch -q origin
echo "head $(git rev-parse --short origin/main)  $(git log -1 --format=%ad --date=short origin/main)"
echo "latest_tag $(git describe --tags --abbrev=0 origin/main)"
echo "commits_since_2026-12-14 $(git rev-list --count --since=2026-12-14 origin/main)"
D=desktop
echo "--- Issue #1: any entry makes a folder non-empty (no .DS_Store exception)"
grep -n "let is_empty" -A3 $D/src-tauri/src/storage/mod.rs
echo "ds_store_mentions $(grep -rc 'DS_Store' $D/src-tauri/src | awk -F: '{s+=$2} END {print s}')"
echo "--- Issue #2: Vegnet's confidence cutoff"
grep -n '"name": "Vegnet\|confidence_threshold' $D/src-tauri/resources/models/veg_v1.json
echo "--- Issue #3: the menu's show() never focuses the button"
grep -n "function show()" -A4 $D/src/components/ModelPicker.tsx
echo "--- Issue #5: navigate() never scrolls to the top"
grep -n "function navigate" -A4 $D/src/App.tsx
echo "--- Row 6: narrow-window breakpoint vs the window's minimum width"
grep -n "max-width: 680px" $D/src/index.css
grep -n '"minWidth"' $D/src-tauri/tauri.conf.json
