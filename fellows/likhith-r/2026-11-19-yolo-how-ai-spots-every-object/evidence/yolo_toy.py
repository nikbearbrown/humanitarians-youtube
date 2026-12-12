"""yolo_toy.py — the numpy run behind every computed number on screen in claude-hai-yolo.

Not a trained network. It reproduces the BOOKKEEPING of YOLO v1 (Redmon et al., CVPR 2016) on a
drawn 448 x 448 street scene (448 is the paper's input size):

  1. grid     — S = 7 cells per side (64 px each), B = 2 boxes per cell, C = 20 classes (PASCAL VOC)
                → the output tensor is S x S x (B*5 + C) numbers; which cell is "responsible" for each object
  2. toy detections — for each drawn object, a few jittered candidate boxes with confidences
                (seeded), as several neighbouring cells would propose them
  3. IoU      — intersection over union, computed for a worked pair and for every candidate
  4. NMS      — greedy non-max suppression per class at IoU threshold 0.5: keep the most confident
                box, drop every box of the same class that overlaps it by more than the threshold
  5. flock    — small birds packed into a few cells; a v1 cell can report at most B = 2 boxes,
                so at most 2 birds per cell can be found
  6. speed    — the paper's reported frame rates (45 and 155 fps) converted to milliseconds per frame

Writes yolo_toy.json (read by make_scene_data.py) and prints a log (yolo_toy.out.txt).
"""
import json
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SEED = 2015
rng = np.random.default_rng(SEED)

IMG, S, B, C = 448, 7, 2, 20
CELL = IMG / S
IOU_T = 0.5

# --- the drawn scene's objects (x1, y1, x2, y2 in 448-px image coordinates) -------------------
OBJECTS = [
    ("car", (30, 268, 196, 358)),
    ("car", (262, 282, 430, 380)),
    ("person", (214, 176, 252, 318)),
    ("person", (372, 150, 410, 278)),
    ("bike", (64, 186, 150, 252)),
]


def iou(a, b):
    """intersection over union of two (x1, y1, x2, y2) boxes; also returns the two areas used."""
    ix1, iy1 = max(a[0], b[0]), max(a[1], b[1])
    ix2, iy2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    union = area(a) + area(b) - inter
    return inter / union, inter, union


