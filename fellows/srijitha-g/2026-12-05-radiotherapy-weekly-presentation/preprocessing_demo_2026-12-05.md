# Preprocessing demo — 2026-12-05

I did this on my laptop, with a fake CT, no patient data.
I wanted to check my preprocessing code works before I use a real CT.

## What I did
- Target resampling: 1.5 x 1.5 x 2.5 mm. I still need to check 2.5 vs 2 mm in the config.
- CT windowing: clip to -100 to 300 HU, scale to 0-1.
- My script: `scripts/run_week1_demo.py`, my function is `window_ct()`.

## My result — fake CT, 256 x 256 x 80
|  | Shape | min | max | mean | std |
|---|---|---|---|---|---|
| Before windowing | 256 x 256 x 80 | -1501.4 | 1268.8 | 36.2 | 200.0 |
| After windowing (-100..300 HU, 0-1) | 256 x 256 x 80 | 0.000 | 1.000 | 0.393 | 0.338 |

## What I learned
- My windowing code runs and gives values in 0-1, which is what nnU-Net expects.
- Next I will run the same `window_ct()` on a real CT and update this table with real numbers.

## How I ran it
```
python3 scripts/run_week1_demo.py
```
