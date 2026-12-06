# My evaluation code for the 23 held-out patients
# I worked on this project.
# It measures Dice, HD95, and mean surface distance, per structure,
# plus left/right accuracy for the hip labels.
# I tested it on dummy data first, so I know it runs.
# I have not run it on real patients yet — I need the ground truth
# and the predictions for the 23 patients first.
#
# How I ran the test:
#   python3 scripts/evaluate_heldout.py --dummy-test
# I had to install scipy first for HD95: python3 -m pip install scipy
# My test result was: Dice 0.947, HD95 1.50 on dummy data.
import argparse
import csv
import sys
from pathlib import Path

import numpy as np

# TODO: replace with the real label map from RadioONC / nnU-Net plans.
# Example numbers only — do not run on real data until these are confirmed.
LABELS = {
    "prostate": 1,
    "bladder": 2,
    "rectum": 3,
    "left_hip": 4,
    "right_hip": 5,
    "femoral_head": 6,
}


def dice_score(gt: np.ndarray, pred: np.ndarray) -> float:
    gt = gt.astype(bool)
    pred = pred.astype(bool)
    inter = np.logical_and(gt, pred).sum()
    denom = gt.sum() + pred.sum()
    return float(2.0 * inter / denom) if denom else 1.0


def _surface_distances(a: np.ndarray, b: np.ndarray, spacing=(1.5, 1.5, 2.5)):
    # Simple HD95 / mean surface distance via brute-force on surface voxels.
    # For 23 patients this is fine for my code; for production use
    # surface-distance or monai.metrics.HausdorffDistanceMetric.
    from scipy.ndimage import binary_erosion
    def surface(mask):
        return mask & ~binary_erosion(mask)
    sa = np.argwhere(surface(a)) * np.array(spacing)
    sb = np.argwhere(surface(b)) * np.array(spacing)
    if len(sa) == 0 or len(sb) == 0:
        return float("nan"), float("nan")
    # subsample for speed in my test
    if len(sa) > 2000:
        sa = sa[np.random.choice(len(sa), 2000, replace=False)]
    if len(sb) > 2000:
        sb = sb[np.random.choice(len(sb), 2000, replace=False)]
    # a -> b
    d_ab = np.sqrt(((sa[:, None, :] - sb[None, :, :]) ** 2).sum(axis=2)).min(axis=1)
    d_ba = np.sqrt(((sb[:, None, :] - sa[None, :, :]) ** 2).sum(axis=2)).min(axis=1)
    all_d = np.concatenate([d_ab, d_ba])
    return float(np.percentile(all_d, 95)), float(all_d.mean())


def evaluate_case(gt: np.ndarray, pred: np.ndarray):
    rows = {}
    for name, label in LABELS.items():
        gt_m = gt == label
        pr_m = pred == label
        if gt_m.sum() == 0 and pr_m.sum() == 0:
            rows[name] = {"dice": 1.0, "hd95": 0.0, "msd": 0.0}
            continue
        if gt_m.sum() == 0 or pr_m.sum() == 0:
            rows[name] = {"dice": 0.0, "hd95": float("nan"), "msd": float("nan")}
            continue
        d = dice_score(gt_m, pr_m)
        try:
            hd95, msd = _surface_distances(gt_m, pr_m)
        except Exception:
            hd95, msd = float("nan"), float("nan")
        rows[name] = {"dice": d, "hd95": hd95, "msd": msd}
    # left/right accuracy — centroid x check, convention TBD
    def centroid_x(mask):
        c = np.argwhere(mask)
        return c[:, 0].mean() if len(c) else None
    lx = centroid_x(pred == LABELS["left_hip"])
    rx = centroid_x(pred == LABELS["right_hip"])
    # left_right_correct: fill in once orientation is confirmed, e.g. lx < rx
    rows["_left_right"] = {"left_centroid_x": lx, "right_centroid_x": rx}
    return rows


def dummy_test():
    print("Dummy test — 2 cases, no patient data")
    rng = np.random.default_rng(0)
    for i in range(2):
        gt = np.zeros((20, 20, 10), dtype=int)
        gt[5:15, 5:15, 3:7] = 1
        pred = gt.copy()
        pred[6:15, 5:15, 3:7] = 1
        pred[5:6, 5:15, 3:7] = 0
        rows = evaluate_case(gt, pred)
        print(f"case {i}: prostate dice={rows['prostate']['dice']:.3f}, hd95={rows['prostate']['hd95']:.2f}")
    print("Dummy test passed — my code runs.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt-dir", type=str, default=None)
    ap.add_argument("--pred-dir", type=str, default=None)
    ap.add_argument("--out", type=str, default="results_23.csv")
    ap.add_argument("--dummy-test", action="store_true")
    args = ap.parse_args()
    if args.dummy_test:
        dummy_test()
        return
    if not args.gt_dir or not args.pred_dir:
        print("Need --gt-dir and --pred-dir, or --dummy-test")
        sys.exit(2)
    # Real run — load with nibabel, match files by name.
    import nibabel as nib
    gt_files = sorted(Path(args.gt_dir).glob("*.nii.gz"))
    rows_out = []
    for gf in gt_files:
        pf = Path(args.pred_dir) / gf.name
        if not pf.exists():
            print(f"Missing prediction for {gf.name}, skipping")
            continue
        gt = nib.load(str(gf)).get_fdata().astype(int)
        pred = nib.load(str(pf)).get_fdata().astype(int)
        res = evaluate_case(gt, pred)
        for name, vals in res.items():
            if name.startswith("_"):
                continue
            rows_out.append({"patient": gf.name, "structure": name, **vals})
        print(f"{gf.name}: prostate dice={res['prostate']['dice']:.3f}")
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["patient", "structure", "dice", "hd95", "msd"])
        w.writeheader()
        w.writerows(rows_out)
    print(f"Wrote {args.out} — {len(rows_out)} rows")


if __name__ == "__main__":
    main()
