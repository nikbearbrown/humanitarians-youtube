"""Frozen B06 landscape props for the same stock card as its neighbours.

The stock FormBCard supplies typography, card dimensions, spacing and reveal
animation. Only the on-screen subtext is shortened; narration is unchanged.
"""
from copy import deepcopy

PATTERN = "FormBCard"
STYLE_REFERENCE_BEATS = ("B05EXPLORE", "B07NEXT")
DATA = {'title': 'Verified RL interface', 'items': [{'label': 'RL interface', 'sub': 'Coverage gains', 'icon': 'recycle', 'cueFrame': 0, 'cue_phrase': 'reinforcement-learning interface'}, {'label': 'Closing requests', 'sub': 'No immediate gain', 'icon': 'shield', 'cueFrame': 89, 'cue_phrase': 'no immediate reward'}, {'label': '108 replayed episodes', 'sub': 'Return equals coverage', 'icon': 'square-check', 'cueFrame': 148, 'cue_phrase': 'Its rewards'}]}

def stock_props():
    """Return a fresh copy of the approved stock card props."""
    return dict(deepcopy(DATA), dark=False)


def validate_stock_beat(beat):
    """Confirm the sheet uses the frozen text and unmodified stock component."""
    if beat.get("beat_id") != "B06RL":
        raise ValueError("Expected the RL interface beat")
    remotion = beat.get("shot", {}).get("remotion") or {}
    if remotion.get("pattern") != PATTERN or remotion.get("props") != stock_props():
        raise ValueError("B06 stock card props differ")
    if any(key in remotion for key in (
        "episode_renderer", "native_offset_y_logical_px",
        "native_body_offset_x_logical_px", "native_body_offset_y_logical_px"
    )):
        raise ValueError("Stock B06 must not carry a wrapper or position override")
    return True
