"""same_loon.py — one photo, three of Gavia's detection engines, side by side.

Inputs (all recorded 1 Dec 2026, in this folder):
  detect_v010_backend.json  Gavia 0.1.0's own FastAPI + ONNX Runtime backend (commit
                            152e81d, scratch venv: fastapi 0.115.6, onnxruntime 1.29.0,
                            numpy 2.4.6, pillow 12.3.0), POST /api/detect, default settings
  detect_one_v020.out       Gavia 0.2.0's Rust Detector (tag v0.2.0), examples/detect_one.rs
  detect_one_v060.out       Gavia 0.6.0's Rust Detector (tag v0.6.0), same example
The weights are one file in every release (versions.out: one git blob, 7d1dee4).
usage: python3 same_loon.py   (prints the table the reel's evidence beat shows)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHOTO = "loon-14.jpg"
py = json.loads((HERE / "detect_v010_backend.json").read_text())
rows = [("0.1.0", "Python + ONNX Runtime", py["imageWidth"], py["imageHeight"],
         [(d["confidence"], d["boundingBox"]) for d in py["detections"]])]
for v, f in (("0.2.0", "detect_one_v020.out"), ("0.6.0", "detect_one_v060.out")):
    r = next(json.loads(l) for l in (HERE / f).read_text().splitlines() if l.endswith("}") and f'/{PHOTO}"' in l)
    rows.append((v, "Rust (ort)", r["imageWidth"], r["imageHeight"],
                 [(b["confidence"], {k: b[k] for k in ("x", "y", "width", "height")}) for b in r["boxes"]]))
print(f"photo {PHOTO} (Jens Freitag, CC BY-SA 4.0, Wikimedia Commons); boxes in % of the image")
print(f"{'version':8} {'engine':22} {'size':10} {'boxes':5} {'confidence':>10}  box x / y / w / h")
for v, eng, w, h, boxes in rows:
    for c, b in boxes:
        print(f"{v:8} {eng:22} {w}x{h:<5} {len(boxes):5} {c:10.6f}  "
              f"{b['x']:.3f} / {b['y']:.3f} / {b['width']:.3f} / {b['height']:.3f}")
cs = [r[4][0][0] for r in rows]
print(f"largest confidence gap: {max(cs) - min(cs):.6f} ({100 * (max(cs) - min(cs)):.4f} percentage points)")
gap = max(abs(rows[0][4][0][1][k] - r[4][0][1][k]) for r in rows[1:] for k in ("x", "y", "width", "height"))
print(f"largest box-edge gap vs 0.1.0: {gap:.4f}% of the image")
print("the app shows: " + ", ".join(f"{v} {round(100 * c)}%" for (v, *_), c in zip(rows, cs)))
