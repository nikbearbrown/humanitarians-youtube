#!/bin/bash
# Reproduces every OBSERVED claim in the Walker weekly update, read-only.
#   bash run_evidence.sh <scratch-dir>
# Clones nikbearbrown/walker (main) and the fork branch fix/macos-requirements (PR #2) into the
# scratch dir. Nothing is pushed; no paid API is called (asset_gen.py is read, never run).
set -uo pipefail
WORK="$1"; OUT="$(cd "$(dirname "$0")" && pwd)"
PY=/opt/homebrew/bin/python3.14
rm -rf "$WORK"; mkdir -p "$WORK"
git clone -q https://github.com/nikbearbrown/walker.git "$WORK/main"
git clone -q --branch fix/macos-requirements https://github.com/YeshwanthBalaji0412/walker.git "$WORK/pr"
M="$WORK/main"; P="$WORK/pr"

# ---------- part 1: the fix (PR #2) ----------
{
echo "walker main $(git -C "$M" rev-parse HEAD)"
echo "PR #2 head (YeshwanthBalaji0412:fix/macos-requirements) $(git -C "$P" rev-parse HEAD)"
echo "machine: $(uname -sm) · $(sw_vers -productName) $(sw_vers -productVersion) · $($PY --version)"
echo
echo "== main: asset-gen/tools/requirements.txt"; cat -n "$M/asset-gen/tools/requirements.txt"
echo "== PR: diff against main"; git -C "$P" fetch -q https://github.com/nikbearbrown/walker.git main
git -C "$P" diff --stat FETCH_HEAD HEAD; git -C "$P" diff FETCH_HEAD HEAD
echo
echo "== marker check (packaging.markers)"
"$PY" - "$P/asset-gen/tools/requirements.txt" <<'PYEOF'
import sys, re
from pip._vendor.packaging.markers import Marker  # pip's vendored copy; nothing installed
lines=[l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
for plat in ("Linux","Windows","Darwin"):
    keep=[]
    for l in lines:
        req,_,mk=l.partition(';')
        if not mk.strip() or Marker(mk.strip()).evaluate({"platform_system":plat}):
            keep.append(req.strip())
    gpu=[r for r in keep if re.match(r'(onnxruntime|nvidia)',r)]
    print(f"{plat:8s} -> {', '.join(gpu)}")
PYEOF
} > "$OUT/fix.txt" 2>&1

# before: main's requirements in a fresh venv (the failure Issue #1 reports)
VM="$WORK/venv-main"; "$PY" -m venv "$VM"; "$VM/bin/pip" install -q --disable-pip-version-check --upgrade pip >/dev/null 2>&1
{
echo "\$ pip install -r asset-gen/tools/requirements.txt   (main, fresh venv, $("$VM/bin/python" --version))"
"$VM/bin/pip" install --disable-pip-version-check -q -r "$M/asset-gen/tools/requirements.txt" > "$WORK/pip-main.log" 2>&1; echo "[exit $?]"
grep -E '^ERROR' "$WORK/pip-main.log"
} > "$OUT/main-install.txt" 2>&1

# fresh venv outside the repo, real install of the PR's requirements
V="$WORK/venv"; "$PY" -m venv "$V"; "$V/bin/pip" install -q --disable-pip-version-check --upgrade pip >/dev/null 2>&1
{
echo "\$ pip install -r asset-gen/tools/requirements.txt   (PR head, fresh venv, $("$V/bin/python" --version))"
"$V/bin/pip" install --disable-pip-version-check -q -r "$P/asset-gen/tools/requirements.txt" > "$WORK/pip.log" 2>&1; echo "[exit $?]"
tail -3 "$WORK/pip.log"
echo "\$ pip list | grep -iE 'onnxruntime|nvidia'"; "$V/bin/pip" list 2>/dev/null | grep -iE 'onnxruntime|nvidia'
echo "\$ python -c 'import onnxruntime, rembg, pymatting, google.genai, xai_sdk'"
"$V/bin/python" -c 'import onnxruntime, rembg, pymatting, google.genai, xai_sdk; print("imports OK")'; echo "[exit $?]"
echo "\$ python -c 'import onnxruntime; print(onnxruntime.get_available_providers())'"
"$V/bin/python" -c 'import onnxruntime; print(onnxruntime.get_available_providers())'
echo
echo "== end to end: rembg_matting.py on a generated test image (red circle on green)"
"$V/bin/python" - "$OUT/test-in.png" <<'PYEOF'
import sys; from PIL import Image, ImageDraw
im=Image.new("RGB",(512,512),(40,170,60)); d=ImageDraw.Draw(im); d.ellipse((128,128,384,384),fill=(220,40,40)); im.save(sys.argv[1]); print("wrote test-in.png 512x512")
PYEOF
echo "\$ python rembg_matting.py test-in.png -o test-out.png"
(cd "$WORK" && "$V/bin/python" "$P/asset-gen/tools/rembg_matting.py" "$OUT/test-in.png" -o "$OUT/test-out.png" > "$WORK/rembg.log" 2>&1); echo "[exit $?]"
grep -vE '^\s*$|%\|' "$WORK/rembg.log" | tail -6
"$V/bin/python" - "$OUT/test-out.png" <<'PYEOF'
import sys; from PIL import Image
im=Image.open(sys.argv[1]); print("output mode", im.mode, im.size)
a=im.getchannel("A"); print("corner alpha", a.getpixel((5,5)), "· centre alpha", a.getpixel((256,256)))
PYEOF
} > "$OUT/mac-test.txt" 2>&1

# ---------- part 2: the ledger proposal (main, read only) ----------
{
echo "walker main $(git -C "$M" rev-parse HEAD)"
echo "== gdd/commands/w4.md:27-31"; sed -n 27,31p "$M/gdd/commands/w4.md"
echo "== gdd/commands/w5.md:25-29"; sed -n 25,29p "$M/gdd/commands/w5.md"
echo "== gdd/commands/g1.md:12"; sed -n 12p "$M/gdd/commands/g1.md"
echo
echo "== asset_gen.py: what it knows at call time"
grep -nE '^GEMINI_MODEL|^GROK_MODEL|^VIDEO_MODEL|^GEMINI_COSTS|^GROK_COST|contents.append\(args.prompt\)|ref_path = Path\(args.image\)' "$M/asset-gen/tools/asset_gen.py"
echo "== asset_gen.py: what it reports (result_json)"; sed -n '/^def result_json/,/^$/p' "$M/asset-gen/tools/asset_gen.py"
echo "== asset_gen.py: files it writes besides the asset"; grep -nE '_sidecar_path|\.tripo\.json' "$M/asset-gen/tools/asset_gen.py" | head -3
echo "-- sidecar fields set in cmd_glb"; sed -n '/sidecar = {/,/}/p' "$M/asset-gen/tools/asset_gen.py" | head -6
echo "== asset-gen/SKILL.md:92 (spend)"; sed -n 92p "$M/asset-gen/SKILL.md"
echo "== asset-gen/SKILL.md:96 (output)"; sed -n 96p "$M/asset-gen/SKILL.md"
echo "== asset-gen/SKILL.md:116-124 (hand-kept manifest)"; sed -n 116,124p "$M/asset-gen/SKILL.md"
echo
echo "== searches across asset-gen/ (ledger, prompt/model/license recorded, running total)"
for w in ledger provenance 'total spend' budget license; do printf "%-12s %s\n" "$w" "$(grep -rniI "$w" "$M/asset-gen" | wc -l | tr -d ' ') hits"; done
echo "== open issues/PRs (GitHub API, $(date -u +%FT%TZ))"
curl -s -A evidence-check "https://api.github.com/repos/nikbearbrown/walker/issues?state=all" | "$PY" -c 'import json,sys;[print("#%d %s · %s · %s"%(x["number"],"PR" if "pull_request" in x else "issue",x["state"],x["title"])) for x in json.load(sys.stdin)]'
} > "$OUT/ledger.txt" 2>&1
echo "wrote fix.txt main-install.txt mac-test.txt ledger.txt test-in.png test-out.png"
