#!/bin/bash
# sandbox_test.sh — turn on the App Sandbox yourself, before App Review does.
# Takes the released Gavia.app, makes two ad-hoc-signed copies that differ ONLY
# in the sandbox entitlement, opens each for 20 s, and records: does it stay up,
# does it open network connections (the auto-updater checks GitHub at launch),
# and where its library lands.
#
# Both copies get their own bundle id, so neither touches the real Gavia's data
# or WebKit storage; the plain copy is pointed at a scratch folder with
# GAVIA_DATA_DIR. macOS protects the sandboxed copies' containers from rm
# ("Operation not permitted"); remove ~/Library/Containers/ai.humanitarians.gavia.*test
# in Finder afterwards.
#
# usage: bash sandbox_test.sh <Gavia.app copied out of the DMG> <scratch dir>
set -u
SRC="$1"; W="$2"; mkdir -p "$W"
echo "# $(date '+%Y-%m-%d %H:%M') · $(sw_vers -productName) $(sw_vers -productVersion) · $(/usr/libexec/PlistBuddy -c 'Print :CFBundleShortVersionString' "$SRC/Contents/Info.plist")"
cat > "$W/sandbox.entitlements" <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>com.apple.security.app-sandbox</key><true/>
  <key>com.apple.security.files.user-selected.read-only</key><true/>
</dict></plist>
EOF

run() {  # name  bundle-id  entitlements-or-empty  set-GAVIA_DATA_DIR(yes/no)
  local name="$1" id="$2" ent="$3" setdir="$4" app="$W/Gavia-$1.app"
  rm -rf "$app"; ditto "$SRC" "$app"
  /usr/libexec/PlistBuddy -c "Set :CFBundleIdentifier $id" "$app/Contents/Info.plist"
  if [ -n "$ent" ]; then codesign --force --sign - --entitlements "$ent" "$app" 2>/dev/null
  else codesign --force --sign - "$app" 2>/dev/null; fi
  echo "== $name · $id · sandbox entitlement: $(codesign -d --entitlements - "$app" 2>/dev/null | grep -q app-sandbox && echo yes || echo no)"
  rm -rf "$W/$name-data"
  echo "GAVIA_DATA_DIR: $([ "$setdir" = yes ] && echo "$W/$name-data" || echo "(unset: the app picks its default)")"
  if [ "$setdir" = yes ]; then open -n --env GAVIA_DATA_DIR="$W/$name-data" "$app"; else open -n "$app"; fi
  local pid="" up=0 hosts=""
  for i in 1 2 3 4 5; do
    sleep 4
    pid=$(pgrep -f "$app/Contents/MacOS/gavia" | head -1)
    [ -n "$pid" ] && up=$((up+4))
    [ -n "$pid" ] && hosts="$hosts $(lsof -a -i TCP -p "$pid" -n -P 2>/dev/null | awk 'NR>1{print $9}' | sed 's/.*->//')"
  done
  echo "still running after: ${up}s of 20s"
  echo "TCP connections seen: $(echo $hosts | tr ' ' '\n' | grep -c . ) · remote: $(echo $hosts | tr ' ' '\n' | sort -u | tr '\n' ' ')"
  [ -n "$pid" ] && kill "$pid"; sleep 1
  if [ -n "$ent" ]; then
    local c="$HOME/Library/Containers/$id/Data"
    [ "$setdir" = yes ] && echo "library in the outside folder: $([ -e "$W/$name-data/gavia.db" ] && echo yes || echo no)"
    echo "library in container: $([ -e "$c/Library/Gavia/gavia.db" ] && echo "yes (~/Library/Containers/$id/Data/Library/Gavia)" || echo no)"
    echo "container HOME: $(ls -d "$c" 2>/dev/null | sed "s#$HOME#~#")"
  else
    echo "library in GAVIA_DATA_DIR: $([ -e "$W/$name-data/gavia.db" ] && echo yes || echo no)"
  fi
}

# 1. as shipped (no sandbox), pointed at scratch so the real ~/Library/Gavia is left alone
run plain        ai.humanitarians.gavia.plaintest    ""                       yes
# 2. sandboxed, default location: the app's own ~/Library/Gavia, which the sandbox maps into its container
run sandboxed    ai.humanitarians.gavia.sandboxtest  "$W/sandbox.entitlements" no
# 3. sandboxed, told to use a folder OUTSIDE its container (what a custom storage location does)
run outside      ai.humanitarians.gavia.outsidetest  "$W/sandbox.entitlements" yes
echo "== outside, its binary run directly for 8 s to read the error"
rm -rf "$W/outside-data"
GAVIA_DATA_DIR="$W/outside-data" "$W/Gavia-outside.app/Contents/MacOS/gavia" >/dev/null 2>"$W/outside.stderr" &
OP=$!; sleep 8; kill -0 $OP 2>/dev/null && { echo "still running"; kill $OP; } || echo "exited by itself"
grep -m2 -E "panicked|Failed to setup" "$W/outside.stderr" | sed "s#$W#<scratch>#g"
grep -m1 "terminating" "$W/outside.stderr"
echo "outside folder created: $([ -e "$W/outside-data" ] && echo yes || echo no)"
echo "== real ~/Library/Gavia last modified: $(stat -f '%Sm' ~/Library/Gavia 2>/dev/null || echo none)"
