# Small test for the left/right hip mirroring problem.
# This uses a simple synthetic mask, not patient data.

import csv
from pathlib import Path

LEFT, RIGHT = 4, 5

def centroid_x(mask, label):
    points = [x for row in mask for x, value in enumerate(row) if value == label]
    return sum(points) / len(points)

def sides_correct(mask):
    # In this synthetic example, right is on the smaller-x side and left
    # is on the larger-x side.
    return centroid_x(mask, RIGHT) < centroid_x(mask, LEFT)

mask = [[0] * 20 for _ in range(10)]
for y in range(3, 7):
    for x in range(2, 6):
        mask[y][x] = RIGHT
    for x in range(14, 18):
        mask[y][x] = LEFT

# Wrong: flip the mask positions but keep the same label numbers.
wrong = [list(reversed(row)) for row in mask]

# Correct: flip the positions and swap left/right label numbers.
correct = [[LEFT if v == RIGHT else RIGHT if v == LEFT else 0 for v in row] for row in wrong]

rows = []
for name, data in [("original", mask), ("flip_without_label_swap", wrong), ("flip_with_label_swap", correct)]:
    rows.append({
        "test": name,
        "right_centroid_x": f"{centroid_x(data, RIGHT):.1f}",
        "left_centroid_x": f"{centroid_x(data, LEFT):.1f}",
        "sides_correct": str(sides_correct(data)).lower(),
    })

out = Path(__file__).resolve().parent
with open(out / "hip_mirroring_test.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader(); writer.writerows(rows)

report = ["# Left/right hip mirroring test", "",
"I tested the mirroring logic on a simple synthetic mask. This was not patient data.", "",
"| Test | Right centroid x | Left centroid x | Sides correct |",
"|---|---:|---:|---|"]
for r in rows:
    report.append(f"| {r['test']} | {r['right_centroid_x']} | {r['left_centroid_x']} | {r['sides_correct']} |")
report += ["", "Flipping without swapping the left/right labels put the labels on the wrong sides. Flipping and swapping the label numbers kept them correct.", ""]
(out / "hip_mirroring_test.md").write_text("\n".join(report))
print("\n".join(report))
