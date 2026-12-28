"""scenes.py - Manim scenes for trajectory-search.

*The Search Spends Your Margin.* - ai-explainer, claude-hai, Ep. 20.

PALETTE (Claude fidelity, per skills/make/ai-explainer/SKILL.md)
  cream  #F2F0E9  ground
  ink    #3D3929  all body text
  soft   #6E6A57  secondary text / citations      (4.7:1 on cream)
  ghost  #B9B4A0  STROKES AND FILLS ONLY - never text (2.0:1, fails WCAG)
  acc    #D97757  terracotta - the ONE accent, as a MARK: rule, ring, fill, chip
  accT   #A44A32  the darkened accent for accented TEXT (4.7:1 on cream)

COLOUR CONTRACT FOR THIS REEL - and it never flips
  On the PLATES, terracotta is THE ANSWER THE SEARCH IS AFTER: the
  gravity-assist route, the global optimum, the single path traced through
  the tree. Ink is everything it has to get through - the cost surface, the
  direct route, the twenty-four failed descents.

    B03  fuel.png     the assisted route low on the curve, direct high on it
    B04  assist.png   the outgoing leg, and the faster heliocentric velocity
    B05  tree.png     one route through five trillion
    B06  land.png     the optimum of each panel
    B07  descent.png  the ring nobody reached

  AND THE THIRD VALUE IS LOAD-BEARING. Inside a landscape panel, CREAM IS
  NOT "CHEAP" - it means the itinerary does not exist, because the flyby
  cannot bend far enough even skimming the planet. 92.3% of the assisted
  grid is that. The first version of land.png ran its ramp the other way,
  so the cheap cells came out near-white and were indistinguishable from
  the holes; the two things the plate exists to separate were rendered in
  almost the same colour. B06 teaches the legend out loud for that reason.

  OFF the plates, terracotta is the ordinary house accent: one emphasis per
  beat. That is not a second meaning for the colour, it is the brand's
  normal use of it, and no beat puts a plate's population next to an accent
  that means emphasis.

THIS FILE IS ASPECT-AWARE - IT RENDERS BOTH CUTS
  The reel ships in 16:9 (3840x2160) and 9:16 (2160x3840). Manim keeps
  frame_height = 8.0 in both, so the VERTICAL band plan is identical either
  way; only the horizontal extent changes - x +-6.15 landscape, x +-1.80
  portrait. Portrait is NOT a crop: it restacks.

  EVERY SCENE PLAYS THE SAME NUMBER OF REVEALS IN BOTH ASPECTS. No self.play()
  sits inside an `if PORTRAIT` branch - only COORDINATES differ. That is what
  makes RT_PORTRAIT unnecessary: the pacing solve runs once, in landscape, and
  is correct for portrait too. Add a portrait-only reveal and you have just
  bought yourself an RT_PORTRAIT line.

  AND ONLY COORDINATES. Ep. 19 shipped a 9:16 master in which a P() picked a
  LONGER portrait string that absorbed the line below it - while that line
  went on rendering - so portrait stated the same fact twice, one line apart,
  past GATE A, W, B and V. Where a P() here picks a different string, it
  picks a SHORTER one, and nothing is left behind.

LAYOUT BAND PLAN (every scene obeys it - this is what keeps the gates green)
                        landscape      portrait
  title                   +3.02          +3.14
  hairline                +2.66          +2.84
  the figure       +2.40 .. -1.90   +2.62 .. -2.02
  the closing line        -2.50          -2.42   (terracotta rule 0.28 below)
  the citation            -3.20          -2.95
  the wordmark bug        -3.12          -3.28   (right-anchored, LOGO LAW)

PLATES - all five from assets/gen_traj.py, which asserts NINE claims and
writes nothing if any fails. Plates carry IMAGERY ONLY; every label on screen
is placed here, OUTSIDE the plate, because a plate arrives as an ImageMobject
and GATE B is nearly blind to its interior.

PLATE GEOMETRY - ph = pw * (ih/iw). Do this arithmetic, do not assume it.
      fuel    1880x760   0.40426      assist  1880x700   0.37234
      tree    1880x680   0.36170      land    1880x900   0.47872
      descent 1880x820   0.43617
  The landscape figure band is 4.30 units tall, so land.png - the tallest of
  them - caps at pw 8.98 and runs narrower still on the beats that need two
  label rows underneath.

B08 HAS NO PLATE. Its three bars must GROW to 13.66, 18.60 and then crawl
past both to 32.0 -- that motion IS the beat -- and a plate is a still image.
The numbers are the ones gen_traj.py asserts (C3, C4, C7), restated here as
constants.

GATE NOTES (inherited; every one of these was paid for on Eps. 03-19)
  - import numpy as np explicitly: GATE A's stub does not re-export it.
  - Never build a Line from a Text's get_left(); under the stub a Text has no
    width and the coordinates land off-frame. Use _underline() / _strike().
  - Never position a label from another Text's .width either - same reason.
    Position from the CONTAINER.
  - A strike-through must set _qc_intentional or GATE B calls it text-on-curve.
  - _strike() centres on the MEDIAN glyph top/bottom, i.e. the x-height band,
    NOT on get_center(): a bbox centre rises with ascenders, so the same code
    is right or wrong depending on which letters the sentence happens to use.
  - ImageMobject is not a VMobject: group it with Group, never VGroup.
  - A plate's IMAGE is invisible to GATE B but its FRAME is a Rectangle and
    therefore a curve, so a label crossing a plate's OUTLINE is caught and a
    label inside it is not. Every landscape plate with a right-hand column
    clears that column (2.52..5.96) by at least 0.32.
  - NEVER write `pat[0] +- pw * k` for a label OUTSIDE a plate. Landscape
    pw 6.2 inside a 12.3-unit frame is fine; portrait pw 3.4 in a 3.6-unit
    frame is not.
  - NEVER use a glyph outside the font's coverage. EB Garamond has no "check"
    character and Ep. 09 rendered it as stray digits; it has no degree sign
    either, so this reel writes "72 degrees". Words, not symbols.
  - Leave >= 0.15 units between any two elements, and compute both boxes
    first: rendered EB Garamond runs about 0.0093 Manim units of height per
    font_size point, so a 30 pt value is 0.28 tall, not the ~0.18 a quick
    estimate assumes. Ep. 19 closed a numeral to 0.09 units of its caption
    and shipped it past a 20/20 strict GATE B, because GATE B samples FRAMES
    and needs real overlap.
  - Where a row PITCH is fixed by something else, size the type to the pitch
    rather than moving the rows.
  - Give every scene its footer EARLY. GATE V samples each beat at 50% and
    85%, and a beat whose chrome arrives in the last play reads as underfill.
  - Same-colour-on-same-colour is invisible to EVERY gate. Read the frames.
  - Stay inside the proven animation vocabulary: FadeIn, Create, Write,
    GrowFromEdge. All four are in GATE A's stub.
  - Render ONE Manim process at a time per reel folder, and never while
    Remotion is rendering into the same folder.
"""
from manim import *
import numpy as np
import glob
import os
from pathlib import Path

