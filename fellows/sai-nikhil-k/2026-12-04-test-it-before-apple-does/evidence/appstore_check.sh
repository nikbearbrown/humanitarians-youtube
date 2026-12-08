#!/bin/bash
# appstore_check.sh — read a released Gavia DMG against the Mac App Store rules
# you can check yourself, before App Review does. Read-only: mounts the DMG,
# never launches the app. Each check names the App Review Guideline it maps to
# (developer.apple.com/app-store/review/guidelines, read 2026-12-07).
# usage: bash appstore_check.sh <Gavia_x.y.z_aarch64.dmg> <gavia git clone at that tag>
set -u
DMG="$1"; SRC="$2"; MNT="$(mktemp -d)"
echo "# $(date '+%Y-%m-%d %H:%M') · $(sw_vers -productName) $(sw_vers -productVersion) ($(sw_vers -buildVersion))"
echo "# dmg: $(basename "$DMG") · $(stat -f %z "$DMG") bytes · sha256 $(shasum -a 256 "$DMG" | cut -c1-16)…"
echo "# source: $(git -C "$SRC" describe --tags) $(git -C "$SRC" rev-parse --short HEAD)"
hdiutil attach -nobrowse -readonly -noautoopen -mountpoint "$MNT" "$DMG" -quiet
A="$MNT/Gavia.app"; BIN="$A/Contents/MacOS/gavia"; P="$A/Contents/Info.plist"
pl() { /usr/libexec/PlistBuddy -c "Print :$1" "$P" 2>/dev/null || echo "(absent)"; }

echo "== 2.4.5(i) sandboxed: com.apple.security.app-sandbox entitlement"
ENT=$(codesign -d --entitlements - "$A" 2>/dev/null)
if echo "$ENT" | grep -q app-sandbox; then echo "sandbox: yes"; else echo "sandbox: no (no entitlements at all: $( [ -z "$ENT" ] && echo yes || echo no))"; fi

echo "== 2.4.5(ii) packaged with Xcode's tools as a signed installer"
echo "shipped as: $(basename "$DMG" | sed 's/.*\.//') ; DMG signed: $(codesign -dv "$DMG" 2>&1 | grep -q 'not signed' && echo no || echo yes)"

echo "== 2.4.5(vii) updates only through the Mac App Store"
echo "updater plugin in binary: $(strings -a "$BIN" | grep -o 'tauri-plugin-updater/[0-9.]*' | head -1)"
echo "update endpoint in binary: $(strings -a "$BIN" | grep -o 'https://github.com/[^ ]*latest.json' | head -1)"
echo "self-replace on macOS (source): $(grep -A2 'fn can_self_update' "$SRC/desktop/src-tauri/src/platform/macos/mod.rs" | grep -E 'true|false' | tr -d ' ')"

echo "== 2.5.2 stays in its container"
echo "default data dir (source): $(grep -A1 'fn default_data_dir' "$SRC/desktop/src-tauri/src/platform/macos/mod.rs" | tail -1 | sed 's/^ *//')"
echo "models inside the bundle: $(ls "$A/Contents/Resources/models" | tr '\n' ' ')"

echo "== 2.5.1 public APIs only"
echo "private frameworks linked: $(otool -L "$BIN" | grep -c PrivateFrameworks)"
echo "linked frameworks: $(otool -L "$BIN" | grep -o '[A-Za-z]*\.framework' | sort -u | tr '\n' ' ')"
echo "tauri macos-private-api feature (source): $(grep -c 'macos-private-api' "$SRC/desktop/src-tauri/Cargo.toml")"

echo "== Info.plist the store reads"
echo "LSApplicationCategoryType: $(pl LSApplicationCategoryType)"
echo "ITSAppUsesNonExemptEncryption: $(pl ITSAppUsesNonExemptEncryption)"
echo "LSMinimumSystemVersion: $(pl LSMinimumSystemVersion)"
echo "architectures: $(lipo -archs "$BIN")"
echo "app size: $(du -sk "$A" | cut -f1) KiB"
hdiutil detach "$MNT" -quiet; rmdir "$MNT"
