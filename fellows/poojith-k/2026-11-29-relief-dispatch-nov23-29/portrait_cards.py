"""Episode-owned portrait cards with measured native typography and frozen words.

Each item appears at its original frame cue. Native portrait geometry is built
independently; no landscape crop, font shrink, or narration change is used.
"""
import json
from pathlib import Path

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, VGroup, Text, RoundedRectangle,
    SVGMobject, Scene, config,
)

PAGE = "#FAF9F5"
PILL = "#EDEBE1"
INK = "#3D3929"
FONT = "EB Garamond"
FRAME_WIDTH = 4.5
FRAME_HEIGHT = 8.0
SAFE_TOP = 3.6
SAFE_BOTTOM = -2.88
CARD_WIDTH = 3.96
TEXT_WIDTH = 3.48
BODY_SIZE = 27
LABEL_SIZE = 28
TITLE_SIZE = 30
LINE_GAP = .025
LABEL_GAP = .045
CARD_PAD = .075
ROW_GAP = .055
TITLE_GAP = .11

DATA = {'B01SHIFT': {'title': 'A relief shift',
              'items': [{'label': '150 requests',
                         'sub': 'Supply deliveries with deadlines',
                         'icon': 'package',
                         'cueFrame': 79},
                        {'label': 'Changing conditions',
                         'sub': 'Roads close and trucks break down',
                         'icon': 'adjustments',
                         'cueFrame': 176},
                        {'label': 'Time matters',
                         'sub': 'Requests expire',
                         'icon': 'timer-off',
                         'cueFrame': 250},
                        {'label': 'Exact ceiling',
                         'sub': 'Best possible coverage',
                         'icon': 'ruler',
                         'cueFrame': 302}]},
 'B02RESULTS': {'title': 'Push versus polling',
                'items': [{'label': 'Primary: +11.67',
                           'sub': 'More covered requests, on average',
                           'icon': 'chart-bar',
                           'cueFrame': 103},
                          {'label': 'Held-out: +0.22',
                           'sub': 'Fresh worlds; inconclusive',
                           'icon': 'recycle',
                           'cueFrame': 228},
                          {'label': 'Separate comparisons',
                           'sub': '9 worlds each; 2 versus 1 runs per arm',
                           'icon': 'ruler',
                           'cueFrame': 270}]},
 'B03CERT': {'title': 'Verified on 263 worlds',
             'items': [{'label': 'Simulator replay',
                        'sub': 'Delivery schedule achieves its ceiling',
                        'icon': 'square-check',
                        'cueFrame': 104},
                       {'label': 'Matching cut',
                        'sub': 'An equal upper bound',
                        'icon': 'shield',
                        'cueFrame': 154},
                       {'label': 'Independent LP',
                        'sub': 'A separate optimization check agrees',
                        'icon': 'ruler',
                        'cueFrame': 209}]},
 'B05EXPLORE': {'title': 'Exploratory follow-ups',
                'items': [{'label': 'Deadline horizon',
                           'sub': 'Larger late-deadline gaps on average',
                           'icon': 'timer-off',
                           'cueFrame': 82},
                          {'label': 'Repeat consistency',
                           'sub': 'Different primary action sequences',
                           'icon': 'recycle',
                           'cueFrame': 162},
                          {'label': 'Prompt close check',
                           'sub': 'Procedure followed on 5 / 29 attempts',
                           'icon': 'search',
                           'cueFrame': 332}]},
 'B06RL': {'title': 'Verified RL interface',
           'items': [{'label': 'RL interface',
                      'sub': 'Reward changes in coverage',
                      'icon': 'recycle',
                      'cueFrame': 0},
                     {'label': 'Closing requests',
                      'sub': 'No immediate coverage reward',
                      'icon': 'shield',
                      'cueFrame': 89},
                     {'label': '108 replayed episodes',
                      'sub': 'Rewards matched scored coverage exactly',
                      'icon': 'square-check',
                      'cueFrame': 148}]},
 'B07NEXT': {'title': 'Next: an enforced close check',
             'items': [{'label': 'Pushed updates',
                        'sub': 'With and without the enforced check',
                        'icon': 'message-square',
                        'cueFrame': 57},
                       {'label': 'Worst of 3',
                        'sub': 'Each world’s largest gap across 3 runs',
                        'icon': 'ruler',
                        'cueFrame': 106},
                       {'label': 'Fresh worlds',
                        'sub': 'Further replication',
                        'icon': 'recycle',
                        'cueFrame': 185}]}}

DURATIONS = {'B01SHIFT': 17.291666666666668,
 'B02RESULTS': 16.0,
 'B03CERT': 13.875,
 'B05EXPLORE': 21.166666666666668,
 'B06RL': 12.166666666666666,
 'B07NEXT': 11.541666666666666}

def _text(value, size, bold=False):
    return Text(value, font=FONT, font_size=size,
                weight=BOLD if bold else "NORMAL", color=INK)

def _wrapped(value, size, width, bold=False, centered=False):
    """Wrap at word boundaries; never resize a glyph or change the words."""
    words = value.split()
    lines = []
    current = ""
    for word in words:
        test = (current + " " + word).strip()
        if _text(test, size, bold).width > width and current:
            lines.append(current)
            current = word
        else:
            current = test
        if _text(current, size, bold).width > width:
            raise RuntimeError("An unbreakable card word exceeds its text column")
    if current:
        lines.append(current)
    rendered = [_text(line, size, bold) for line in lines]
    group = VGroup(*rendered)
    if centered:
        group.arrange(DOWN, buff=LINE_GAP)
    else:
        group.arrange(DOWN, buff=LINE_GAP, aligned_edge=LEFT)
    return group, rendered