# ── EB Garamond, registered from the toolkit's bundled fonts ─────────────────
SERIF = None
try:
    import manimpango
    _homes = [os.environ.get("ART_HOME") or "",
              r"E:/NEU/Jobs/Humanitarians_AI/brutalist.art"]
    for _h in _homes:
        if not _h:
            continue
        for _f in glob.glob(os.path.join(_h, "runtime", "fonts", "EB_Garamond",
                                         "static", "*.ttf")):
            manimpango.register_font(_f)
    if "EB Garamond" in manimpango.list_fonts():
        SERIF = "EB Garamond"
except Exception:
    SERIF = None

HERE = Path(__file__).resolve().parent
PLOTS = HERE / "assets" / "plots"

# ── Palette ──────────────────────────────────────────────────────────────────
BG = ManimColor("#F2F0E9")
INK = ManimColor("#3D3929")
SOFT = ManimColor("#6E6A57")
GHOST = ManimColor("#B9B4A0")
ACC = ManimColor("#D97757")
ACCT = ManimColor("#A44A32")
CARD = ManimColor("#FFFFFF")
RULE = ManimColor("#D9D4C4")

# ── The aspect switch ────────────────────────────────────────────────────────
# Manim CE takes pixel dimensions from `-r W,H` but does NOT recompute
# frame_width, so a portrait render would otherwise keep the 16:9 default of
# 14.22 units and lay every scene out at a third of its intended size.
try:
    _pw, _ph = config.pixel_width, config.pixel_height
    if _pw and _ph and abs(config.frame_width
                           - config.frame_height * _pw / _ph) > 0.01:
        config.frame_width = config.frame_height * (_pw / _ph)
except Exception:
    pass

PORTRAIT = float(config.frame_width) < float(config.frame_height)


def P(landscape, portrait):
    """Pick a value per aspect. Reads as a table at the call site."""
    return portrait if PORTRAIT else landscape


X_MAX = P(6.15, 1.80)
Y_MAX = 3.30
TITLE_Y, HAIR_Y = P(3.02, 3.14), P(2.66, 2.84)
FIG_TOP, FIG_BOT = P(2.40, 2.62), P(-1.90, -2.02)
CLOSE_Y = P(-2.50, -2.42)
CITE_Y, BUG_Y = P(-3.20, -2.95), P(-3.12, -3.28)
TITLE_W = P(11.4, 3.42)
CLOSE_W = P(8.8, 3.44)
CITE_W = P(8.4, 3.44)
FIG_MID = (FIG_TOP + FIG_BOT) / 2


# ── Type helpers ─────────────────────────────────────────────────────────────
def _t(txt, size=26, color=None, weight=None):
    kw = {"font_size": size, "color": color if color is not None else INK}
    if SERIF:
        kw["font"] = SERIF
    if weight:
        kw["weight"] = weight
    return Text(txt, **kw)


def _fit(m, max_w, at=None):
    if m.width > max_w:
        m.scale(max_w / m.width)
    if at is not None:
        m.move_to(at)
    return m


def _card(w, h, at, radius=0.16, stroke=GHOST, sw=1.8):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            color=stroke, stroke_width=sw,
                            fill_color=CARD, fill_opacity=1.0).move_to(at)


def _underline(m, color=ACC, sw=4, buff=0.14, pad=0.10):
    ln = Line(LEFT, RIGHT, color=color, stroke_width=sw)
    ln.set_width(max(float(m.width) + pad * 2, 0.4))
    ln.next_to(m, DOWN, buff=buff)
    return ln


def _strike(m, color=ACC, sw=4, pad=0.16):
    """Struck-through rule, centred on the X-HEIGHT. `_qc_intentional` exempts
    it from GATE B's TEXT-ON-CURVE rule, which is what that hook exists for.

    The MEDIAN glyph top and bottom recover the x-height band itself, whatever
    the handful of ascenders do. A bbox centre would ride up with them -- and
    would look correct on any string that happens to contain a descender.
    """
    ln = Line(LEFT, RIGHT, color=color, stroke_width=sw)
    ln.set_width(max(float(m.width) + pad * 2, 0.4))
    glyphs = [g for g in m.family_members_with_points()]
    if glyphs:
        tops = sorted(g.get_top()[1] for g in glyphs)
        bots = sorted(g.get_bottom()[1] for g in glyphs)
        k = len(tops) // 2
        y = (tops[k] + bots[k]) / 2.0
    else:
        y = m.get_center()[1]
    ln.move_to([m.get_center()[0], y, 0])
    ln._qc_intentional = True
    return ln


