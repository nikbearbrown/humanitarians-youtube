#!/usr/bin/env python3
"""Typeset the one on-screen formula, the three-driver market, to SVG.

r = b_1 f_1 + b_2 f_2 + b_3 f_3 + e   (for each stock; the stock index is dropped on screen)
(a stock's daily return = its exposure to each hidden driver x that driver's move + its own noise)
This is exactly how code/hidden_drivers.py builds the market (build(): R = F B' + E).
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
EXPR = r"r = b_1 f_1 + b_2 f_2 + b_3 f_3 + e"

data = typeset(EXPR, color="#2B2A26")
svg = base64.b64decode(data["src"].split(",", 1)[1])
out = REEL / "assets" / "drivers-formula-ink.svg"
out.parent.mkdir(exist_ok=True)
out.write_bytes(svg)
print(f"{out}: aspect {data['aspect']:.3f}  expr {EXPR}")
