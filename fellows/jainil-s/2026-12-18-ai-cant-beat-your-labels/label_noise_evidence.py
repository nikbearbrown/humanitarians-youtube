#!/usr/bin/env python3
"""label_noise_evidence.py — what wrong labels actually cost you.

Numpy only. No sklearn, no torch, no downloads. Seed 20261218.

Three things are measured, each one twice where that is possible:

  1. THE CEILING. If a fraction e of your TEST labels are wrong, then the
     perfect model — the true rule itself — scores 1 - e. Measured by
     evaluating the generating rule against the corrupted test labels, and
     compared against the closed form.

  2. ROBUSTNESS. Train on corrupted labels, evaluate against CLEAN ones. A
     model learns the rule through a surprising amount of noise, because the
     errors are independent and the signal is not.

  3. MEMORISATION. Given enough capacity and enough steps, the same model
     stops learning the rule and starts fitting the individual wrong labels.
     Train accuracy (on noisy labels) climbs while clean test accuracy falls.

The model is a 2-layer tanh MLP with hand-written forward and backward
passes, trained by full-batch gradient descent. Deterministic.
"""
from __future__ import annotations
import json
import numpy as np

SEED = 20261218
D = 20            # feature dimension
N_TRAIN = 4000
N_TEST = 20000
HIDDEN = 64
LR = 0.5
EPOCHS = 4000
RATES = [0.0, 0.02, 0.05, 0.10, 0.20, 0.30]


# ---------------------------------------------------------------- data ----
def make_task(rng):
    """A linearly separable rule with a margin, so 'the truth' is unambiguous."""
    w = rng.normal(size=D)
    w /= np.linalg.norm(w)
    def sample(n):
        x = rng.normal(size=(n, D))
        y = (x @ w > 0.0).astype(np.float64)
        return x, y
    return sample


def corrupt(y, rate, rng):
    """Flip each label independently with probability `rate`."""
    flip = rng.random(y.shape[0]) < rate
    return np.where(flip, 1.0 - y, y), flip


# --------------------------------------------------------------- model ----
def init(rng):
    return {
        "W1": rng.normal(size=(D, HIDDEN)) * (1.0 / np.sqrt(D)),
        "b1": np.zeros(HIDDEN),
        "W2": rng.normal(size=(HIDDEN, 1)) * (1.0 / np.sqrt(HIDDEN)),
        "b2": np.zeros(1),
    }


def forward(p, x):
    h = np.tanh(x @ p["W1"] + p["b1"])
    z = (h @ p["W2"] + p["b2"]).ravel()
    return h, z


def train(p, x, y, epochs, probe=None):
    """Full-batch GD on logistic loss. `probe` records the curve."""
    n = x.shape[0]
    curve = []
    for ep in range(1, epochs + 1):
        h, z = forward(p, x)
        s = 1.0 / (1.0 + np.exp(-z))              # sigmoid
        dz = (s - y) / n
        gW2 = h.T @ dz[:, None]
        gb2 = np.array([dz.sum()])
        dh = np.outer(dz, p["W2"].ravel()) * (1.0 - h ** 2)
        gW1 = x.T @ dh
        gb1 = dh.sum(axis=0)
        for k, g in (("W1", gW1), ("b1", gb1), ("W2", gW2), ("b2", gb2)):
            p[k] -= LR * g
        if probe is not None and (ep % 100 == 0 or ep == 1):
            curve.append(probe(p, ep))
    return p, curve


def accuracy(p, x, y):
    _, z = forward(p, x)
    return float(((z > 0.0).astype(np.float64) == y).mean())