def chrome(scene, title, cite=None):
    head = _fit(_t(title, size=P(36, 30), weight="BOLD"), TITLE_W, [0, TITLE_Y, 0])
    hair = Line([-(X_MAX - 0.10), HAIR_Y, 0], [X_MAX - 0.10, HAIR_Y, 0],
                color=RULE, stroke_width=2.4)
    bug = _t("@HumanitariansAI", size=P(19, 17), color=SOFT)
    bug.move_to([0, BUG_Y, 0]).align_to([X_MAX, 0, 0], RIGHT)
    scene.play(FadeIn(head, shift=DOWN * 0.12), Create(hair), FadeIn(bug),
               run_time=0.8)
    group = VGroup(head, hair, bug)
    if cite:
        c = _fit(_t(cite, size=P(17, 14), color=SOFT), CITE_W)
        if PORTRAIT:
            c.move_to([0, CITE_Y, 0])
        else:
            c.move_to([0, CITE_Y, 0]).align_to([-X_MAX, 0, 0], LEFT)
        scene.play(FadeIn(c), run_time=0.4)
        group.add(c)
    return group


def closer(scene, text, cx=None, size=None):
    cx = P(-0.6, 0.0) if cx is None else cx
    line = _fit(_t(text, size=size or P(31, 26), color=ACCT, weight="BOLD"),
                CLOSE_W, [cx, CLOSE_Y, 0])
    under = _underline(line, buff=0.16)
    scene.play(FadeIn(line, shift=UP * 0.10), run_time=0.75)
    scene.play(Create(under), run_time=0.4)
    return VGroup(line, under)


# ── Plate helpers ────────────────────────────────────────────────────────────
# Measured once from the generator's own canvas sizes. Hard-coded rather than
# read from disk so GATE A (which runs with no plates present) gets the same
# geometry the real render does.
_RATIO = {
    "fuel.png": 760.0 / 1880.0,
    "assist.png": 700.0 / 1880.0,
    "tree.png": 680.0 / 1880.0,
    "land.png": 900.0 / 1880.0,
    "descent.png": 820.0 / 1880.0,
}


def _ratio(name):
    return _RATIO.get(name, 0.5)


def _plate_h(name, w):
    return w * _ratio(name)


def _plate(name, w, at, frame=True, opacity=1.0):
    """A plate, framed like a figure in a paper.

    Returns a `Group`: ImageMobject is not a VMobject. Falls back to a blank
    plate if the asset is missing so a scene can never fail to render.
    """
    path = PLOTS / name
    parts = []
    hh = w * _ratio(name)
    try:
        img = ImageMobject(str(path))
        img.width = w
        img.move_to(at)
        if opacity < 1.0:
            img.set_opacity(opacity)
        hh = float(img.height)
        parts.append(img)
    except Exception:
        parts.append(Rectangle(width=w, height=hh, color=CARD, fill_color=CARD,
                               fill_opacity=1, stroke_width=0).move_to(at))
    if frame:
        parts.append(Rectangle(width=w, height=hh, color=GHOST, stroke_width=1.6,
                               fill_opacity=0).move_to(at))
    return Group(*parts)


def _legend_row(text, at, w, col, size=18):
    """A filled dot and its label, centred on `at`, fitted to `w`.

    STUB-SAFE: the label is positioned from the CONTAINER, never from its own
    measured width -- under GATE A's geometry stub a Text has no width.

    THE GAP IS LOAD-BEARING. The label is CENTRED, so reserving too little
    between dot and label welds the first letter to the dot on exactly the one
    row whose text fills its width. Reserve 0.10 and centre in what is left.
    """
    r = 0.13
    mk = Dot(radius=r, color=col)
    mk.move_to([at[0] - w / 2.0 + r + 0.04, at[1], 0])
    lab = _t(text, size=size, color=INK)
    _fit(lab, w - 0.44)
    lab.move_to([at[0] + 0.22, at[1], 0])
    return VGroup(mk, lab)


def _bar(x_left, y, w, h, col=ACC, opacity=1.0, stroke=0):
    return Rectangle(width=max(float(w), 0.004), height=h, color=col,
                     fill_color=col, fill_opacity=opacity,
                     stroke_width=stroke).move_to([x_left + w / 2.0, y, 0])


def _track(x_left, y, w, h):
    """The 100% reference behind a bar, so a proportion reads as one."""
    return Rectangle(width=w, height=h, color=GHOST, fill_opacity=0.0,
                     stroke_width=1.6).move_to([x_left + w / 2.0, y, 0])


# ── Pacing: the scene fits the narration, not the other way round ────────────
def _beat_seconds():
    try:
        import json
        d = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
        return {b["beat_id"]: float(b.get("actual_duration_s") or 0)
                for b in d.get("beats", [])}
    except Exception:
        return {}


BEAT_SECONDS = _beat_seconds()

TAIL_TRIM = 0.18


class Paced(Scene):
    """A Scene that paces itself to its beat's measured narration."""

    BEAT = None
    RT = 1.0             # run_time multiplier
    RT_PORTRAIT = None   # None means "use RT in both aspects"
    HOLD = 0.0           # rest after each reveal
    _raw = False

    # WHY RT_PORTRAIT EXISTS (and why this reel needs none).
    # The pacing solve runs ONCE, in landscape. A scene whose portrait branch
    # plays FEWER reveals then underfills its beat and freezes on its last
    # frame. Every scene in THIS file plays the same reveals in both aspects,
    # so the landscape solve is correct for portrait. Keep it that way.

    @property
    def _rt(self):
        if PORTRAIT and self.RT_PORTRAIT:
            return float(self.RT_PORTRAIT)
        return float(self.RT)

    def play(self, *args, **kwargs):
        if self._raw:                      # re-entry from Scene.wait()
            return Scene.play(self, *args, **kwargs)
        kwargs["run_time"] = float(kwargs.get("run_time", 1.0)) * self._rt
        Scene.play(self, *args, **kwargs)
        if self.HOLD:
            self.wait(self.HOLD)

    def wait(self, duration=1.0, **kwargs):
        prev = self._raw
        self._raw = True
        try:
            Scene.wait(self, duration, **kwargs)
        finally:
            self._raw = prev

    def hold_to_beat(self, floor=0.35):
        """Hold the finished composition until the narration is done.

        Every scene must land UNDER its beat: compile.py pads a short clip by
        holding its last frame, which is invisible, while a clip LONGER than
        its beat is centre-cut and loses its closing line off both ends.
        """
        target = BEAT_SECONDS.get(self.BEAT or "", 0.0)
        now = float(getattr(getattr(self, "renderer", None), "time", 0.0) or 0.0)
        self.wait(max(floor, target - TAIL_TRIM - now) if target else floor)


