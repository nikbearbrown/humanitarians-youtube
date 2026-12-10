"""Evidence for "Cross-Entropy Loss, How a Model Gets Graded" (claude-liam-cross-entropy).

Every number the film shows or speaks is computed here and written to demo/evidence.json.
Deterministic: NumPy only, one fixed seed. Self-checks assert each claim the film makes.

    python demo/ce_demo.py
"""
import hashlib
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED = 7
ev = {"seed": SEED, "log": "natural log (nats)"}


def ce(p):
    return -math.log(p)


# ---------------------------------------------------------------- B02/B03: one question
words = ["mat", "sofa", "moon"]
probs = [0.7, 0.2, 0.1]
ev["question"] = {"prompt": "The cat sat on the …", "words": words, "probs": probs, "correct": 0,
                  "loss": ce(probs[0])}

# ---------------------------------------------------------------- B04: three answers on the curve
three = [{"name": "confident and right", "p": 0.9},
         {"name": "guessing", "p": 1 / 3},
         {"name": "confident and wrong", "p": 0.01}]
for t in three:
    t["loss"] = ce(t["p"])
ev["three"] = three
ev["ratio_wrong_vs_right"] = three[2]["loss"] / three[0]["loss"]
grid = np.linspace(0.004, 1.0, 250)
ev["curve"] = {"p": grid.round(5).tolist(), "loss": (-np.log(grid)).round(5).tolist()}

# ---------------------------------------------------------------- B05: why the log (vs squared error)
def sq_even(p):
    """Squared error summed over the 3 words, the leftover probability split evenly over the 2 wrong words."""
    return (1 - p) ** 2 + 2 * ((1 - p) / 2) ** 2


ev["squared_curve"] = {"p": grid.round(5).tolist(), "sq": [round(sq_even(p), 5) for p in grid]}
ev["squared_bound"] = 2.0  # sum_k (p_k - y_k)^2 <= 2 for any distribution p and one-hot y
ev["at_001"] = {"ce": ce(0.01), "sq": sq_even(0.01)}
ev["at_0001"] = {"ce": ce(0.001), "sq": sq_even(0.001)}

# the push each loss gives the right word's score (logit), for a confidently wrong model
p = np.array([0.01, 0.98, 0.01])          # right word = index 0
y = np.array([1.0, 0.0, 0.0])
z = np.log(p)                              # logits whose softmax is p


def softmax(v):
    e = np.exp(v - v.max())
    return e / e.sum()


g_ce = softmax(z) - y                       # d CE / dz  =  p - y
J = np.diag(p) - np.outer(p, p)             # d softmax / dz
g_sq = J.T @ (2 * (p - y))                  # d sum (p - y)^2 / dz
# finite-difference check of both gradients
eps = 1e-6
fd_ce, fd_sq = np.zeros(3), np.zeros(3)
for k in range(3):
    d = np.zeros(3)
    d[k] = eps
    fd_ce[k] = (-np.log(softmax(z + d)[0]) + np.log(softmax(z - d)[0])) / (2 * eps)
    fd_sq[k] = (((softmax(z + d) - y) ** 2).sum() - ((softmax(z - d) - y) ** 2).sum()) / (2 * eps)
assert np.allclose(g_ce, fd_ce, atol=1e-6) and np.allclose(g_sq, fd_sq, atol=1e-6)
ev["push"] = {"p": p.tolist(), "words": words, "grad_ce": g_ce.round(6).tolist(),
              "grad_sq": g_sq.round(6).tolist(),
              "ratio": float(abs(g_ce[0]) / abs(g_sq[0]))}

# ---------------------------------------------------------------- B06: a real training run
rng = np.random.default_rng(SEED)
centers = np.array([[-1.2, -0.6], [1.2, -0.6], [0.0, 1.2]])
n_per = 50
X = np.vstack([c + 0.85 * rng.standard_normal((n_per, 2)) for c in centers])
Y = np.repeat(np.arange(3), n_per)
N = len(Y)
W = np.zeros((2, 3))
b = np.zeros(3)
lr, steps = 0.5, 300
hist_loss, hist_acc = [], []
for step in range(steps + 1):
    logits = X @ W + b
    logits -= logits.max(axis=1, keepdims=True)
    P = np.exp(logits)
    P /= P.sum(axis=1, keepdims=True)
    loss = float(-np.log(P[np.arange(N), Y]).mean())
    acc = float((P.argmax(axis=1) == Y).mean())
    hist_loss.append(loss)
    hist_acc.append(acc)
    if step == steps:
        break
    G = P.copy()
    G[np.arange(N), Y] -= 1
    G /= N
    W -= lr * (X.T @ G)
    b -= lr * G.sum(axis=0)