def cell_of(box):
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    return int(cy // CELL), int(cx // CELL)  # (row, col)


# --- 1. grid ---------------------------------------------------------------------------------
tensor_shape = (S, S, B * 5 + C)
tensor_numbers = int(np.prod(tensor_shape))
responsible = [dict(label=l, cell=cell_of(bx)) for l, bx in OBJECTS]

# --- 2. toy detections -----------------------------------------------------------------------
dets = []
for oi, (label, (x1, y1, x2, y2)) in enumerate(OBJECTS):
    w, h = x2 - x1, y2 - y1
    n = int(rng.integers(3, 6))  # 3–5 candidates per object
    confs = np.sort(rng.uniform(0.30, 0.80, n))[::-1]
    confs[0] = rng.uniform(0.82, 0.95)  # one cell is clearly the most confident
    for k in range(n):
        j = rng.normal(0, 0.07, 4) * np.array([w, h, w, h])
        box = np.clip(np.array([x1, y1, x2, y2], float) + j, 0, IMG)
        dets.append(dict(id=len(dets), obj=oi, label=label, box=[round(float(v), 1) for v in box], conf=round(float(confs[k]), 2)))

# --- 3 + 4. greedy NMS per class -------------------------------------------------------------
order = sorted(dets, key=lambda d: -d["conf"])
kept, dropped = [], []
alive = list(order)
while alive:
    top = alive.pop(0)
    kept.append(top)
    rest = []
    for d in alive:
        if d["label"] != top["label"]:
            rest.append(d)
            continue
        v = iou(top["box"], d["box"])[0]
        if v > IOU_T:
            dropped.append(dict(id=d["id"], by=top["id"], iou=round(v, 3)))
        else:
            rest.append(d)
    alive = rest
kept_ids = sorted(d["id"] for d in kept)
for d in dets:
    d["kept"] = d["id"] in kept_ids

# worked pair for the IoU formula: the first object's two most confident candidates
car0 = sorted([d for d in dets if d["obj"] == 0], key=lambda d: -d["conf"])
pair_iou, pair_inter, pair_union = iou(car0[0]["box"], car0[1]["box"])
# IoU of every candidate against the GROUND-TRUTH box it was drawn around (how good the kept boxes are)
for d in dets:
    d["iou_gt"] = round(iou(d["box"], OBJECTS[d["obj"]][1])[0], 3)

# --- 5. a flock of small birds ---------------------------------------------------------------
N_BIRDS = 14
bx = rng.uniform(140, 250, N_BIRDS)
by = rng.uniform(24, 118, N_BIRDS)
birds = [[round(float(x), 1), round(float(y), 1)] for x, y in zip(bx, by)]
counts = {}
for x, y in birds:
    rc = (int(y // CELL), int(x // CELL))
    counts[rc] = counts.get(rc, 0) + 1
findable = sum(min(B, n) for n in counts.values())
flock_cells = [dict(row=r, col=c, birds=n) for (r, c), n in sorted(counts.items())]

# --- 6. speed --------------------------------------------------------------------------------
FPS = {"YOLO": 45, "Fast YOLO": 155}  # Redmon et al. 2016, Table 1 (Titan X GPU)
ms = {k: round(1000 / v, 1) for k, v in FPS.items()}
live_ms = round(1000 / 30, 1)

out = dict(
    seed=SEED, img=IMG, S=S, B=B, C=C, cell=CELL, iou_threshold=IOU_T,
    tensor_shape=list(tensor_shape), tensor_numbers=tensor_numbers,
    objects=[dict(label=l, box=list(b)) for l, b in OBJECTS], responsible=responsible,
    detections=dets, kept_ids=kept_ids, dropped=dropped,
    pair=dict(a=car0[0]["id"], b=car0[1]["id"], iou=round(pair_iou, 3), inter=round(pair_inter), union=round(pair_union)),
    birds=birds, flock_cells=flock_cells, birds_total=N_BIRDS, birds_findable_max=findable,
    fps=FPS, ms_per_frame=ms, live_ms=live_ms,
)
(HERE / "yolo_toy.json").write_text(json.dumps(out, indent=1) + "\n")

lines = [f"numpy {np.__version__}  seed {SEED}",
         f"grid {S}x{S}, B={B}, C={C} -> tensor {tensor_shape} = {tensor_numbers} numbers",
         "responsible cells (row, col): " + ", ".join(f"{r['label']} {r['cell']}" for r in responsible),
         f"{len(dets)} toy detections:"]
for d in dets:
    lines.append(f"  #{d['id']:>2} {d['label']:<6} conf {d['conf']:.2f} box {d['box']}  IoU-vs-truth {d['iou_gt']:.2f}  {'KEPT' if d['kept'] else 'dropped'}")
lines.append(f"NMS (IoU > {IOU_T} with a more confident box of the same class is dropped): kept {len(kept)}, dropped {len(dropped)}")
for d in dropped:
    lines.append(f"  drop #{d['id']} (IoU {d['iou']:.3f} with kept #{d['by']})")
lines.append(f"worked IoU pair #{car0[0]['id']} vs #{car0[1]['id']}: overlap {pair_inter:.0f} px² / union {pair_union:.0f} px² = {pair_iou:.3f}")
lines.append(f"flock: {N_BIRDS} birds in {len(counts)} cells {dict((f'{k}', v) for k, v in counts.items())} -> at most {findable} findable (B={B} per cell)")
lines.append(f"speed: {FPS} fps -> {ms} ms per frame; live video at 30 fps = {live_ms} ms per frame")
txt = "\n".join(lines)
print(txt)
(HERE / "yolo_toy.out.txt").write_text(txt + "\n")