# ─────────────────────────────────────────────────────────────────────────────
#  Plate placement, and plate-internal coordinates
# ─────────────────────────────────────────────────────────────────────────────
PLATE_X = -1.80        # landscape plates that carry a right-hand column
RCOL_X = 4.24          # centre of that column
RCOL_W = 3.44          # and its width: it spans x 2.52 .. 5.96

# The numbers gen_traj.py asserts. Restated here, not recomputed: a scene
# must never be able to disagree with the plate beside it.
DV_ASSIST = 13.66      # km/s, Earth -> Venus -> Mercury, best of 1,162,800  (C4)
DV_DIRECT = 18.60      # km/s, Earth -> Mercury direct, best of 27,360       (C3)
DV_MEDIAN = 32.0       # km/s, where steepest descent typically stops        (C7)
RATIO_ASSIST = 78      # wet/dry mass ratio at Isp 320 s                     (C9)
RATIO_DIRECT = 376
HOLES = 92             # % of assisted itineraries that do not exist         (C5)
ALT_BEST = 463         # km, the Venus altitude the winner needs             (C8)
ALT_ASK = 1000         # km, the clearance the falsification beat asks for
DV_ASK = 15.17         # km/s, the best route that respects it
DV_PENALTY = 1507      # m/s, what that costs
STARTS = 600
DV_MAX = 34.0          # the common scale B08's three bars are drawn against


def _marker_row(text, at, w, col, ringed=False, size=18):
    """A mark and its label, centred on `at`, fitted to `w`.

    STUB-SAFE: the label is positioned from the CONTAINER, never from its own
    measured width -- under GATE A's geometry stub a Text has no width.

    THE GAP IS LOAD-BEARING. The label is CENTRED, so reserving too little
    between mark and label welds the first letter to the mark on exactly the
    one row whose text fills its width. Reserve 0.10 and centre what is left.
    """
    r = 0.13
    parts = [Dot(radius=r, color=col).move_to([at[0] - w / 2.0 + r + 0.04,
                                               at[1], 0])]
    if ringed:
        parts.append(Circle(radius=r * 1.95, color=col, stroke_width=3.2)
                     .move_to(parts[0].get_center()))
    lab = _t(text, size=size, color=INK)
    _fit(lab, w - 0.46)
    lab.move_to([at[0] + 0.24, at[1], 0])
    parts.append(lab)
    return VGroup(*parts)


def _swatch_row(text, at, w, fill, stroke=GHOST, size=18):
    """Same as _marker_row, but the mark is a filled square.

    Used only for the one legend that has to name CREAM, which cannot be a
    dot: a cream dot on a cream page is invisible, so it needs an outline,
    and an outlined square reads as a sample of a surface where an outlined
    circle reads as another ring.
    """
    h = 0.26
    parts = [Rectangle(width=h, height=h, color=stroke, stroke_width=2.0,
                       fill_color=fill, fill_opacity=1.0)
             .move_to([at[0] - w / 2.0 + h / 2.0 + 0.04, at[1], 0])]
    lab = _t(text, size=size, color=INK)
    _fit(lab, w - 0.50)
    lab.move_to([at[0] + 0.26, at[1], 0])
    parts.append(lab)
    return VGroup(*parts)


def _stack(value, caption, at, w, col=INK, vs=30, cs=19):
    """A number over its caption, with the gap COMPUTED, not guessed.

    Rendered EB Garamond runs ~0.0093 Manim units of height per font_size
    point. Ep. 19 placed a 66 pt numeral over a 21 pt caption by eye and
    closed the gap to 0.09 units -- 28 px at 4K, which reads as contact --
    and every gate passed it. The arithmetic is three lines; do it.
    """
    vh, ch = 0.0093 * vs, 0.0093 * cs
    gap = 0.17
    v = _fit(_t(value, size=vs, color=col, weight="BOLD"), w)
    v.move_to([at[0], at[1] + (ch + gap) / 2.0, 0])
    c = _fit(_t(caption, size=cs, color=SOFT), w)
    c.move_to([at[0], at[1] - (vh + gap) / 2.0, 0])
    return VGroup(v, c)


