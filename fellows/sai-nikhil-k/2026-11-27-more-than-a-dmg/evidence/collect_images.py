#!/usr/bin/env python3
"""collect_images.py — file the reel's six pictures into images/src/ with sidecars.

Sources (all taken 2026-12-01 on Sai's Mac, macOS 27.0.1, with his permission):
  mac_dialog / mac_openanyway  real macOS screens. Gavia 0.6.0's own app had already
      been approved on this Mac, so macOS no longer warns about it; the warning was
      raised by a COPY of 0.6.0 re-signed ad hoc (same kind of signature, one extra
      text file, so a new code hash), with a quarantine flag like a browser download,
      launched with GAVIA_DATA_DIR pointing at a scratch folder. Cropped to the dialog
      and to the Security rows, so nothing else on the screen is shown. The full-screen
      captures were deleted.
  gh_release        github.com release page v0.6.0, headless Chromium
  tauri_sign / tauri_store  v2.tauri.app docs (MIT), Playwright + Chromium 1155
  gavia_updates     reused real 0.3.1 Settings frame (2026-11-20 reel's sidecar travels)
usage: python3 evidence/collect_images.py <shots dir>
"""
import hashlib, json, shutil, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
SRC = HERE / "images" / "src"
SHOTS = Path(sys.argv[1])
SRC.mkdir(parents=True, exist_ok=True)


def save(slug, im, meta):
    p = SRC / f"{slug}.png"
    im.save(p)
    meta.update(file=p.name, size=list(im.size), sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    (SRC / f"{slug}.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
    print(f"  {slug:15} {im.size[0]}x{im.size[1]}")


MAC = ("real screenshot, macOS 27.0.1 (26A434), screencapture -x on the built-in Retina display, "
       "2026-12-01 14:2x; raised by an ad-hoc re-signed copy of Gavia 0.6.0 with a quarantine flag "
       "(this Mac had already approved the original build)")
save("mac_dialog", Image.open(SHOTS / "dialog.png").convert("RGB"),
     {"what": "macOS Gatekeeper alert: “Gavia” Not Opened — Apple could not verify “Gavia” is free of "
              "malware that may harm your Mac or compromise your privacy. [Move to Trash] [Done]",
      "how": MAC, "crop": "inside the alert's edge; nothing outside the alert",
      "license": "screenshot of macOS UI, used for commentary"})
save("mac_openanyway", Image.open(SHOTS / "openanyway.png").convert("RGB"),
     {"what": "System Settings › Privacy & Security › Security: Allow applications from “App Store & Known "
              "Developers”; “Gavia” was blocked to protect your Mac. [Open Anyway]",
      "how": MAC + "; opened with x-apple.systempreferences:com.apple.settings.PrivacySecurity.extension?Security",
      "crop": "the Security rows only (no sidebar, no account name)",
      "license": "screenshot of macOS UI, used for commentary"})
rel = Image.open(SHOTS / "release.png").convert("RGB").crop((180, 455, 2260, 1885))
save("gh_release", rel, {"what": "GitHub release page for Gavia v0.6.0: the 12 assets, incl. Gavia_0.6.0_aarch64.dmg",
                         "url": "https://github.com/nikhil-kunapareddy/gavia/releases/tag/v0.6.0",
                         "how": "Remotion's chrome-headless-shell, 1400x1000 @2x, 2026-12-01",
                         "license": "Sai's own public repo page"})
for slug, url, what in (("tauri_sign", "https://v2.tauri.app/distribute/sign/macos/",
                         "Tauri v2 docs, macOS Code Signing: the Notarization section"),
                        ("tauri_store", "https://v2.tauri.app/distribute/app-store/",
                         "Tauri v2 docs, App Store: Info.plist and the App Sandbox entitlements")):
    im = Image.open(SHOTS / f"{slug}.png").convert("RGB").crop((700, 1180, 2190, 2000))
    save(slug, im, {"what": what, "url": url, "how": "Playwright 1.50.1 + Chromium 1155, 1400x1000 @2x, 2026-12-01",
                    "license": "tauri-apps/tauri-docs, MIT License (Tauri Programme within the Commons Conservancy)"})
u = HERE.parent / "2026-11-20-seven-versions-one-loon" / "images" / "src"
shutil.copy(u / "v031_updates.png", SRC / "gavia_updates.png")
meta = json.loads((u / "v031_updates.json").read_text())
save("gavia_updates", Image.open(SRC / "gavia_updates.png").convert("RGB"),
     {"what": "Gavia's own updater switch in Settings (real app, 0.3.1)", "reused_from":
      "weekly_updates/2026-11-20-seven-versions-one-loon/images/src/v031_updates.png", "original": meta,
      "license": meta.get("license")})
