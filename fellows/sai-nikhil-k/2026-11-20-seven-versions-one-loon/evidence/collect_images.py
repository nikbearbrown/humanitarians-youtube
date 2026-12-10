#!/usr/bin/env python3
"""collect_images.py — file every picture the reel shows into images/src/, each
with a sidecar saying exactly where it came from.

Three kinds of source:
  1. evidence/capture/<v>/<state>.png — this reel's own headless captures of each
     release's interface (capture.mjs), with REAL Loonet boxes (see capture.mjs).
  2. Real screenshots / recordings of the installed app made for earlier weekly
     reels (0.3.1, 0.4.0, 0.5.0), reused as filed there — their sidecars travel.
  3. The three app icons, read from the repo at each release (git show).

Two 0.3.1 frames come from the 2026-10-02 screen recording; the Settings frame is
cropped to the Detection model / Updates / App version rows so the scratch-folder
path (which contains the Mac user name) is not on screen.

usage: python3 evidence/collect_images.py <gavia clone>      (system python3: Pillow)
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parents[1]
WU = HERE.parent
SRC = HERE / "images" / "src"
CAP = HERE / "evidence" / "capture"
GAVIA = Path(sys.argv[1])
PHOTO = "loon-14.jpg — “Gavia immer”, Jens Freitag, CC BY-SA 4.0 (Wikimedia Commons)"
LIC_APP = "screenshot of AGPL-3.0 software by Humanitarians AI (Sai's own app)"
VERSION = {"v010": "0.1.0", "v020": "0.2.0", "v030": "0.3.0", "v031": "0.3.1",
           "v040": "0.4.0", "v050": "0.5.0", "v060": "0.6.0"}
REF = {"v010": "152e81d (frontend/ + backend/)", "v020": "v0.2.0", "v030": "v0.3.0",
       "v031": "v0.3.1", "v040": "v0.4.0", "v050": "v0.5.0", "v060": "v0.6.0"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def write(slug, im, meta):
    out = SRC / f"{slug}.png"
    im.save(out)
    meta.update({"file": out.name, "size": list(im.size), "sha256": sha(out),
                 "license": meta.get("license", LIC_APP)})
    (SRC / f"{slug}.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
    print(f"  {slug:22} {im.size[0]}x{im.size[1]}  {meta['what'][:70]}")


def capture(slug, v, state, what):
    im = Image.open(CAP / v / f"{state}.png").convert("RGB")
    real = ("its own FastAPI + ONNX backend, running" if v == "v010" else
            "the browser preview, patched to show Gavia's own Rust Detector output for the "
            "photo at this release (evidence/patch_preview.py, detect_one_*.out)")
    write(slug, im, {
        "what": what, "app": f"Gavia {VERSION[v]} interface, {REF[v]}",
        "how": ("headless Chromium 1280x880 @2x, 1 Dec 2026 (evidence/capture.mjs); detections from "
                + real), "photo": PHOTO if "result" in state else None,
        "source": f"evidence/capture/{v}/{state}.png"})


def reuse(slug, reel, name, what, crop=None):
    src = WU / reel / "images" / "src"
    im = Image.open(src / name).convert("RGB")
    meta = json.loads((src / name.replace(".png", ".json")).read_text())
    if crop:
        im = im.crop(crop)
    write(slug, im, {"what": what, "reused_from": f"weekly_updates/{reel}/images/src/{name}",
                     "original": meta, "crop": crop, "license": meta.get("license", LIC_APP)})


def frame(slug, take, t, what, crop=None):
    path = WU / "2026-10-02-refuse-dont-guess" / "ui" / "takes" / take
    out = SRC / f"_{slug}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(path),
                    "-frames:v", "1", str(out)], check=True)
    im = Image.open(out).convert("RGB")
    out.unlink()
    if crop:
        im = im.crop(crop)
    write(slug, im, {
        "what": what, "app": "Gavia 0.3.1, /Applications/Gavia.app",
        "how": (f"frame at {t}s of weekly_updates/2026-10-02-refuse-dont-guess/ui/takes/{take} "
                "(ffmpeg avfoundation screen recording of the real app on Sai's Mac, 2 Oct 2026, "
                "GAVIA_DATA_DIR = a scratch folder)"),
        "photos": "Wikimedia Commons loon photos from that reel (images/src/loon-*.json there)",
        "crop": crop})


def icons():
    ims = []
    for ref, label in (("152e81d", "0.1.0"), ("v0.2.0", "0.2.0"), ("v0.6.0", "0.6.0")):
        path = {"152e81d": "frontend/src-tauri/icons/icon.png"}.get(ref, "desktop/src-tauri/icons/icon.png")
        blob = subprocess.run(["git", "-C", str(GAVIA), "show", f"{ref}:{path}"],
                              capture_output=True, check=True).stdout
        tmp = SRC / f"_icon_{label}.png"
        tmp.write_bytes(blob)
        ims.append((label, ref, path, Image.open(tmp).convert("RGBA"), hashlib.sha256(blob).hexdigest()))
        tmp.unlink()
    S, GAP, PAD, LAB = 512, 150, 60, 120
    W = 3 * S + 2 * GAP + 2 * PAD
    strip = Image.new("RGBA", (W, S + 2 * PAD + LAB), (250, 249, 245, 255))
    d = ImageDraw.Draw(strip)
    f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 64)
    for i, (label, *_rest) in enumerate(ims):
        x = PAD + i * (S + GAP)
        strip.alpha_composite(_rest[2].resize((S, S), Image.LANCZOS), (x, PAD))
        tw = d.textlength(label, font=f)
        d.text((x + (S - tw) / 2, PAD + S + 30), label, font=f, fill=(61, 57, 41))
    write("icons", strip.convert("RGB"), {
        "what": "Gavia's app icon at 0.1.0 (Tauri's placeholder), 0.2.0 (loon) and 0.6.0 (loon in detection corners)",
        "how": "each icon.png read from the repo with git show, composed side by side on the reel's cream",
        "sources": [{"version": l, "ref": r, "path": p, "sha256": h} for l, r, p, _, h in ims],
        "license": "the repo's own icon files (AGPL-3.0 repo); 0.1.0's is Tauri's default app icon, as shipped"})


def main():
    SRC.mkdir(parents=True, exist_ok=True)
    print("flip — the front page of every release")
    for v in VERSION:
        capture(f"home_{v}", v, "home-light", f"Gavia {VERSION[v]}: the Check an image front page, light")
    print("0.1.0")
    capture("v010_result", "v010", "result-light", "Gavia 0.1.0: the result for the loon photo, 89%")
    capture("v010_about", "v010", "about-light", "Gavia 0.1.0: the About page")
    print("0.2.0")
    capture("v020_result_dark", "v020", "result-dark", "Gavia 0.2.0: the same result in the new dark theme")
    capture("v020_settings", "v020", "settings-light", "Gavia 0.2.0: the new Settings page")
    capture("v020_help", "v020", "help-light", "Gavia 0.2.0: the new Help page")
    print("0.3.x — real app, 2 Oct 2026 recordings")
    frame("v031_batch", "batch.mp4", 18.0, "Gavia 0.3.1: checking 14 of 25 photos, with Stop")
    frame("v031_updates", "updates.mp4", 20.0,
          "Gavia 0.3.x Settings: the Updates switch (cropped below the storage path)",
          crop=(520, 1000, 2500, 1640))
    print("0.4.0 — real app (2026-10-30 reel)")
    reuse("v040_audio", "2026-10-30-every-three-seconds", "app_audio_clean_crop.png",
          "Gavia 0.4.0: Check an audio, two loon calls marked in red")
    reuse("v040_audio_home", "2026-10-30-every-three-seconds", "app_audio_home.png",
          "Gavia 0.4.0: the Check an audio page")
    print("0.5.0 — real app (2026-11-06 reel)")
    reuse("v050_plant", "2026-11-06-same-app-new-plants", "app_loosestrife.png",
          "Gavia 0.5.0: Vegnet names purple loosestrife, 97%")
    reuse("v050_menu", "2026-11-06-same-app-new-plants", "app_model_menu.png",
          "Gavia 0.5.0: the new Model menu, Loonet or Vegnet")
    print("0.6.0")
    capture("v060_result", "v060", "result-light", "Gavia 0.6.0: the same result in the new look")
    capture("v050_result", "v050", "result-light", "Gavia 0.5.0: the result before the new look")
    capture("v060_result_dark", "v060", "result-dark", "Gavia 0.6.0: the new look, dark")
    icons()


if __name__ == "__main__":
    main()
