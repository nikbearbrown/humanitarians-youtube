# The picture: BMI only, 30 patients
# to learn from, 412 held back.
import numpy as np
from data import split, BMI
from models import models, score

Xtr, Xte, ytr, yte = split(BMI, 30)
grid = np.linspace(18, 42.2, 200)
grid = grid.reshape(-1, 1)

if __name__ == "__main__":
    print("train", len(ytr),
          "held back", len(yte))
    for name, m in models().items():
        tr, te = score(m, Xtr, Xte,
                       ytr, yte)
        print(f"{name}: train miss "
              f"{tr:.1f} | new-patient "
              f"miss {te:.1f}")
        curve = m.predict(grid)
        print("  curve", " ".join(
            f"{v:.1f}" for v in curve))
    print("train points", " ".join(
        f"{a:.1f},{b:.0f}" for a, b
        in zip(Xtr[:, 0], ytr)))
    print("held-back points", " ".join(
        f"{a:.1f},{b:.0f}" for a, b
        in zip(Xte[:, 0], yte)))
