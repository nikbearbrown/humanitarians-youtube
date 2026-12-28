"""crop_screens.py — cut the reel's app screens out of capture.py's 2x shots.

Crops only (no retouching): each keeps the result card, its photo with
Gavia's own boxes, and the buttons; page margins and footer go. Writes
images/src/<name>.png + a sidecar with the photo's own credit
(~/Library/Gavia/tests/README.txt) and the capture's sha256.

usage: python3 crop_screens.py <capture dir> <images/src>
"""
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

cap, out = Path(sys.argv[1]), Path(sys.argv[2])
USFWS = "U.S. Fish and Wildlife Service, public domain"
DRONE = "Gavia drone survey, 22 August 2026 (location removed)"
SCREENS = {
    # name: (capture, crop box in capture pixels, photo credit, what it shows)
    "app_home": ("home-light", (120, 0, 2440, 1420), None,
                 "Check an image, Loonet 1.0 selected"),
    "app_loon": ("loon-result-light", (300, 260, 2260, 1670), f"loon_lily_pads.jpg: {USFWS}",
                 "loon_lily_pads.jpg, Loonet 1.0: 1 loon, 85%"),
    "app_batch": ("batch-done-light", (300, 300, 2260, 1220),
                  f"loon_on_nest.jpg, loon_lily_pads.jpg: {USFWS}; drone_two_loons.jpg: {DRONE}; "
                  "no_loon_shoreline.jpg: \"Fish Lake\", BLM Oregon & Washington, public domain",
                  "The four loon samples at once: loons in 3 of 4"),
    "app_iris": ("plant-iris-full-light", (300, 260, 2260, 2150),
                 "yellow_flag_iris.jpg: iNaturalist observation 118291029, CC0",
                 "yellow_flag_iris.jpg, Vegnet 1.0: 2 invasive plants, 95% and 48%"),
    "app_calls": ("audio-result-light", (300, 260, 2260, 1400),
                  "loon_calls.mp3: iNaturalist observation 383513539 (Mount Desert, Maine), CC0",
                  "loon_calls.mp3, looncall 1.0: 2 loon calls, 4 of 8 stretches"),
    "app_drone_vegnet": ("drone-vegnet-light", (300, 260, 2260, 1530), f"drone_two_loons.jpg: {DRONE}",
                         "drone_two_loons.jpg, Vegnet 1.0: 'Common reed' 43% and 30% over open water"),
}

record = json.loads((cap / "capture.json").read_text())["shots"]
for name, (shot, box, credit, what) in SCREENS.items():
    src = cap / f"{shot}.png"
    im = Image.open(src).crop(box)
    im.save(out / f"{name}.png")
    (out / f"{name}.json").write_text(json.dumps({
        "what": what,
        "made_by": "evidence/capture.py (Gavia 0.7.0 interface, aba90fa, browser preview patched to "
                   "return the real Service output in evidence/wire_json.out) + evidence/crop_screens.py",
        "capture": f"{shot}.png", "capture_sha256": record[shot]["sha256"], "crop": box,
        "license": "Gavia interface: AGPL-3.0-only (Sai's own app)",
        "photo_credit": credit,
        "sha256": hashlib.sha256((out / f"{name}.png").read_bytes()).hexdigest(),
    }, indent=2) + "\n")
    print(name, im.size)