def _duration(beat_id):
    sheet_path = Path(__file__).with_name("beat_sheet.json")
    if sheet_path.is_file():
        sheet = json.loads(sheet_path.read_text())
        beat = next(b for b in sheet["beats"] if b["beat_id"] == beat_id)
        return float(beat.get("actual_duration_s", DURATIONS[beat_id]))
    return float(DURATIONS[beat_id])

def layout_cards(beat_id):
    """Construct geometry only; the serial build owns video rendering."""
    props = DATA[beat_id]
    title, title_lines = _wrapped(props["title"], TITLE_SIZE, CARD_WIDTH,
                                  bold=True, centered=True)
    cards = []
    all_lines = list(title_lines)
    for item in props["items"]:
        label, label_lines = _wrapped(item["label"], LABEL_SIZE, TEXT_WIDTH, bold=True)
        sub, sub_lines = _wrapped(item["sub"], BODY_SIZE, TEXT_WIDTH)
        words = VGroup(label, sub).arrange(DOWN, buff=LABEL_GAP, aligned_edge=LEFT)
        height = max(.68, words.height + 2 * CARD_PAD)
        panel = RoundedRectangle(width=CARD_WIDTH, height=height,
                                 corner_radius=.06, stroke_width=0,
                                 fill_color=PILL, fill_opacity=1)
        words.move_to(panel.get_left() + RIGHT * (.43 + words.width / 2))
        icon_path = (Path.home() / "brutalist.art" / "runtime" / "remotion"
                     / "public" / "form-b-icons" / (item["icon"] + ".svg"))
        if not icon_path.is_file():
            raise RuntimeError("Required stock card icon is unavailable: " + item["icon"])
        icon = SVGMobject(str(icon_path))
        icon.set_color(INK)
        icon.scale_to_fit_width(.28)
        icon.move_to(panel.get_left() + RIGHT * .22)
        card = VGroup(panel, icon, words)
        cards.append((item["cueFrame"], card))
        all_lines.extend(label_lines + sub_lines)
    total = title.height + TITLE_GAP + sum(card.height for _, card in cards)
    total += ROW_GAP * (len(cards) - 1)
    if total > SAFE_TOP - SAFE_BOTTOM:
        raise RuntimeError("Preserved-word card stack exceeds the native portrait safe zone")
    top = (SAFE_TOP + SAFE_BOTTOM) / 2 + total / 2
    title.move_to(UP * (top - title.height / 2))
    cursor = top - title.height - TITLE_GAP
    for _, card in cards:
        card.move_to(UP * (cursor - card.height / 2))
        cursor -= card.height + ROW_GAP
    group = VGroup(title, *(card for _, card in cards))
    if group.get_top()[1] > SAFE_TOP + 1e-6 or group.get_bottom()[1] < SAFE_BOTTOM - 1e-6:
        raise RuntimeError("Card geometry exceeds the native vertical safe zone")
    if group.get_left()[0] < -2.025 or group.get_right()[0] > 2.025:
        raise RuntimeError("Card geometry exceeds the native horizontal safe zone")
    return title, cards, {
        "top": float(group.get_top()[1]), "bottom": float(group.get_bottom()[1]),
        "left": float(group.get_left()[0]), "right": float(group.get_right()[0]),
        "height": float(total),
        "minimum_line_height_px": float(min(t.height for t in all_lines) * 480),
        "font_sizes": {"title": TITLE_SIZE, "label": LABEL_SIZE, "body": BODY_SIZE},
        "title_lines": len(title_lines),
        "duration_s": _duration(beat_id),
        "cue_frames": [cue for cue, _ in cards],
    }

class _PortraitCards(Scene):
    beat_id = ""
    def construct(self):
        config.frame_width = FRAME_WIDTH
        config.frame_height = FRAME_HEIGHT
        self.camera.frame_width = FRAME_WIDTH
        self.camera.frame_height = FRAME_HEIGHT
        self.camera.background_color = PAGE
        title, cards, _ = layout_cards(self.beat_id)
        self.add(title)
        elapsed = 0.0
        for cue_frame, card in cards:
            cue = float(cue_frame) / 24
            if cue > elapsed:
                self.wait(cue - elapsed)
                elapsed = cue
            self.add(card)
        remaining = _duration(self.beat_id) - elapsed
        if remaining < -1e-6:
            raise RuntimeError("A card reveal is outside its locked narration clock")
        if remaining > 0:
            self.wait(remaining)

class B01SHIFT_Cards(_PortraitCards):
    beat_id = "B01SHIFT"

class B02RESULTS_Cards(_PortraitCards):
    beat_id = "B02RESULTS"

class B03CERT_Cards(_PortraitCards):
    beat_id = "B03CERT"

class B05EXPLORE_Cards(_PortraitCards):
    beat_id = "B05EXPLORE"

class B06RL_Cards(_PortraitCards):
    beat_id = "B06RL"

class B07NEXT_Cards(_PortraitCards):
    beat_id = "B07NEXT"
