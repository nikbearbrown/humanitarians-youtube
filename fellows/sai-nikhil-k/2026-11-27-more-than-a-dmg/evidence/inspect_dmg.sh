#!/bin/bash
# inspect_dmg.sh — what Apple's tools say about a released Gavia DMG, read-only.
# usage: bash inspect_dmg.sh <Gavia_x.y.z_aarch64.dmg>     (macOS; mounts read-only, never opens the app)
set -u
DMG="$1"; MNT="$(mktemp -d)"
echo "# $(date '+%Y-%m-%d %H:%M') · $(sw_vers -productName) $(sw_vers -productVersion) ($(sw_vers -buildVersion))"
echo "# dmg: $(basename "$DMG") · $(stat -f %z "$DMG") bytes · sha256 $(shasum -a 256 "$DMG" | cut -c1-16)…"
hdiutil attach -nobrowse -readonly -noautoopen -mountpoint "$MNT" "$DMG" -quiet
A="$MNT/Gavia.app"
echo "== codesign -dv (the app)";       codesign -dv --verbose=4 "$A" 2>&1 | grep -E "^(Identifier|Format|CodeDirectory|Signature|TeamIdentifier|Timestamp|Authority|Runtime)" ; codesign -dv "$A" 2>&1 | grep -q "Timestamp=" || echo "Timestamp: (none)"
echo "== entitlements";                  codesign -d --entitlements - "$A" 2>&1 | grep -v "^Executable" | head -5; echo "(end)"
echo "== codesign --verify --deep --strict"; codesign --verify --deep --strict "$A" 2>&1 && echo "seal: valid"
echo "== Gatekeeper, the app (spctl -a -t exec)";  spctl -a -vv -t exec "$A" 2>&1
echo "== notarization ticket (stapler validate)"; xcrun stapler validate "$A" 2>&1 | tail -1
echo "== the DMG's own signature";       codesign -dv "$DMG" 2>&1 | head -2
echo "== Gatekeeper, the DMG (spctl -a -t open)"; spctl -a -vv -t open --context context:primary-signature "$DMG" 2>&1
echo "== Info.plist"; /usr/libexec/PlistBuddy -c "Print :CFBundleIdentifier" -c "Print :CFBundleShortVersionString" -c "Print :LSMinimumSystemVersion" "$A/Contents/Info.plist"
echo "== architectures"; lipo -archs "$A/Contents/MacOS/gavia"
hdiutil detach "$MNT" -quiet; rmdir "$MNT"