# ═════════════════════════════════════════════════════════════════════════════
#  B01 — PRESENTER
# ═════════════════════════════════════════════════════════════════════════════
class B01_Presenter(Paced):
    BEAT, RT, HOLD = "B01", 1.550, 0.357

    def construct(self):
        self.camera.background_color = BG
        name = _fit(_t("OM MALI", size=P(54, 44), weight="BOLD"),
                    P(5.00, 3.20))
        name.move_to([P(-3.10, 0.0), P(1.40, 2.05), 0])
        rule = _underline(name, buff=0.18)
        role = _fit(_t("Humanitarians AI - presenter", size=P(22, 19),
                       color=SOFT), P(4.90, 3.20))
        role.move_to([P(-3.10, 0.0), P(0.60, 1.35), 0])
        self.play(Write(name), run_time=0.9)
        self.play(Create(rule), FadeIn(role), run_time=0.5)

        # THE CHROME GOES IN EARLY, NOT LAST. These two are the only content
        # in the lower band, and revealing them in the final play leaves the
        # bottom half of the frame empty for most of the beat -- GATE V read
        # 30% fill against a 55% floor when Ep. 17 did it the other way round.
        ser = _t("Ep. 20", size=P(21, 19), color=SOFT)
        ser.move_to([0, CLOSE_Y, 0])
        bug = _t("@HumanitariansAI", size=P(19, 17), color=SOFT)
        bug.move_to([0, BUG_Y, 0]).align_to([X_MAX, 0, 0], RIGHT)
        self.play(FadeIn(ser), FadeIn(bug), run_time=0.45)

        cw, ch = P(5.30, 3.44), P(2.60, 2.30)
        cx, cy = P(2.95, 0.0), P(0.50, -0.70)
        card = _card(cw, ch, [cx, cy, 0])
        self.play(Create(card), run_time=0.5)

        # Landscape divides the card left/right; portrait divides it
        # top/bottom, because two 1.7-unit columns would shrink the type below
        # the legibility floor. Same mobjects, same plays, different places.
        if PORTRAIT:
            split = Line([cx - cw / 2.0 + 0.10, cy, 0],
                         [cx + cw / 2.0 - 0.10, cy, 0],
                         color=RULE, stroke_width=2.2)
            a_at = [cx, cy + ch * 0.25, 0]
            b_at = [cx, cy - ch * 0.25, 0]
            half_w = cw - 0.56
        else:
            split = Line([cx, cy - ch / 2.0 + 0.10, 0],
                         [cx, cy + ch / 2.0 - 0.10, 0],
                         color=RULE, stroke_width=2.2)
            a_at = [cx - cw * 0.25, cy, 0]
            b_at = [cx + cw * 0.25, cy, 0]
            half_w = cw * 0.5 - 0.34
        self.play(Create(split), run_time=0.35)

        a1 = _fit(_t("THE SEARCH", size=P(26, 23), weight="BOLD"), half_w)
        a1.move_to([a_at[0], a_at[1] + P(0.28, 0.24), 0])
        a2 = _fit(_t("was the easy part", size=P(20, 18), color=SOFT), half_w)
        a2.move_to([a_at[0], a_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2), run_time=0.55)

        b1 = _fit(_t("THE LIMITS", size=P(26, 23), color=ACCT, weight="BOLD"),
                  half_w)
        b1.move_to([b_at[0], b_at[1] + P(0.28, 0.24), 0])
        b2 = _fit(_t("were the problem", size=P(20, 18), color=SOFT), half_w)
        b2.move_to([b_at[0], b_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(b1, shift=DOWN * 0.06), FadeIn(b2), run_time=0.55)

        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B02 — ONE BREATH  (EXECUTIVE-SUMMARY LAW: the BLUF, before any specific)
# ═════════════════════════════════════════════════════════════════════════════
class B02_OneBreath(Paced):
    BEAT, RT, HOLD = "B02", 1.550, 0.970

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "The whole idea, in one breath.")

        # THE CARD FILLS THE BAND. Inherited at 3.44 tall centred on +0.35,
        # which left the bottom quarter of the 16:9 frame holding nothing but
        # the wordmark -- FILL-THE-CANVAS LAW, and invisible to every gate,
        # because an empty region breaks no margin and collides with nothing.
        # Found by opening the frame. The portrait width also comes down to
        # 3.80: at 4.00 the card spanned +-2.00 against a +-1.95 safe area.
        cw, ch = P(10.40, 3.80), P(4.40, 4.60)
        cy = P(0.05, 0.10)
        card = _card(cw, ch, [0, cy, 0])
        self.play(Create(card), run_time=0.55)

        ys = (cy + ch * 0.30, cy, cy - ch * 0.30)
        heads = ("FUEL IS EXPONENTIAL",
                 "THE MAP IS MOSTLY HOLES",
                 "AND THE WINNER SPENDS YOUR MARGIN")
        subs = ("so a detour can be cheaper than a straight line",
                "92 per cent of the good-looking routes do not exist",
                None)
        for i, (h, sub, y) in enumerate(zip(heads, subs, ys)):
            col = ACCT if i == 2 else INK
            ht = _fit(_t(h, size=P(29, 23), color=col, weight="BOLD"),
                      cw - 0.70)
            ht.move_to([0, y + P(0.20, 0.17), 0])
            if sub:
                st = _fit(_t(sub, size=P(20, 17), color=SOFT), cw - 0.90)
                st.move_to([0, y - P(0.22, 0.19), 0])
                self.play(FadeIn(ht, shift=DOWN * 0.06), FadeIn(st),
                          run_time=0.6)
            else:
                un = _underline(ht, buff=0.14)
                self.play(FadeIn(ht, shift=DOWN * 0.06), run_time=0.6)
                self.play(Create(un), run_time=0.4)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B03 — FUEL. The rocket equation, on a LINEAR axis.
