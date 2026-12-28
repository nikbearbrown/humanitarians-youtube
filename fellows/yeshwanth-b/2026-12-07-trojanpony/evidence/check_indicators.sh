#!/usr/bin/env bash
# Read-only check for the TrojanPony warning signs AIR Research published (26 Nov 2026):
# an .exe next to gup.xml and libcurl.dll inside an add-on folder (~/.claude/skills, ~/.claude/plugins).
# It only lists file names. It runs nothing it finds, deletes nothing and sends nothing anywhere.
set -u
echo "# host: $(uname -sm) · $(date -u +%Y-%m-%dT%H:%MZ)"
for d in "$HOME/.claude/skills" "$HOME/.claude/plugins"; do
  short="~${d#$HOME}"
  if [ -d "$d" ]; then
    n=$(find "$d" -type f \( -iname 'gup.xml' -o -iname 'libcurl.dll' -o -iname '*.exe' \) 2>/dev/null | tee /dev/stderr | wc -l | tr -d ' ')
    echo "$short: $n matches (gup.xml · libcurl.dll · *.exe)"
  else
    echo "$short: folder not present"
  fi
done
# The scale figures as AIR lists them: they must add up to the 487 total.
python3 -c "parts={'skill forks':413,'GTA VI lure + bot forks':51,'hijacked developer repos':20,'AI-app lures':3}; s=sum(parts.values()); print('413 + 51 + 20 + 3 =', s, '(AIR total 487:', 'match)' if s==487 else 'MISMATCH)')"
