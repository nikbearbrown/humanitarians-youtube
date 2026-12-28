#!/usr/bin/env python3
"""Typeset the one on-screen formula, the GARCH(1,1) variance update, to SVG.

sigma^2_{t+1} = omega + alpha * r_t^2 + beta * sigma_t^2
(tomorrow's variance = a floor + a share of today's squared return + a share of today's variance)
This is exactly the recursion in code/volatility.py (simulate() and garch_var()).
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
EXPR = r"\sigma^2_{t+1}\;=\;\omega\;+\;\alpha\,r_t^2\;+\;\beta\,\sigma_t^2"

data = typeset(EXPR, color="#2B2A26")
svg = base64.b64decode(data["src"].split(",", 1)[1])
out = REEL / "assets" / "garch-formula-ink.svg"
out.parent.mkdir(exist_ok=True)
out.write_bytes(svg)
print(f"{out}: aspect {data['aspect']:.3f}  expr {EXPR}")