# ═════════════════════════════════════════════════════════════════════════════
class B03_Fuel(Paced):
    BEAT, RT, HOLD = "B03", 1.550, 0.863

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Fuel is not linear.",
               cite="Rocket equation, Isp 320 s. Both routes computed in "
                    "assets/gen_traj.py (C3, C4, C9).")

        pw = P(7.60, 3.44)
        pat = [P(PLATE_X, 0.0), P(0.35, 1.78), 0]
        plate = _plate("fuel.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        # A CAPTION UNDER A PLATE IS READ AS THE X AXIS. This one first said
        # "propellant, as a multiple of dry mass" -- which is the Y axis --
        # while sitting exactly where an x-axis label goes. The two readouts
        # on the right already quantify Y at both markers, so this names X.
        ax = _fit(_t("left to right: the speed change the mission must buy",
                     size=P(19, 16), color=SOFT), P(7.20, 3.44))
        ax.move_to([P(PLATE_X, 0.0), P(-1.72, 0.52), 0])
        self.play(FadeIn(ax), run_time=0.45)

        # THE COLUMN'S VERTICAL ORDER MATCHES THE CURVE'S. 18.60 sits HIGH on
        # the plate and 13.66 sits LOW, so the labels sit that way too. The
        # first version had them the other way round, so the eye tracking the
        # terracotta marker up to its label crossed the ink one. Nothing
        # overlapped, every number was right, and the pair taught against the
        # figure they were labelling.
        # Landscape stacks the two readouts in the right column; portrait
        # puts them side by side, because two stacks of three lines in a
        # 4.6-unit band would leave 0.05 between rows.
        col_w = P(RCOL_W, 1.66)
        a_at = [P(RCOL_X, -0.88), P(-1.14, -0.52), 0]
        d_at = [P(RCOL_X, 0.88), P(1.02, -0.52), 0]

        g1 = _stack("13.66 km/s", "one Venus flyby", a_at, col_w, ACCT,
                    vs=P(30, 24), cs=P(19, 16))
        r1 = _fit(_t("%d x dry mass" % RATIO_ASSIST, size=P(22, 18),
                     color=ACCT, weight="BOLD"), col_w)
        r1.move_to([a_at[0], a_at[1] - P(0.62, 0.58), 0])
        self.play(FadeIn(g1, shift=LEFT * 0.06), FadeIn(r1), run_time=0.8)

        g2 = _stack("18.60 km/s", "flying direct", d_at, col_w, INK,
                    vs=P(30, 24), cs=P(19, 16))
        r2 = _fit(_t("%d x dry mass" % RATIO_DIRECT, size=P(22, 18),
                     color=INK, weight="BOLD"), col_w)
        r2.move_to([d_at[0], d_at[1] - P(0.62, 0.58), 0])
        self.play(FadeIn(g2, shift=LEFT * 0.06), FadeIn(r2), run_time=0.8)

        closer(self, "a quarter less speed, five times less rocket")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B04 — THE FLYBY. Two frames, one turn.
# ═════════════════════════════════════════════════════════════════════════════
class B04_Assist(Paced):
    BEAT, RT, HOLD = "B04", 1.550, 0.758

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "A flyby is free.",
               cite="Venus, v-infinity 6.0 km/s, 300 km periapsis. Turn "
                    "angle and both frames from assets/traj.py.")

        pw = P(9.00, 3.44)
        ph = _plate_h("assist.png", pw)
        pat = [0, P(FIG_TOP - ph / 2.0, 1.68), 0]
        plate = _plate("assist.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        # The plate is two panels, so the captions sit UNDER each panel, not
        # in a right column. Landscape: a pair at +-pw/4. Portrait: the two
        # panels stack in the image, so the captions stack too.
        lx = P(-pw / 4.0, 0.0)
        rx = P(pw / 4.0, 0.0)
        ny = P(-1.35, -0.20)
        vy = P(-1.80, -0.66)

        n1 = _fit(_t("IN THE PLANET'S FRAME", size=P(22, 19), weight="BOLD"),
                  P(4.20, 3.44))
        n1.move_to([lx, ny, 0])
        v1 = _fit(_t("same speed, turned 72 degrees", size=P(19, 16),
                     color=SOFT), P(4.20, 3.44))
        v1.move_to([lx, vy, 0])
        self.play(FadeIn(n1, shift=DOWN * 0.06), FadeIn(v1), run_time=0.7)

        n2 = _fit(_t("IN THE SUN'S FRAME", size=P(22, 19), color=ACCT,
                     weight="BOLD"), P(4.20, 3.44))
        n2.move_to([rx, P(ny, -1.12), 0])
        v2 = _fit(_t("30.7 km/s becomes 37.7", size=P(19, 16), color=SOFT),
                  P(4.20, 3.44))
        v2.move_to([rx, P(vy, -1.58), 0])
        self.play(FadeIn(n2, shift=DOWN * 0.06), FadeIn(v2), run_time=0.7)

        closer(self, "the planet pays, and never misses it")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B05 — THE TREE. Four decisions, five trillion routes.
# ═════════════════════════════════════════════════════════════════════════════
class B05_Tree(Paced):
    BEAT, RT, HOLD = "B05", 1.550, 0.408

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "A route is a sequence.",
               cite="4 bodies to depth 4, 200 launch dates, 40 times of "
                    "flight per leg. Counted in traj.route_count().")

        # 8.00 at PLATE_X spans -5.80..2.20, which clears the right column's
        # left edge (2.52) by exactly the 0.32 the band plan requires.
        pw = P(8.00, 3.44)
        pat = [P(PLATE_X, 0.0), P(0.40, 1.80), 0]
        plate = _plate("tree.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        rows = ("which planets", "in what order", "leaving when",
                "how long per leg")
        # The pitch is set by the column, not by the type: four rows plus a
        # two-line count have to share 4.30 units, so 0.42 is what there is,
        # and 19 pt (0.177 tall) clears 0.15 inside it.
        top = P(1.74, 0.42)
        pitch = P(0.42, 0.40)
        mobs = []
        for i, r in enumerate(rows):
            m = _fit(_t(r, size=P(19, 16), color=INK), col_w)
            m.move_to([P(RCOL_X, 0.0), top - i * pitch, 0])
            mobs.append(m)
        self.play(*[FadeIn(m, shift=LEFT * 0.05) for m in mobs], run_time=0.75)

        big = _fit(_t("5 TRILLION", size=P(38, 30), color=ACCT,
                      weight="BOLD"), col_w)
        big.move_to([P(RCOL_X, 0.0), P(-0.56, -1.22), 0])
        sub = _fit(_t("itineraries to rule out", size=P(19, 16), color=SOFT),
                   col_w)
        sub.move_to([P(RCOL_X, 0.0), P(-1.08, -1.68), 0])
        self.play(FadeIn(big, shift=UP * 0.08), FadeIn(sub), run_time=0.8)

        closer(self, "one of them is a mission")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B06 — THE LANDSCAPE. A complete surface, and one with 92% missing.
