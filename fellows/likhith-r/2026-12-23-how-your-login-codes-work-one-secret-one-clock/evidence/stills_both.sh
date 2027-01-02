#!/bin/bash
# stills_both.sh — 25/50/95 % preflight stills for both aspects (one browser, one frame at a time).
cd "$(dirname "$0")/../../../.." || exit 1
source .venv/bin/activate
R=youtube/brutalist/claude-hai-totp
python3 runtime/scripts/remotion_scenes.py $R --stills > $R/evidence/stills16x9.log 2>&1; a=$?
python3 runtime/scripts/remotion_scenes.py $R/vertical --stills > $R/evidence/stills9x16.log 2>&1; b=$?
echo "16:9 exit $a, 9:16 exit $b"; exit $((a + b))
