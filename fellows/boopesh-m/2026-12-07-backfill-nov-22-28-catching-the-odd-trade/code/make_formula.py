#!/usr/bin/env python3
"""Typeset the one on-screen formula to SVG (toolkit runtime/scripts/typeset_math.py,
matplotlib MathText -> outlined SVG paths, no LaTeX). Written for the 16:9 and 9:16 scenes.

s(x) = 2 ** (-E[h(x)] / c(n)) is the anomaly score as computed by scikit-learn 1.9.1
(sklearn/ensemble/_iforest.py: score_samples returns its negative, and _average_path_length
gives c(n) = 2 (ln(n - 1) + Euler gamma) - 2 (n - 1) / n). scikit-learn attributes the
method to Liu, Ting & Zhou, ICDM 2008, which could not be read from this machine
(see FACTCHECK.md): the formula on screen is sourced from the code that was run.
"""
import base64
import sys
from pathlib import Path

TOOLKIT = Path("/home/user/nikbearbrown/brutalist.art/runtime/scripts")
sys.path.insert(0, str(TOOLKIT))
from typeset_math import typeset  # noqa: E402

REEL = Path(__file__).resolve().parents[1]
EXPR = r"s(x) \;=\; 2^{\,-\,E[h(x)]\,/\,c(n)}"

data = typeset(EXPR, color="#2B2A26")
svg = base64.b64decode(data["src"].split(",", 1)[1])
for d in (REEL / "assets", REEL / "short" / "assets"):
    d.mkdir(parents=True, exist_ok=True)
    (d / "score-formula-ink.svg").write_bytes(svg)
print(f"score-formula-ink.svg: aspect {data['aspect']:.3f}  expr {EXPR}")
