#!/bin/bash
# brew_check.sh — does Homebrew's main cask tap still offer casks that fail Gatekeeper?
echo "# $(date '+%Y-%m-%d %H:%M') · $(brew --version | head -1)"
for c in "$@"; do
  brew info --cask --json=v2 "$c" 2>/dev/null | python3 -c "
import json,sys; d=json.load(sys.stdin)['casks'][0]
print(f\"{d['token']}: disabled={d.get('disabled')} disable_date={d.get('disable_date')} disable_reason={d.get('disable_reason')}\")" || echo "$c: (not found)"
done