# ═════════════════════════════════════════════════════════════════════════════
class B06_Land(Paced):
    BEAT, RT, HOLD = "B06", 1.550, 0.657

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Two landscapes, one departure window.",
               cite="Earth-Mercury, departures 2027-2029. 27,360 direct "
                    "transfers and 1,162,800 assisted (C3, C4, C5).")

        pw = P(6.90, 3.44)
        ph = _plate_h("land.png", pw)
        # PORTRAIT IS NOT A SCALED LANDSCAPE HERE. land.png is the tallest
        # plate in the reel (ratio 0.479), so at the portrait width of 3.44
        # it is 1.65 units tall and the whole 4.64-unit band has to be
        # budgeted downward from FIG_TOP rather than guessed. The first
        # version hung the plate at a literal y of 1.98, which put its top
        # 0.18 above FIG_TOP and 0.04 off the hairline, and then pushed the
        # 92% stack to -2.10 -- below FIG_BOT and straight through the
        # closing line. GATE B caught the text-on-text at 62%; the plate
        # overshoot it did not, because a plate's frame is still inside the
        # safe area.
        pat = [P(-2.30, 0.0), FIG_TOP - ph / 2.0, 0]
        plate = _plate("land.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        lx = P(pat[0] - pw / 4.0, -0.86)
        rx = P(pat[0] + pw / 4.0, 0.86)
        ny = P(-1.28, 0.62)
        vy = P(-1.74, 0.16)

        n1 = _fit(_t("DIRECT", size=P(22, 19), weight="BOLD"), P(3.20, 1.66))
        n1.move_to([lx, ny, 0])
        v1 = _fit(_t("18.60 km/s", size=P(25, 20), weight="BOLD"),
                  P(3.20, 1.66))
        v1.move_to([lx, vy, 0])
        n2 = _fit(_t("ONE VENUS FLYBY", size=P(22, 19), color=ACCT,
                     weight="BOLD"), P(3.20, 1.66))
        n2.move_to([rx, ny, 0])
        v2 = _fit(_t("13.66 km/s", size=P(25, 20), color=ACCT, weight="BOLD"),
                  P(3.20, 1.66))
        v2.move_to([rx, vy, 0])
        self.play(FadeIn(n1, shift=DOWN * 0.05), FadeIn(v1),
                  FadeIn(n2, shift=DOWN * 0.05), FadeIn(v2), run_time=0.85)

        # THE LEGEND IS NOT DECORATION. Cream inside a panel means NO ROUTE,
        # and a viewer who reads it as "cheap" learns the plate backwards.
        leg = _swatch_row("this means no route at all",
                          [P(RCOL_X, 0.0), P(1.40, -0.52), 0],
                          P(RCOL_W, 3.44), BG, size=P(18, 16))
        self.play(FadeIn(leg), run_time=0.55)

        g = _stack("%d%%" % HOLES, "of the flyby routes",
                   [P(RCOL_X, 0.0), P(0.10, -1.35), 0], P(RCOL_W, 3.44),
                   ACCT, vs=P(42, 30), cs=P(19, 16))
        self.play(FadeIn(g, shift=UP * 0.06), run_time=0.7)

        closer(self, "cheaper, and almost entirely missing")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B07 — DOWNHILL. Twenty-four walks, twenty-four answers.
# ═════════════════════════════════════════════════════════════════════════════
class B07_Descent(Paced):
    BEAT, RT, HOLD = "B07", 1.550, 0.493

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "So walk downhill.",
               cite="Steepest neighbour descent on the assisted surface, "
                    "best second leg at each cell. 24 of 600 drawn (C6).")

        pw = P(8.00, 3.44)
        pat = [P(PLATE_X, 0.0), P(0.46, 1.84), 0]
        plate = _plate("descent.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        r1 = _marker_row("the best route", [P(RCOL_X, 0.0), P(1.52, 0.30), 0],
                         col_w, ACC, ringed=True, size=P(19, 17))
        self.play(FadeIn(r1, shift=LEFT * 0.05), run_time=0.55)

        r2 = _marker_row("where downhill stopped",
                         [P(RCOL_X, 0.0), P(0.74, -0.26), 0],
                         col_w, INK, size=P(19, 17))
        self.play(FadeIn(r2, shift=LEFT * 0.05), run_time=0.55)

        g = _stack("24 starts", "24 different answers",
                   [P(RCOL_X, 0.0), P(-0.72, -1.34), 0], col_w, INK,
                   vs=P(30, 24), cs=P(19, 16))
        self.play(FadeIn(g, shift=UP * 0.06), run_time=0.7)

        closer(self, "it stops wherever it started")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B08 — THE SCORE. Three bars against one scale.
