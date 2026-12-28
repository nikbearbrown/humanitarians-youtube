"""Where does the ink stop? For every snapshot frame of a reel, the lowest row (as a fraction of the height) that holds
bright pixels (HUD text, panel borders, 3D), so a phone column that runs past the kit's 0.86 line shows up before a
render (landscape limit 0.935: the closing line sits at 0.875). Usage: python inkfloor.py <reel-dir> [phone-limit=0.865]"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

reel = Path(sys.argv[1])
LIM = {"v": float(sys.argv[2]) if len(sys.argv) > 2 else 0.865, "l": 0.935}   # landscape: the closing line sits at 0.875
bad = 0
for d in sorted((reel / "_snap").glob("B0?-?")):
    for png in sorted(d.glob("frame-*.png")):
        a = np.asarray(Image.open(png).convert("L"), dtype=np.uint8)
        h = a.shape[0]
        rows = np.where((a > 110).sum(axis=1) > a.shape[1] * 0.004)[0]
        low = rows.max() / h if len(rows) else 0
        flag = low > LIM[d.name[-1]]
        bad += flag
        print(f"{d.name:6s} {png.stem[-10:]:>10s}  ink to {low:.3f}" + ("   <-- PAST THE LINE" if flag else ""))
print("OVER:", bad)
