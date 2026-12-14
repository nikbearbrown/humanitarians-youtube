#!/usr/bin/env python3
"""Typeset the one on-screen formula, the HMM forward update, to SVG.

alpha_t(j) = P(state_t = j | r_1..r_t) is proportional to
    [ sum_i alpha_{t-1}(i) a_ij ]  *  b_j(r_t)
    (yesterday's belief, carried through the switching odds)  (how well today's return fits state j)
This is exactly `a = (alpha[t - 1] @ A) * b[t]` in code/regime_hmm.py, normalised to sum to 1.
Uses the toolkit's runtime/scripts/typeset_math.py (matplotlib MathText -> outlined SVG paths,
no LaTeX). Written for the 16:9 scenes (the Short shows no formula).
"""
import base64
import sys
from pathlib import Path

TOOLKIT = Path("/home/user/nikbearbrown/brutalist.art/runtime/scripts")
sys.path.insert(0, str(TOOLKIT))
from typeset_math import typeset  # noqa: E402

REEL = Path(__file__).resolve().parents[1]
EXPR = r"\alpha_t(j)\;\propto\;\left[\sum_i \alpha_{t-1}(i)\,a_{ij}\right]\,b_j(r_t)"

data = typeset(EXPR, color="#2B2A26")
svg = base64.b64decode(data["src"].split(",", 1)[1])
out = REEL / "assets" / "forward-formula-ink.svg"
out.parent.mkdir(exist_ok=True)
out.write_bytes(svg)
print(f"{out}: aspect {data['aspect']:.3f}  expr {EXPR}")