# ═════════════════════════════════════════════════════════════════════════════
class B08_Score(Paced):
    BEAT, RT, HOLD = "B08", 1.550, 0.229

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Not slow. Wrong.",
               cite="%d random starts, steepest descent. Median landing and "
                    "both optima asserted in gen_traj.py (C3, C4, C6, C7)."
                    % STARTS)

        # THE TRACKS RUN THE FULL WIDTH. At 7.00 they stopped at x 1.70 and
        # left the right quarter of the frame holding nothing -- dead canvas
        # under a figure, which breaks no margin and so no gate sees it.
        # 8.60 ends at 3.30; the values then sit at a constant 4.25, which
        # clears the track end by 0.52.
        bar_l = P(-5.30, -1.62)
        bar_w = P(8.60, 2.30)
        bar_h = P(0.42, 0.34)
        lab_w = P(5.00, 2.74)
        val_x = P(4.25, 1.28)

        ys = (P(1.62, 1.66), P(0.26, 0.12), P(-1.10, -1.42))
        names = ("BEST ROUTE FOUND", "FLYING DIRECT INSTEAD",
                 "WHERE DOWNHILL LANDS")
        vals = (DV_ASSIST, DV_DIRECT, DV_MEDIAN)
        cols = (ACC, INK, INK)
        tcol = (ACCT, INK, INK)

        tracks = [_track(bar_l, y, bar_w, bar_h) for y in ys]
        self.play(*[Create(t) for t in tracks], run_time=0.6)

        def row(i, rt):
            n = _fit(_t(names[i], size=P(21, 17), color=tcol[i],
                        weight="BOLD"), lab_w)
            n.move_to([bar_l + lab_w / 2.0, ys[i] + P(0.44, 0.38), 0])
            b = _bar(bar_l, ys[i], bar_w * vals[i] / DV_MAX, bar_h, cols[i])
            # EVERY VALUE SITS AT A FIXED X past the end of the TRACK, not
            # past the end of its own bar. Ep. 19's GATE B caught a label
            # anchored to a 90% bar sitting on the track outline; the row
            # alignment already ties a number to its bar, so the x need not.
            v = _fit(_t("%.2f" % vals[i] if vals[i] < 20 else "%.1f" % vals[i],
                        size=P(26, 21), color=tcol[i], weight="BOLD"),
                     P(1.60, 0.70))
            v.move_to([val_x, ys[i], 0])
            self.play(FadeIn(n, shift=LEFT * 0.05), GrowFromEdge(b, LEFT),
                      FadeIn(v), run_time=rt)
            return b

        row(0, 0.8)
        row(1, 0.8)
        row(2, 0.9)

        # INK, NOT ACCENT. This line and the closer sat one above the other
        # in the same terracotta at nearly the same size, so the beat ended
        # on two competing emphases and the pair read as one repeated block.
        # The accent belongs to the best-route bar; this is the statistic and
        # the closer is the judgement. Both now align on the tracks' centre.
        note = _fit(_t("0 of %d random starts found the best route" % STARTS,
                       size=P(22, 17), color=INK, weight="BOLD"),
                    P(8.20, 3.44))
        note.move_to([P(-1.00, 0.0), P(-1.86, -2.00), 0])
        self.play(FadeIn(note, shift=UP * 0.06), run_time=0.6)

        closer(self, "worse than never leaving Earth's lane", cx=P(-1.00, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B09 — THE FLOOR.  The falsification, computed rather than cited.
# ═════════════════════════════════════════════════════════════════════════════
class B09_Floor(Paced):
    BEAT, RT, HOLD = "B09", 1.550, 0.405

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What the winner was actually buying.",
               cite="Same search, same grid, one constraint changed. "
                    "Asserted in gen_traj.py (C8).")

        # The card was 2.30 tall inside a 4.30 band, centred low, so a full
        # unit of nothing sat between the hairline and its top edge.
        cw, ch = P(10.60, 3.44), P(3.00, 4.10)
        cy = P(0.72, 0.42)
        card = _card(cw, ch, [0, cy, 0])
        self.play(Create(card), run_time=0.55)

        if PORTRAIT:
            split = Line([-cw / 2.0 + 0.12, cy, 0], [cw / 2.0 - 0.12, cy, 0],
                         color=RULE, stroke_width=2.2)
            ax, bx = 0.0, 0.0
            ay, by = cy + ch * 0.26, cy - ch * 0.26
            half = cw - 0.60
        else:
            split = Line([0, cy - ch / 2.0 + 0.12, 0],
                         [0, cy + ch / 2.0 - 0.12, 0],
                         color=RULE, stroke_width=2.2)
            ax, bx = -cw * 0.25, cw * 0.25
            ay = by = cy
            half = cw * 0.5 - 0.44
        self.play(Create(split), run_time=0.35)

        h1 = _fit(_t("THE MODEL'S FLOOR", size=P(21, 18), color=SOFT,
                     weight="BOLD"), half)
        h1.move_to([ax, ay + P(1.02, 0.70), 0])
        a1 = _fit(_t("%d km over Venus" % ALT_BEST, size=P(28, 23),
                     weight="BOLD"), half)
        a1.move_to([ax, ay + P(0.12, 0.14), 0])
        a2 = _fit(_t("best route: 13.66 km/s", size=P(20, 17), color=SOFT),
                  half)
        a2.move_to([ax, ay - P(0.78, 0.38), 0])
        self.play(FadeIn(h1), FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2),
                  run_time=0.8)

        h2 = _fit(_t("WHAT YOU SHOULD HAVE ASKED", size=P(21, 18), color=ACCT,
                     weight="BOLD"), half)
        h2.move_to([bx, by + P(1.02, 0.70), 0])
        b1 = _fit(_t("%d km of clearance" % ALT_ASK, size=P(28, 23),
                     color=ACCT, weight="BOLD"), half)
        b1.move_to([bx, by + P(0.12, 0.14), 0])
        b2 = _fit(_t("best route: %.2f km/s" % DV_ASK, size=P(20, 17),
                     color=SOFT), half)
        b2.move_to([bx, by - P(0.78, 0.38), 0])
        self.play(FadeIn(h2), FadeIn(b1, shift=DOWN * 0.06), FadeIn(b2),
                  run_time=0.8)

        pen = _fit(_t("the constraint nobody wrote down: +%s m/s"
                      % "{:,}".format(DV_PENALTY),
                      size=P(26, 20), color=ACCT, weight="BOLD"),
                   P(9.40, 3.44))
        pen.move_to([0, P(-1.55, -1.92), 0])
        self.play(FadeIn(pen, shift=UP * 0.07), run_time=0.65)

        closer(self, "it was never free")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B10 — THE REFRAME. Two claims struck, one kept.
# ═════════════════════════════════════════════════════════════════════════════
class B10_Reframe(Paced):
    BEAT, RT, HOLD = "B10", 1.550, 0.128

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What the search actually told you.")

        w = P(10.40, 3.44)
        l1 = _fit(_t("\"the optimiser found the best route\"",
                     size=P(28, 21), color=INK), w)
        l1.move_to([0, P(1.95, 1.74), 0])
        self.play(Write(l1), run_time=0.9)
        s1 = _strike(l1)
        self.play(Create(s1), run_time=0.45)

        l2 = _fit(_t("\"a lower number is a better mission\"",
                     size=P(28, 21), color=INK), w)
        l2.move_to([0, P(0.60, 0.42), 0])
        self.play(FadeIn(l2), run_time=0.7)
        s2 = _strike(l2)
        self.play(Create(s2), run_time=0.45)

        l3 = _fit(_t("it found the best route IN THE MODEL YOU WROTE",
                     size=P(30, 22), color=ACCT, weight="BOLD"), w)
        l3.move_to([0, P(-0.85, -0.96), 0])
        u3 = _underline(l3, buff=0.16)
        self.play(FadeIn(l3, shift=UP * 0.10), run_time=0.8)
        self.play(Create(u3), run_time=0.45)

        note = _fit(_t("it did not cheat - it spent the margin you left open",
                       size=P(21, 17), color=SOFT), P(9.60, 3.44))
        note.move_to([0, P(-2.15, -1.90), 0])
        self.play(FadeIn(note), run_time=0.55)
        self.hold_to_beat()
