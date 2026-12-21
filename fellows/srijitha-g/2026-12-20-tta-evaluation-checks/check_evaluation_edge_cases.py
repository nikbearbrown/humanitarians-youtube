"""Check evaluation metrics on synthetic edge cases.

This is not patient data. It tests how Dice, HD95, volume difference, and
left/right accuracy behave for perfect, shifted, empty, and swapped masks.
The script writes evaluation_edge_cases.md and evaluation_edge_cases.csv.
"""

import csv
import math
from pathlib import Path

RIGHT = 1
LEFT = 2
WIDTH = 20
HEIGHT = 8


def make_mask(right_x=2, left_x=14):
    mask = [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for y in range(2, 6):
        for x in range(right_x, right_x + 4):
            mask[y][x] = RIGHT
        for x in range(left_x, left_x + 4):
            mask[y][x] = LEFT
    return mask


def empty_mask():
    return [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]


def swap_labels(mask):
    return [
        [LEFT if value == RIGHT else RIGHT if value == LEFT else 0 for value in row]
        for row in mask
    ]


def points(mask, label):
    return {(y, x) for y, row in enumerate(mask) for x, value in enumerate(row) if value == label}


def dice(reference, prediction, label):
    ref = points(reference, label)
    pred = points(prediction, label)
    if not ref and not pred:
        return 1.0
    if not ref or not pred:
        return 0.0
    return 2 * len(ref & pred) / (len(ref) + len(pred))


def boundary(mask_points):
    result = set()
    for y, x in mask_points:
        neighbours = {(y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)}
        if not neighbours.issubset(mask_points):
            result.add((y, x))
    return result


def percentile(values, percent):
    ordered = sorted(values)
    index = math.ceil(percent / 100 * len(ordered)) - 1
    return ordered[max(0, index)]


def hd95(reference, prediction, label):
    ref = boundary(points(reference, label))
    pred = boundary(points(prediction, label))
    if not ref and not pred:
        return 0.0
    if not ref or not pred:
        return None
    distances = []
    for y, x in ref:
        distances.append(min(math.hypot(y - py, x - px) for py, px in pred))
    for y, x in pred:
        distances.append(min(math.hypot(y - ry, x - rx) for ry, rx in ref))
    return percentile(distances, 95)


def centroid_x(mask, label):
    pts = points(mask, label)
    if not pts:
        return None
    return sum(x for _, x in pts) / len(pts)


def left_right_accuracy(reference, prediction):
    if not points(reference, RIGHT) and not points(reference, LEFT):
        return None
    checks = []
    for label in (RIGHT, LEFT):
        ref_x = centroid_x(reference, label)
        pred_x = centroid_x(prediction, label)
        if ref_x is None or pred_x is None:
            checks.append(0.0)
        else:
            checks.append(1.0 if (ref_x < WIDTH / 2) == (pred_x < WIDTH / 2) else 0.0)
    return sum(checks) / len(checks)


def volume_difference_percent(reference, prediction):
    ref_count = sum(value != 0 for row in reference for value in row)
    pred_count = sum(value != 0 for row in prediction for value in row)
    if ref_count == 0:
        return 0.0 if pred_count == 0 else None
    return abs(pred_count - ref_count) / ref_count * 100


def format_number(value):
    return "undefined" if value is None else f"{value:.3f}"


def summarise(name, reference, prediction):
    label_dice = [dice(reference, prediction, label) for label in (RIGHT, LEFT)]
    label_hd95 = [hd95(reference, prediction, label) for label in (RIGHT, LEFT)]
    mean_hd95 = None if any(value is None for value in label_hd95) else sum(label_hd95) / 2
    return {
        "case": name,
        "mean_dice": sum(label_dice) / 2,
        "mean_hd95": mean_hd95,
        "volume_difference_percent": volume_difference_percent(reference, prediction),
        "left_right_accuracy": left_right_accuracy(reference, prediction),
    }


def main():
    reference = make_mask()
    cases = [
        summarise("Perfect prediction", reference, make_mask()),
        summarise("Prediction shifted by 1 voxel", reference, make_mask(3, 15)),
        summarise("Empty prediction", reference, empty_mask()),
        summarise("Empty reference and prediction", empty_mask(), empty_mask()),
        summarise("Left and right labels swapped", reference, swap_labels(reference)),
    ]

    print("Synthetic evaluation edge-case test (not patient data)")
    for row in cases:
        print(
            f"{row['case']}: Dice={row['mean_dice']:.3f}, "
            f"HD95={format_number(row['mean_hd95'])}, "
            f"volume difference={format_number(row['volume_difference_percent'])}%, "
            f"left/right accuracy={format_number(row['left_right_accuracy'])}"
        )

    with Path("evaluation_edge_cases.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(cases[0].keys()))
        writer.writeheader()
        writer.writerows(cases)

    lines = [
        "# Evaluation metric edge-case test",
        "",
        "I used synthetic masks, not patient data, to check how the evaluation metrics behave before using them on held-out patients.",
        "",
        "| Case | Mean Dice | Mean HD95 | Volume difference (%) | Left/right accuracy |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in cases:
        lines.append(
            f"| {row['case']} | {row['mean_dice']:.3f} | "
            f"{format_number(row['mean_hd95'])} | "
            f"{format_number(row['volume_difference_percent'])} | "
            f"{format_number(row['left_right_accuracy'])} |"
        )
    lines.extend(
        [
            "",
            "The perfect prediction gave Dice 1.000 and HD95 0.000. A one-voxel shift reduced Dice and increased HD95. An empty prediction gave Dice 0.000, and HD95 was undefined because there was no predicted boundary to measure. When both masks were empty, Dice was recorded as 1.000 by convention and HD95 as 0.000. Swapping left and right labels gave Dice 0.000 and left/right accuracy 0.000, even though the total volume was unchanged. This shows that volume alone cannot detect a left/right error, so left/right accuracy must be reported separately in the held-out evaluation.",
            "",
        ]
    )
    Path("evaluation_edge_cases.md").write_text("\n".join(lines))
    print("Wrote evaluation_edge_cases.md and evaluation_edge_cases.csv")


if __name__ == "__main__":
    main()