# ----------------------------------------------------------------- run ----
def main():
    rng = np.random.default_rng(SEED)
    sample = make_task(rng)
    xtr, ytr_clean = sample(N_TRAIN)
    xte, yte_clean = sample(N_TEST)

    out = {"seed": SEED, "dim": D, "n_train": N_TRAIN, "n_test": N_TEST,
           "hidden": HIDDEN, "epochs": EPOCHS}

    # --- 1. the ceiling: the TRUE rule, scored against noisy test labels ---
    ceiling = []
    for rate in RATES:
        yte_noisy, _ = corrupt(yte_clean, rate, np.random.default_rng(SEED + 1))
        # the perfect model IS yte_clean; score it against the noisy labels
        measured = float((yte_clean == yte_noisy).mean())
        ceiling.append({
            "noise_rate": rate,
            "closed_form": 1.0 - rate,
            "measured_perfect_model": measured,
        })
    out["ceiling"] = ceiling
    out["ceiling_max_abs_error"] = max(
        abs(c["closed_form"] - c["measured_perfect_model"]) for c in ceiling)

    # --- 2. robustness: train on noisy, evaluate on CLEAN ------------------
    sweep = []
    for rate in RATES:
        ytr_noisy, flipped = corrupt(ytr_clean, rate, np.random.default_rng(SEED + 7))
        p = init(np.random.default_rng(SEED + 13))
        p, _ = train(p, xtr, ytr_noisy, EPOCHS)
        sweep.append({
            "noise_rate": rate,
            "actual_flipped_share": float(flipped.mean()),
            "clean_test_acc": accuracy(p, xte, yte_clean),
            "noisy_train_acc": accuracy(p, xtr, ytr_noisy),
            "clean_train_acc": accuracy(p, xtr, ytr_clean),
            "ceiling_if_test_also_noisy": 1.0 - rate,
        })
    out["sweep"] = sweep

    # --- 3. memorisation: the curve at one fixed noise rate ---------------
    MEMO_RATE = 0.20
    ytr_noisy, flipped = corrupt(ytr_clean, MEMO_RATE, np.random.default_rng(SEED + 7))
    xf, yf = xtr[flipped], ytr_noisy[flipped]          # the wrong labels only

    def probe(p, ep):
        return {
            "epoch": ep,
            "noisy_train_acc": accuracy(p, xtr, ytr_noisy),
            "clean_test_acc": accuracy(p, xte, yte_clean),
            "wrong_labels_fitted": accuracy(p, xf, yf),
        }

    p = init(np.random.default_rng(SEED + 13))
    p, curve = train(p, xtr, ytr_noisy, 30000, probe=probe)
    out["memorisation"] = {"noise_rate": MEMO_RATE,
                           "n_flipped": int(flipped.sum()),
                           "curve": curve}

    best = max(curve, key=lambda c: c["clean_test_acc"])
    out["memorisation"]["best_clean_test"] = best
    out["memorisation"]["final"] = curve[-1]
    out["memorisation"]["clean_test_given_up"] = round(
        best["clean_test_acc"] - curve[-1]["clean_test_acc"], 6)

    with open("label_noise_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)

    # ------------------------------------------------------------ report --
    print("CEILING — the true rule scored against noisy test labels")
    for c in ceiling:
        print("  noise {:>5.1%}  closed form {:>6.2%}  measured {:>6.2%}".format(
            c["noise_rate"], c["closed_form"], c["measured_perfect_model"]))
    print("  worst disagreement: {:.4f}".format(out["ceiling_max_abs_error"]))

    print()
    print("ROBUSTNESS — trained on noisy labels, scored on CLEAN ones")
    for s in sweep:
        print("  noise {:>5.1%}  clean test {:>6.2%}  (noisy train {:>6.2%})".format(
            s["noise_rate"], s["clean_test_acc"], s["noisy_train_acc"]))

    print()
    print("MEMORISATION at {:.0%} noise, {} wrong labels".format(
        MEMO_RATE, int(flipped.sum())))
    print("  best clean test  {:>6.2%} at epoch {}".format(
        best["clean_test_acc"], best["epoch"]))
    print("  final clean test {:>6.2%} at epoch {}".format(
        curve[-1]["clean_test_acc"], curve[-1]["epoch"]))
    print("  wrong labels fitted: {:>6.2%} -> {:>6.2%}".format(
        curve[0]["wrong_labels_fitted"], curve[-1]["wrong_labels_fitted"]))
    print("  clean test given up: {:.2%}".format(out["memorisation"]["clean_test_given_up"]))


if __name__ == "__main__":
    main()
