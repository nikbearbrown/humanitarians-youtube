# My preprocessing demo - Dec 5, 2026
# I worked on this project.
# What I learned: a CT is in HU. Air is -1000, water is 0, bone is high.
# For prostate we only need -100 to 300 HU, then scale to 0-1.
# That is called windowing. I tested it here on a fake CT first,
# so I could check the code works before I use a real CT.
#
# How I ran it:
#   python3 scripts/run_week1_demo.py
# I had to install numpy first: python3 -m pip install numpy

import csv
from pathlib import Path

import numpy as np

OUT_MD = Path(__file__).resolve().parent.parent / "docs" / "preprocessing_demo_2026-12-05.md"
OUT_CSV = Path(__file__).resolve().parent.parent / "docs" / "preprocessing_demo_2026-12-05.csv"


def make_fake_ct(seed=0):
    # fake CT, 256 x 256 x 80, just to test my code
    # I made the values look like a real CT: mostly around 40 HU, with a bright bone part and a dark air part
    rng = np.random.default_rng(seed)
    ct = rng.normal(40, 180, size=(256, 256, 80)).astype(np.float32)
    ct[100:150, 100:150, 30:50] += 400  # bone-like, brighter
    ct[0:50, 0:50, 0:20] -= 800  # air-like, darker
    return ct


def window_ct(arr, low=-100, high=300):
    # my windowing function: clip, then scale to 0-1
    # 0 means -100 HU or darker, 1 means 300 HU or brighter
    clipped = np.clip(arr, low, high)
    return (clipped - low) / (high - low)


def stats(arr):
    return {
        "min": float(arr.min()),
        "max": float(arr.max()),
        "mean": float(arr.mean()),
        "std": float(arr.std()),
    }


def main():
    print("Making a fake CT (256 x 256 x 80)...")
    ct = make_fake_ct()
    print(f"  shape: {ct.shape}")
    print("  target spacing I am working with: 1.5 x 1.5 x 2.5 mm - I still need to check 2.5 vs 2 mm in the config")

    before = stats(ct)
    print(f"  BEFORE: min={before['min']:.1f} HU, max={before['max']:.1f} HU, mean={before['mean']:.1f} HU")

    print("Windowing to -100 to 300 HU, scaling to 0-1...")
    out = window_ct(ct, -100, 300)
    after = stats(out)
    print(f"  AFTER: min={after['min']:.3f}, max={after['max']:.3f}, mean={after['mean']:.3f}")

    print("Writing the report...")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    md = f"""# Preprocessing demo — 2026-12-05

I did this on my laptop, with a fake CT, no patient data.
I wanted to check my preprocessing code works before I use a real CT.

## What I did
- Target resampling: 1.5 x 1.5 x 2.5 mm. I still need to check 2.5 vs 2 mm in the config.
- CT windowing: clip to -100 to 300 HU, scale to 0-1.
- My script: `scripts/run_week1_demo.py`, my function is `window_ct()`.

## My result — fake CT, 256 x 256 x 80
|  | Shape | min | max | mean | std |
|---|---|---|---|---|---|
| Before windowing | 256 x 256 x 80 | {before['min']:.1f} | {before['max']:.1f} | {before['mean']:.1f} | {before['std']:.1f} |
| After windowing (-100..300 HU, 0-1) | 256 x 256 x 80 | {after['min']:.3f} | {after['max']:.3f} | {after['mean']:.3f} | {after['std']:.3f} |

## What I learned
- My windowing code runs and gives values in 0-1, which is what nnU-Net expects.
- Next I will run the same `window_ct()` on a real CT and update this table with real numbers.

## How I ran it
```
python3 scripts/run_week1_demo.py
```
"""
    OUT_MD.write_text(md)
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["stage", "shape", "min", "max", "mean", "std"])
        w.writeheader()
        w.writerow({"stage": "before", "shape": "256x256x80", **{k: f"{v:.2f}" for k, v in before.items()}})
        w.writerow({"stage": "after_windowing", "shape": "256x256x80", **{k: f"{v:.3f}" for k, v in after.items()}})

    print(f"  Wrote: {OUT_MD}")
    print(f"  Wrote: {OUT_CSV}")
    print("Done.")


if __name__ == "__main__":
    main()
