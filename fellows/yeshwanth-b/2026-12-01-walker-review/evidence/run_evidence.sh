#!/bin/bash
# Reproduces every OBSERVED claim in the film against Walker origin/main, read-only.
#   bash run_evidence.sh <walker-clone> <scratch-dir>
# The clone is never modified: origin/main is exported with git archive into the scratch dir.
set -uo pipefail
CLONE="$1"; WORK="$2"; OUT="$(cd "$(dirname "$0")" && pwd)"
REV=$(git -C "$CLONE" rev-parse origin/main)
rm -rf "$WORK"; mkdir -p "$WORK/src" "$WORK/pub"
git -C "$CLONE" archive origin/main | tar -x -C "$WORK/src"
{
echo "walker origin/main $REV"
echo "machine: $(uname -sm) · $(sw_vers -productName) $(sw_vers -productVersion)"
echo
echo "== CONTRIBUTING.md:13"; sed -n 13p "$WORK/src/CONTRIBUTING.md"
echo "== engines/godot.md:3"; sed -n 3p "$WORK/src/engines/godot.md"
echo "== asset-gen/tools/requirements.txt"; cat -n "$WORK/src/asset-gen/tools/requirements.txt"
echo "== setup.md:77,81"; sed -n 77p "$WORK/src/setup.md"; sed -n 81p "$WORK/src/setup.md"
echo "== gdd command specs: $(ls "$WORK/src/gdd/commands" | wc -l | tr -d ' ') files"
echo "== tests/ and .github/"; ls -d "$WORK/src/tests" "$WORK/src/.github" 2>&1
echo
echo "== publish all 6 combinations"
for e in godot bevy babylon; do for a in claude codex; do
  (cd "$WORK/src" && ./publish.sh --engine $e --agent $a --out "$WORK/pub/$e-$a" >/dev/null 2>&1); echo "$e-$a rc=$?"
done; done
echo
echo "== Bevy + Claude Code: Godot text in the gdd skill"
B="$WORK/pub/bevy-claude/.claude/skills/gdd"
echo "-- commands/p3.md:6";  sed -n 6p "$B/commands/p3.md"
echo "-- commands/p3.md:14"; sed -n 14p "$B/commands/p3.md"
echo "-- persona.md:112-113"; sed -n 112,113p "$B/persona.md"
echo "-- every published repo, count of lines naming Godot in the gdd skill:"
for d in "$WORK"/pub/*; do n=$(grep -rn "Godot\|GDScript" "$d"/.claude/skills/gdd "$d"/.agents/skills/gdd 2>/dev/null | wc -l | tr -d ' '); echo "$(basename "$d") $n"; done
echo
echo "== unfilled \${TOKEN} placeholders across all 6 published repos (excluding .git)"
n=$(grep -rnoE '\$\{[A-Z_]+\}' "$WORK/pub" --exclude-dir=.git | wc -l | tr -d ' '); echo "total: $n"
echo
echo "== which file the rendering helper fills ENGINE_NAME in (publish.sh)"
grep -n 'render_dir.py\|ENGINE_NAME=' "$WORK/src/publish.sh"
echo
echo "== CPU fallback in rembg_matting.py"; grep -n 'providers=' "$WORK/src/asset-gen/tools/rembg_matting.py"
} > "$OUT/repo.txt" 2>&1

# pip dry-runs, Python 3.14 (Homebrew) and 3.9 (system), fresh venvs
: > "$OUT/pip.txt"
for PYBIN in "$(command -v python3.14 || command -v python3)" /usr/bin/python3; do
  V="$WORK/venv-$(basename "$PYBIN")"; "$PYBIN" -m venv "$V"; "$V/bin/pip" install -q --disable-pip-version-check --upgrade pip >/dev/null 2>&1
  echo "######## $("$V/bin/python" --version) · pip $("$V/bin/pip" --version | cut -d" " -f2) · $(uname -m)" >> "$OUT/pip.txt"
  for pkg in onnxruntime-gpu 'nvidia-cudnn-cu12==9.*' onnxruntime; do
    echo "\$ pip install --dry-run --no-deps '$pkg'" >> "$OUT/pip.txt"
    "$V/bin/pip" install --disable-pip-version-check --dry-run --no-deps "$pkg" >> "$OUT/pip.txt" 2>&1; echo "[exit $?]" >> "$OUT/pip.txt"
  done
done
echo "wrote $OUT/repo.txt $OUT/pip.txt"
