#!/usr/bin/env python3
"""Typeset the one on-screen formula (the Sharpe ratio, in words) to SVG.

Uses the toolkit's runtime/scripts/typeset_math.py (matplotlib MathText -> outlined
SVG paths, no LaTeX). Written for both the 16:9 and the 9:16 scenes.
Definition (DeMiguel, Garlappi & Uppal 2009, eq. 12): Sharpe ratio = mean excess return / its
standard deviation. "Risk" on screen means the standard deviation (volatility) of returns.
"""
import base64
import sys
from pathlib import Path

TOOLKIT = Path("/home/user/nikbearbrown/brutalist.art/runtime/scripts")
sys.path.insert(0, str(TOOLKIT))
from typeset_math import typeset  # noqa: E402

REEL = Path(__file__).resolve().parents[1]
EXPR = r"\frac{\mathrm{average\ return}}{\mathrm{risk}}"   # shown after the words "Sharpe ratio ="

for out, colour in ((REEL / "assets" / "sharpe-fraction-ink.svg", "#2B2A26"),):
    data = typeset(EXPR, color=colour)
    svg = base64.b64decode(data["src"].split(",", 1)[1])
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(svg)
    (REEL / "short" / "assets").mkdir(parents=True, exist_ok=True)
    (REEL / "short" / "assets" / out.name).write_bytes(svg)
    print(f"{out}: aspect {data['aspect']:.3f}  expr {EXPR}")