assert abs(hist_loss[0] - math.log(3)) < 1e-12          # a model that knows nothing scores ln 3
final_acc = hist_acc[-1]
# first step from which accuracy stays within one point (1/150) of its final value
plateau = next(s for s in range(steps + 1)
               if all(abs(a - final_acc) <= 1 / N + 1e-12 for a in hist_acc[s:]))
ev["train"] = {"n": N, "classes": 3, "lr": lr, "steps": steps, "centers": centers.tolist(), "std": 0.85,
               "loss": [round(v, 5) for v in hist_loss], "acc": [round(v, 5) for v in hist_acc],
               "ln3": math.log(3), "final_loss": hist_loss[-1], "final_acc": final_acc,
               "plateau_step": plateau, "loss_at_plateau": hist_loss[plateau],
               "points": X.round(4).tolist(), "labels": Y.tolist()}

# ---------------------------------------------------------------- B07: one wrong label
P_final = P
own = P_final[np.arange(N), Y]
i = int(own.argmax())                                      # the point the model is surest about
wrong = int(P_final[i].argmin())                           # relabel it to its least likely class
loss_i = float(-np.log(P_final[i, wrong]))
per_point = -np.log(own)
mean_before = float(per_point.mean())
per_after = per_point.copy()
per_after[i] = loss_i
mean_after = float(per_after.mean())
typical = float(np.median(per_point))
ev["mislabel"] = {"index": i, "true_label": int(Y[i]), "new_label": wrong,
                  "p_new_label": float(P_final[i, wrong]), "loss_point": loss_i,
                  "mean_before": mean_before, "mean_after": mean_after,
                  "median_point_loss": typical, "as_many_typical_points": loss_i / typical,
                  "share_of_total_after": loss_i / per_after.sum()}

# ---------------------------------------------------------------- self-checks (claims the film makes)
assert round(ev["question"]["loss"], 3) == 0.357
assert round(three[0]["loss"], 3) == 0.105 and round(three[1]["loss"], 3) == 1.099 and round(three[2]["loss"], 3) == 4.605
assert 43 < ev["ratio_wrong_vs_right"] < 45                                # "about forty-four times"
assert ev["at_001"]["sq"] < 1.5 < ev["at_001"]["ce"]
assert abs(g_ce[0] + 0.99) < 1e-9                                         # push on the right word: 0.99
assert ev["push"]["ratio"] > 20
assert hist_loss[-1] < hist_loss[plateau] < hist_loss[0]
assert all(hist_loss[s + 1] <= hist_loss[s] + 1e-12 for s in range(steps))  # loss falls every step
assert ev["mislabel"]["as_many_typical_points"] > 20

src = Path(__file__).read_bytes()
ev["script_sha256"] = hashlib.sha256(src).hexdigest()
(HERE / "evidence.json").write_text(json.dumps(ev, indent=1), encoding="utf-8")

lines = [
    f"seed {SEED}; natural log",
    f"question: p(mat) = 0.7 -> loss {ev['question']['loss']:.4f}",
    *[f"{t['name']}: p = {t['p']:.4f} -> loss {t['loss']:.4f}" for t in three],
    f"confident-wrong / confident-right = {ev['ratio_wrong_vs_right']:.2f}",
    f"p = 0.01: cross-entropy {ev['at_001']['ce']:.4f}, squared {ev['at_001']['sq']:.4f}",
    f"p = 0.001: cross-entropy {ev['at_0001']['ce']:.4f}, squared {ev['at_0001']['sq']:.4f}",
    f"push on right word's score, p = {p.tolist()}: cross-entropy {g_ce[0]:.4f}, squared {g_sq[0]:.4f}, ratio {ev['push']['ratio']:.1f}",
    f"grad CE {g_ce.round(4).tolist()}  grad SQ {g_sq.round(4).tolist()}  (finite-difference checked)",
    f"training: N={N}, lr={lr}, {steps} steps; loss[0] = {hist_loss[0]:.4f} (ln 3 = {math.log(3):.4f})",
    f"accuracy {hist_acc[0]:.3f} -> {final_acc:.3f}; within one point of final from step {plateau}",
    f"loss at step {plateau}: {hist_loss[plateau]:.4f}; final loss {hist_loss[-1]:.4f}",
    f"mislabel point {i}: label {Y[i]} -> {wrong}, p = {P_final[i, wrong]:.6f}, loss {loss_i:.3f}",
    f"mean loss {mean_before:.4f} -> {mean_after:.4f}; median point loss {typical:.4f}; "
    f"= {loss_i / typical:.0f} typical points; {100 * loss_i / per_after.sum():.1f}% of the total",
    f"script sha256 {ev['script_sha256']}",
]
(HERE / "RUN-LOG.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
