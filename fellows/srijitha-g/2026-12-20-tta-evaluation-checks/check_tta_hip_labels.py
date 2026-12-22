"""Check left/right hip labels during flip test-time augmentation (TTA).

This is a synthetic test, not patient data. It compares three cases:
1. No TTA: the original prediction.
2. Flip TTA without swapping left/right identities when flipping back.
3. Flip TTA with left/right identities swapped when flipping back.

The script writes tta_hip_test.md and tta_hip_test.csv in the current folder.
"""

import csv
from pathlib import Path

RIGHT = 1
LEFT = 2
WIDTH = 20
HEIGHT = 8


def make_mask():
    mask = [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for y in range(2, 6):
        for x in range(2, 6):
            mask[y][x] = RIGHT
        for x in range(14, 18):
            mask[y][x] = LEFT
    return mask


def flip_left_right(mask):
    return [list(reversed(row)) for row in mask]


def swap_left_right(mask):
    swapped = []
    for row in mask:
        new_row = []
        for value in row:
            if value == RIGHT:
                new_row.append(LEFT)
            elif value == LEFT:
                new_row.append(RIGHT)
            else:
                new_row.append(0)
        swapped.append(new_row)
    return swapped


def simulate_flip_tta(original, swap_when_flipping_back):
    """Simulate a model prediction on a left-right flipped image.

    In the flipped image, the anatomical right structure appears on the
    opposite side. A model that labels by image side therefore returns the
    opposite left/right identities in flipped coordinates. Flipping the
    prediction back must also swap the identities to restore anatomy.
    """
    flipped_prediction = swap_left_right(flip_left_right(original))
    restored = flip_left_right(flipped_prediction)
    if swap_when_flipping_back:
        restored = swap_left_right(restored)
    return restored


def centroid_x(mask, label):
    xs = [x for row in mask for x, value in enumerate(row) if value == label]
    return sum(xs) / len(xs)


def dice(mask_a, mask_b, label):
    a = {(y, x) for y, row in enumerate(mask_a) for x, value in enumerate(row) if value == label}
    b = {(y, x) for y, row in enumerate(mask_b) for x, value in enumerate(row) if value == label}
    return 2 * len(a & b) / (len(a) + len(b))


def summarise(name, mask, reference):
    right_x = centroid_x(mask, RIGHT)
    left_x = centroid_x(mask, LEFT)
    return {
        "case": name,
        "right_centroid_x": right_x,
        "left_centroid_x": left_x,
        "right_dice": dice(mask, reference, RIGHT),
        "left_dice": dice(mask, reference, LEFT),
        "sides_correct": right_x < left_x,
    }


def main():
    original = make_mask()
    cases = [
        summarise("No TTA", original, original),
        summarise(
            "Flip TTA without label swap",
            simulate_flip_tta(original, swap_when_flipping_back=False),
            original,
        ),
        summarise(
            "Flip TTA with label swap",
            simulate_flip_tta(original, swap_when_flipping_back=True),
            original,
        ),
    ]

    print("Synthetic flip-TTA hip-label test (not patient data)")
    for row in cases:
        print(
            f"{row['case']}: right x={row['right_centroid_x']:.1f}, "
            f"left x={row['left_centroid_x']:.1f}, "
            f"right Dice={row['right_dice']:.3f}, "
            f"left Dice={row['left_dice']:.3f}, "
            f"sides correct={str(row['sides_correct']).lower()}"
        )

    with Path("tta_hip_test.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(cases[0].keys()))
        writer.writeheader()
        writer.writerows(cases)

    lines = [
        "# Flip-TTA left/right hip-label test",
        "",
        "I used a synthetic mask, not patient data, to check whether left and right hip-joint labels stay correct during flip test-time augmentation.",
        "",
        "| Case | Right centroid x | Left centroid x | Right Dice | Left Dice | Sides correct |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for row in cases:
        lines.append(
            f"| {row['case']} | {row['right_centroid_x']:.1f} | "
            f"{row['left_centroid_x']:.1f} | {row['right_dice']:.3f} | "
            f"{row['left_dice']:.3f} | {str(row['sides_correct']).lower()} |"
        )
    lines.extend(
        [
            "",
            "Flip TTA without swapping left and right identities put both labels on the wrong sides. Flip TTA with the identities swapped when flipping back kept both labels correct. This shows that inference-time flipping needs the same left/right label handling as training-time mirroring.",
            "",
        ]
    )
    Path("tta_hip_test.md").write_text("\n".join(lines))
    print("Wrote tta_hip_test.md and tta_hip_test.csv")


if __name__ == "__main__":
    main()
