"""scenes.py - Manim scenes for telemetry-anomalies.

*Ask It Five Times.* - ai-explainer, claude-hai, Ep. 21.

PALETTE (Claude fidelity, per skills/make/ai-explainer/SKILL.md)
  cream  #F2F0E9  ground
  ink    #3D3929  all body text
  soft   #6E6A57  secondary text / citations      (4.7:1 on cream)
  ghost  #B9B4A0  STROKES AND FILLS ONLY - never text (2.0:1, fails WCAG)
  acc    #D97757  terracotta - the ONE accent, as a MARK: rule, ring, fill, chip
  accT   #A44A32  the darkened accent for accented TEXT (4.7:1 on cream)

COLOUR CONTRACT FOR THIS REEL - and it never flips
  Terracotta is THE ONE CHANNEL THAT IS ACTUALLY FAILING, and THE RULE THAT
  CATCHES IT WELL. Ink is the other 2,499 channels, and the rule that does
  not.

    B03  wall.png     ... with ONE exception, below
    B04  drift.png    the onset, and the better rule's detection
    B05  flood.png    the 6-sigma marker: the best a threshold can do
    B07  persist.png  the five-in-a-row bar
    B09  latency.png  the better rule - which LOSES on the right-hand panel

  THE EXCEPTION IS LOAD-BEARING. On wall.png every trace is INK, including
  the failing one. That beat's claim is that you cannot find it by looking,
  and a terracotta line would have made the plate contradict its own
  sentence - the eye goes straight to the single coloured trace. The reveal
  is a ring drawn by THIS file, after the narration has asked, and then the
  zoom in B04. Colour a population you are claiming is indistinguishable and
  you have taught the opposite of the beat.

THIS FILE IS ASPECT-AWARE - IT RENDERS BOTH CUTS
  16:9 (3840x2160) and 9:16 (2160x3840). Manim keeps frame_height = 8.0 in
  both, so the VERTICAL band plan is identical either way; only the
  horizontal extent changes - x +-6.15 landscape, x +-1.80 portrait.
  Portrait is NOT a crop: it restacks.

  EVERY SCENE PLAYS THE SAME NUMBER OF REVEALS IN BOTH ASPECTS. No self.play()
  sits inside an `if PORTRAIT` branch - only COORDINATES differ. That is what
  makes RT_PORTRAIT unnecessary. And where a P() picks a different STRING it
  picks a SHORTER one, never a longer one that absorbs the line below it:
  Ep. 19 shipped a 9:16 master that stated one fact twice that way, past
  every gate.

LAYOUT BAND PLAN (every scene obeys it - this is what keeps the gates green)
                        landscape      portrait
  title                   +3.02          +3.14
  hairline                +2.66          +2.84
  the figure       +2.40 .. -1.90   +2.62 .. -2.02
  the closing line        -2.50          -2.42   (terracotta rule 0.28 below)
  the citation            -3.20          -2.95
  the wordmark bug        -3.12          -3.28   (right-anchored, LOGO LAW)

PLATES - all five from assets/gen_telemetry.py, which asserts NINE claims and
writes nothing if any fails. Plates carry IMAGERY ONLY; every label on screen
is placed here, OUTSIDE the plate, because a plate arrives as an ImageMobject
and GATE B is nearly blind to its interior.

PLATE GEOMETRY - ph = pw * (ih/iw). Do this arithmetic, do not assume it.
      wall    1880x820   0.43617      drift   1880x640   0.34043
      flood   1880x760   0.40426      persist 1880x760   0.40426
      latency 1880x700   0.37234

B06 AND B08 HAVE NO PLATE. B06 builds the precision ratio as a structured
equation (see _frac below) and B08's two rows must ARRIVE at their numbers on
the spoken figures - a plate is a still image.

MATH TYPESETTING (docs/MATH-TYPESETTING.md)
  There is no LaTeX and no matplotlib on this machine, so Manim's MathTex is
  unavailable. That doc forbids a silent fall back to a prose line, and it
  permits "an equivalent structured layout". _frac() is that: numerator and
  denominator are separate grouped mobjects, the bar is a real rule sized to
  the wider of the two, variables are ITALIC and operators upright. The
  algebra is checked against telemetry.precision() in FACTCHECK F4 - pretty
  typography is not a correctness check.

GATE NOTES (inherited; every one of these was paid for on Eps. 03-20)
  - import numpy as np explicitly: GATE A's stub does not re-export it.
  - Never build a Line from a Text's get_left(); under the stub a Text has no
    width and the coordinates land off-frame. Use _underline() / _strike().
  - Never position a label from another Text's .width either - same reason.
    Position from the CONTAINER.
  - A strike-through must set _qc_intentional or GATE B calls it text-on-curve.
  - _strike() centres on the MEDIAN glyph top/bottom, i.e. the x-height band.
  - ImageMobject is not a VMobject: group it with Group, never VGroup.
  - A plate's IMAGE is invisible to GATE B but its FRAME is a Rectangle and
    therefore a curve, so a label crossing a plate's OUTLINE is caught and a
    label inside it is not. Every landscape plate with a right-hand column
    clears that column (2.52..5.96) by at least 0.32.
  - NEVER write `pat[0] +- pw * k` for a label OUTSIDE a plate.
  - NEVER use a glyph outside the font's coverage. EB Garamond has no "check"
    character and no multiplication sign; this reel writes "x" and "sigma".
  - Leave >= 0.15 units between any two elements, and compute both boxes
    first: rendered EB Garamond runs ~0.0093 Manim units of height per
    font_size point, so a 30 pt value is 0.28 tall.
  - Budget a portrait band DOWNWARD FROM FIG_TOP, never from a literal y:
    Ep. 20's B06 hung a plate 0.18 above FIG_TOP and pushed its caption
    through the closing line.
  - Give every scene its footer EARLY. GATE V samples each beat at 50% and
    85%, and a beat whose chrome arrives in the last play reads as underfill.
  - Same-colour-on-same-colour is invisible to EVERY gate. Read the frames.
  - Stay inside the proven animation vocabulary: FadeIn, Create, Write,
    GrowFromEdge. All four are in GATE A's stub.
  - Render ONE Manim process at a time per reel folder, and never while
    Remotion is rendering into the same folder.
  - Compile with --height 2160 (16:9) and --height 3840 (9:16). compile.py
    DEFAULTS TO 720 and says nothing about it; Ep. 20 shipped a 720p pair for
    an hour before ffprobe caught it, and GATE V graded that proxy and
    invented four low-contrast failures that vanished at native resolution.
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
    "wall.png": 820.0 / 1880.0,
    "drift.png": 640.0 / 1880.0,
    "flood.png": 760.0 / 1880.0,
    "persist.png": 760.0 / 1880.0,
    "latency.png": 700.0 / 1880.0,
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

# The numbers gen_telemetry.py asserts. Restated here, not recomputed: a
# scene must never be able to disagree with the plate beside it.
N_CH = 2500
WALL_SHOWN = 96
SAMPLES_M = 21.6            # million readings a day                    (C1)
FP3 = 58316                 # false alarms a day at 3 sigma             (C3)
PRECISION_DEN = 58317       # 1 in this many alarms is real             (C4)
FP5_DAY = 12.4              # at 5 sigma                                (C5)
FP6_DAYS = 23               # at 6 sigma: one every N days              (C5)
FP35_YEARS = 884            # 3 sigma five in a row: one every N years  (C6)
QUIETER = 13757             # times fewer false alarms                  (C6)
SOONER_MIN = 67             # minutes earlier on the drift              (C7)
STEP_LATE_S = 10            # seconds later on a step fault             (C8)
ONSET_H = 4.0

# wall.png's failing cell, as fractions of the plate's size, measured from
# its centre. Printed by gen_telemetry.py from the grid it drew; never
# eyeballed, and it must be re-read if WALL_N or the padding changes.
WALL_RING_DX, WALL_RING_DY, WALL_RING_R = 0.1833, -0.0395, 0.0738


def _marker_row(text, at, w, col, ringed=False, size=18):
    """A mark and its label, centred on `at`, fitted to `w`.

    STUB-SAFE: the label is positioned from the CONTAINER, never from its own
    measured width -- under GATE A's geometry stub a Text has no width.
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


def _stack(value, caption, at, w, col=INK, vs=30, cs=19):
    """A number over its caption, with the gap COMPUTED, not guessed.

    Rendered EB Garamond runs ~0.0093 Manim units of height per font_size
    point. Ep. 19 placed a 66 pt numeral over a 21 pt caption by eye and
    closed the gap to 0.09 units -- 28 px at 4K, which reads as contact --
    and every gate passed it.
    """
    vh, ch = 0.0093 * vs, 0.0093 * cs
    gap = 0.17
    v = _fit(_t(value, size=vs, color=col, weight="BOLD"), w)
    v.move_to([at[0], at[1] + (ch + gap) / 2.0, 0])
    c = _fit(_t(caption, size=cs, color=SOFT), w)
    c.move_to([at[0], at[1] - (vh + gap) / 2.0, 0])
    return VGroup(v, c)


def _ital(txt, size, color=INK):
    """A variable. Italic, because MATH-TYPESETTING.md says variables are."""
    kw = {"font_size": size, "color": color, "slant": "ITALIC"}
    if SERIF:
        kw["font"] = SERIF
    return Text(txt, **kw)


def _frac(num, den, at, size=30, color=INK, bar_color=None):
    """A real fraction: grouped numerator, grouped denominator, a real bar.

    docs/MATH-TYPESETTING.md: "Set fractions with a real fraction bar when
    the grouping matters. Keep numerator and denominator visibly grouped."
    There is no LaTeX and no matplotlib on this machine, so MathTex is not
    available; that doc permits an equivalent structured layout and FORBIDS
    falling back to a prose line like "TP / (TP + FP)", which is exactly the
    ambiguous `a / b + c` string it names.

    `num` and `den` are already-built mobjects. The bar spans the wider of
    the two plus a little, and the two halves are centred on it.
    """
    gap = 0.0093 * size * 0.55
    w = max(float(num.width), float(den.width)) + 0.26
    bar = Line([at[0] - w / 2.0, at[1], 0], [at[0] + w / 2.0, at[1], 0],
               color=bar_color or color, stroke_width=4.0)
    num.move_to([at[0], at[1] + gap + float(num.height) / 2.0, 0])
    den.move_to([at[0], at[1] - gap - float(den.height) / 2.0, 0])
    return VGroup(num, bar, den)


# ═════════════════════════════════════════════════════════════════════════════
#  B01 — PRESENTER
# ═════════════════════════════════════════════════════════════════════════════
class B01_Presenter(Paced):
    BEAT, RT, HOLD = "B01", 1.550, 0.233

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

        # THE CHROME GOES IN EARLY, NOT LAST. GATE V samples at 50% and 85%,
        # and a beat whose lower band fills only in the final play reads as
        # underfill -- Ep. 17 measured 30% against a 55% floor that way.
        ser = _t("Ep. 21", size=P(21, 19), color=SOFT)
        ser.move_to([0, CLOSE_Y, 0])
        bug = _t("@HumanitariansAI", size=P(19, 17), color=SOFT)
        bug.move_to([0, BUG_Y, 0]).align_to([X_MAX, 0, 0], RIGHT)
        self.play(FadeIn(ser), FadeIn(bug), run_time=0.45)

        cw, ch = P(5.30, 3.44), P(2.60, 2.30)
        cx, cy = P(2.95, 0.0), P(0.50, -0.70)
        card = _card(cw, ch, [cx, cy, 0])
        self.play(Create(card), run_time=0.5)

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

        a1 = _fit(_t("THE DETECTOR", size=P(26, 23), weight="BOLD"), half_w)
        a1.move_to([a_at[0], a_at[1] + P(0.28, 0.24), 0])
        a2 = _fit(_t("was the easy part", size=P(20, 18), color=SOFT), half_w)
        a2.move_to([a_at[0], a_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2), run_time=0.55)

        b1 = _fit(_t("THE RULE", size=P(26, 23), color=ACCT, weight="BOLD"),
                  half_w)
        b1.move_to([b_at[0], b_at[1] + P(0.28, 0.24), 0])
        b2 = _fit(_t("was the problem", size=P(20, 18), color=SOFT), half_w)
        b2.move_to([b_at[0], b_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(b1, shift=DOWN * 0.06), FadeIn(b2), run_time=0.55)

        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B03 — THE WALL. Ninety-six channels, all of them ink.
# ═════════════════════════════════════════════════════════════════════════════
class B03_Wall(Paced):
    BEAT, RT, HOLD = "B03", 1.550, 0.106

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "One of these is failing.",
               cite="96 of 2,500 housekeeping channels, 12 hours at one "
                    "sample per 10 s. assets/gen_telemetry.py.")

        # 8.20 at x -1.90 spans -6.00..2.20, which clears the right column
        # (2.52) by the 0.32 the band plan requires and leaves 0.15 inside
        # X_MAX. At 7.60 the plate stopped at y -1.09 and left 1.4 units of
        # nothing between it and the closing line.
        pw = P(8.20, 3.44)
        ph = _plate_h("wall.png", pw)
        pat = [P(-1.90, 0.0), P(FIG_TOP - ph / 2.0 - 0.06, 1.42), 0]
        plate = _plate("wall.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        g = _stack("%d" % WALL_SHOWN, "channels drawn here",
                   [P(RCOL_X, 0.0), P(1.34, -0.70), 0], col_w, INK,
                   vs=P(40, 30), cs=P(19, 16))
        g2 = _stack("%s" % f"{N_CH:,}", "aboard the spacecraft",
                    [P(RCOL_X, 0.0), P(-0.56, -1.58), 0], col_w, INK,
                    vs=P(40, 30), cs=P(19, 16))
        self.play(FadeIn(g, shift=LEFT * 0.06), FadeIn(g2, shift=LEFT * 0.06),
                  run_time=0.8)

        # THE RING IS THE REVEAL, and it arrives only after the narration has
        # asked the viewer to look. Its position is derived from the
        # generator's own grid arithmetic, not placed by eye.
        rx = pat[0] + WALL_RING_DX * pw
        ry = pat[1] + WALL_RING_DY * ph
        ring = Circle(radius=WALL_RING_R * pw, color=ACC, stroke_width=4.0)
        ring.move_to([rx, ry, 0])
        self.play(Create(ring), run_time=0.7)

        closer(self, "it was there the whole time", cx=P(-1.90, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B04 — THE DRIFT, zoomed.
# ═════════════════════════════════════════════════════════════════════════════
class B04_Drift(Paced):
    BEAT, RT, HOLD = "B04", 1.550, 0.423

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "The same channel, on its own.",
               cite="Unit-variance noise, then a 0.55 sigma per hour drift "
                    "from hour four. Dashed bands: 3 and 6 sigma.")

        pw = P(8.20, 3.44)
        ph = _plate_h("drift.png", pw)
        pat = [0, P(FIG_TOP - ph / 2.0 - 0.30, 1.72), 0]
        plate = _plate("drift.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        # EVERY LABEL CLEARS THE PLATE'S OUTLINE. The onset caption was at
        # y -0.70 against a plate whose bottom edge is -0.69, so it lay on
        # the frame -- GATE B's text-on-curve, and correctly: a plate's
        # interior is invisible to the gate but its RECTANGLE is a curve.
        # The plate spans x +-4.10 here, so the sigma labels live in the
        # 2.05 units to its right, at the heights of the bands they name
        # (1 sigma = ph / 16 = 0.174 units).
        on = _fit(_t("the bearing starts to warm", size=P(20, 17),
                     color=ACCT, weight="BOLD"), P(4.40, 3.30))
        on.move_to([P(-2.40, 0.0), P(-1.05, 0.75), 0])
        self.play(FadeIn(on, shift=UP * 0.06), run_time=0.6)

        s3 = _fit(_t("3 sigma", size=P(21, 18), color=SOFT), P(1.80, 1.60))
        s3.move_to([P(5.10, -0.86), P(1.22, 0.20), 0])
        s6 = _fit(_t("6 sigma", size=P(21, 18), color=SOFT), P(1.80, 1.60))
        s6.move_to([P(5.10, 0.86), P(1.75, -0.30), 0])
        self.play(FadeIn(s3), FadeIn(s6), run_time=0.6)

        closer(self, "one channel is easy")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B05 — THE FLOOD.
# ═════════════════════════════════════════════════════════════════════════════
class B05_Flood(Paced):
    BEAT, RT, HOLD = "B05", 1.550, 0.157

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Now run it on all of them.",
               cite="%.1f million readings a day. alpha(k) = erfc(k/sqrt 2), "
                    "exact (C1, C2, C3, C5)." % SAMPLES_M)

        pw = P(7.40, 3.44)
        ph = _plate_h("flood.png", pw)
        pat = [P(PLATE_X, 0.0), P(FIG_TOP - ph / 2.0 - 0.16, 1.58), 0]
        plate = _plate("flood.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        ax = _fit(_t("false alarms a day, by decade", size=P(19, 16),
                     color=SOFT), P(7.20, 3.44))
        ax.move_to([P(PLATE_X, 0.0), P(-1.46, 0.46), 0])
        self.play(FadeIn(ax), run_time=0.45)

        col_w = P(RCOL_W, 3.44)
        g1 = _stack(f"{FP3:,}", "a day at 3 sigma",
                    [P(RCOL_X, 0.0), P(1.42, -0.46), 0], col_w, INK,
                    vs=P(34, 27), cs=P(19, 16))
        self.play(FadeIn(g1, shift=LEFT * 0.06), run_time=0.7)

        g2 = _stack("%.1f" % FP5_DAY, "a day at 5 sigma",
                    [P(RCOL_X, 0.0), P(0.18, -1.24), 0], col_w, INK,
                    vs=P(34, 27), cs=P(19, 16))
        g3 = _stack("1 in %d days" % FP6_DAYS, "at 6 sigma",
                    [P(RCOL_X, 0.0), P(-1.06, -1.96), 0], col_w, ACCT,
                    vs=P(30, 24), cs=P(19, 16))
        self.play(FadeIn(g2, shift=LEFT * 0.06),
                  FadeIn(g3, shift=LEFT * 0.06), run_time=0.8)

        closer(self, "the alarm is not wrong, it is outnumbered",
               cx=P(PLATE_X, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B06 — PRECISION, as a real fraction.  (docs/MATH-TYPESETTING.md)
# ═════════════════════════════════════════════════════════════════════════════
class B06_Precision(Paced):
    BEAT, RT, HOLD = "B06", 1.550, 0.345

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "How many alarms are worth waking up for?",
               cite="One real fault a day against the 3-sigma false-alarm "
                    "rate. Structured layout, no LaTeX on this host (C4).")

        # THE LABEL SITS ON THE BAR, NOT ABOVE IT. "precision =" was placed
        # 1.1 units higher than the fraction it introduces, so the three
        # parts read as a stray phrase and an unrelated ratio instead of one
        # equation. In landscape they share the first bar's y; in portrait
        # there is no room beside a fraction 3.3 units wide, so the label
        # takes its own line directly above.
        y = P(1.60, 1.10)
        lab = _fit(_t("precision", size=P(32, 26), color=INK), P(3.00, 2.40))
        lab.move_to([P(-4.30, -0.60), P(y, 2.34), 0])
        eq = _t("=", size=P(32, 26), color=INK)
        eq.move_to([P(-2.70, 0.70), P(y, 2.34), 0])
        self.play(FadeIn(lab), FadeIn(eq), run_time=0.6)

        # The words first, so the shape of the ratio is readable before any
        # digits land on it.
        num = _fit(_t("true alarms", size=P(26, 21), color=INK), P(4.40, 3.10))
        den = _fit(_t("true alarms + false alarms", size=P(26, 21),
                      color=INK), P(5.20, 3.30))
        fr = _frac(num, den, [P(0.60, 0.0), y, 0], size=P(26, 21))
        self.play(FadeIn(fr[0]), Create(fr[1]), FadeIn(fr[2]), run_time=0.9)

        num2 = _ital("1", P(34, 28))
        den2 = VGroup(_ital("1", P(34, 28)),
                      _t("+", size=P(34, 28), color=INK),
                      _ital(f"{FP3:,}", P(34, 28)))
        den2.arrange(RIGHT, buff=0.16)
        fr2 = _frac(num2, den2, [P(0.60, 0.0), P(-0.20, -0.70), 0],
                    size=P(34, 28))
        self.play(FadeIn(fr2[0]), Create(fr2[1]), FadeIn(fr2[2]),
                  run_time=0.9)

        out = _fit(_t("about 1 useful alarm in %s" % f"{PRECISION_DEN:,}",
                      size=P(30, 24), color=ACCT, weight="BOLD"),
                   P(9.00, 3.44))
        out.move_to([0, P(-1.90, -2.00), 0])
        und = _underline(out, buff=0.14)
        self.play(FadeIn(out, shift=UP * 0.08), run_time=0.7)
        self.play(Create(und), run_time=0.4)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B07 — PERSISTENCE. The same threshold, asked m times.
# ═════════════════════════════════════════════════════════════════════════════
class B07_Persist(Paced):
    BEAT, RT, HOLD = "B07", 1.550, 0.341

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Keep 3 sigma. Ask it again.",
               cite="False alarms a day for an m-of-m consecutive rule at "
                    "3 sigma, m = 1..5. Log scale (C6).")

        pw = P(7.40, 3.44)
        ph = _plate_h("persist.png", pw)
        pat = [P(PLATE_X, 0.0), P(FIG_TOP - ph / 2.0 - 0.16, 1.58), 0]
        plate = _plate("persist.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        ax = _fit(_t("samples in a row required: 1, 2, 3, 4, 5",
                     size=P(19, 16), color=SOFT), P(7.20, 3.44))
        ax.move_to([P(PLATE_X, 0.0), P(-1.46, 0.46), 0])
        self.play(FadeIn(ax), run_time=0.45)

        col_w = P(RCOL_W, 3.44)
        g1 = _stack(f"{FP3:,}", "a day, asking once",
                    [P(RCOL_X, 0.0), P(1.30, -0.46), 0], col_w, INK,
                    vs=P(32, 26), cs=P(19, 16))
        self.play(FadeIn(g1, shift=LEFT * 0.06), run_time=0.7)

        g2 = _stack("1 in %d years" % FP35_YEARS, "asking five times",
                    [P(RCOL_X, 0.0), P(-0.30, -1.34), 0], col_w, ACCT,
                    vs=P(32, 26), cs=P(19, 16))
        self.play(FadeIn(g2, shift=LEFT * 0.06), run_time=0.7)

        closer(self, "an exponent, not a division", cx=P(PLATE_X, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B08 — THE SCORE. Two rules, two columns.
# ═════════════════════════════════════════════════════════════════════════════
class B08_Score(Paced):
    BEAT, RT, HOLD = "B08", 1.550, 0.747

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Quieter and faster, at the same time.",
               cite="Same channel, same data, two decision rules. "
                    "Detection measured from the fault's onset (C6, C7).")

        # PORTRAIT STACKS THE TWO RULES, so each half gets its own three
        # lines measured from that half's centre. The first version reused
        # the landscape offsets, which are measured from the CARD centre --
        # in portrait that pushed the top heading to y 2.84, above the card
        # and straight onto the hairline. GATE B caught it as text-on-curve.
        cw, ch = P(10.60, 2.60), P(3.60, 4.30)
        cy = P(0.78, 0.34)
        card = _card(cw, ch, [0, cy, 0])
        self.play(Create(card), run_time=0.55)

        if PORTRAIT:
            split = Line([-cw / 2.0 + 0.12, cy, 0], [cw / 2.0 - 0.12, cy, 0],
                         color=RULE, stroke_width=2.2)
            ax, bx = 0.0, 0.0
            ay, by = cy + ch * 0.25, cy - ch * 0.25
            half = cw - 0.60
        else:
            split = Line([0, cy - ch / 2.0 + 0.12, 0],
                         [0, cy + ch / 2.0 - 0.12, 0],
                         color=RULE, stroke_width=2.2)
            ax, bx = -cw * 0.25, cw * 0.25
            ay = by = cy
            half = cw * 0.5 - 0.44
        self.play(Create(split), run_time=0.35)

        h1 = _fit(_t("SIX SIGMA, ONCE", size=P(22, 19), color=SOFT,
                     weight="BOLD"), half)
        h1.move_to([ax, ay + P(0.80, 0.72), 0])
        a1 = _fit(_t("1 false alarm / %d days" % FP6_DAYS, size=P(25, 20),
                     weight="BOLD"), half)
        a1.move_to([ax, ay + P(0.08, 0.02), 0])
        a2 = _fit(_t("finds the drift in 5 h 47", size=P(20, 17),
                     color=SOFT), half)
        a2.move_to([ax, ay - P(0.62, 0.60), 0])
        self.play(FadeIn(h1), FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2),
                  run_time=0.85)

        h2 = _fit(_t("THREE SIGMA, FIVE TIMES", size=P(22, 19), color=ACCT,
                     weight="BOLD"), half)
        h2.move_to([bx, by + P(0.80, 0.72), 0])
        b1 = _fit(_t("1 false alarm / %d years" % FP35_YEARS, size=P(25, 20),
                     color=ACCT, weight="BOLD"), half)
        b1.move_to([bx, by + P(0.08, 0.02), 0])
        b2 = _fit(_t("finds the drift in 4 h 40", size=P(20, 17),
                     color=SOFT), half)
        b2.move_to([bx, by - P(0.62, 0.60), 0])
        self.play(FadeIn(h2), FadeIn(b1, shift=DOWN * 0.06), FadeIn(b2),
                  run_time=0.85)

        out = _fit(_t("%s times quieter, and %d minutes sooner"
                      % (f"{QUIETER:,}", SOONER_MIN),
                      size=P(27, 20), color=ACCT, weight="BOLD"),
                   P(9.60, 3.44))
        out.move_to([0, P(-1.42, -2.10), 0])
        self.play(FadeIn(out, shift=UP * 0.07), run_time=0.65)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B09 — THE CATCH.  The falsification, computed rather than cited.
# ═════════════════════════════════════════════════════════════════════════════
class B09_Latency(Paced):
    BEAT, RT, HOLD = "B09", 1.550, 0.527

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What the waiting actually costs.",
               cite="Left: the same slow drift. Right: a 6-sigma step. "
                    "Same two rules, detection from onset (C8).")

        pw = P(8.40, 3.44)
        ph = _plate_h("latency.png", pw)
        pat = [0, P(FIG_TOP - ph / 2.0 - 0.22, 1.76), 0]
        plate = _plate("latency.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        lx = P(-pw / 4.0, 0.0)
        rx = P(pw / 4.0, 0.0)
        n1 = _fit(_t("A SLOW DRIFT", size=P(22, 19), weight="BOLD"),
                  P(3.80, 3.30))
        # BELOW THE PLATE, NOT ON IT. At y -0.68 these names sat INSIDE the
        # plate, whose bottom edge is -0.95, printed across the traces and
        # the drawn panel borders. GATE B passed it: a plate's interior is
        # invisible to it, and the panel rectangles are pixels in the PNG,
        # not Manim curves. Found by reading the rendered frame.
        n1.move_to([lx, P(-1.25, -0.26), 0])
        v1 = _fit(_t("five-in-a-row wins", size=P(19, 16), color=ACCT),
                  P(3.80, 3.30))
        v1.move_to([lx, P(-1.70, -0.68), 0])
        self.play(FadeIn(n1, shift=DOWN * 0.05), FadeIn(v1), run_time=0.7)

        n2 = _fit(_t("A STEP", size=P(22, 19), weight="BOLD"), P(3.80, 3.30))
        n2.move_to([rx, P(-1.25, -1.26), 0])
        v2 = _fit(_t("five-in-a-row is %d s late" % STEP_LATE_S,
                     size=P(19, 16), color=SOFT), P(3.80, 3.30))
        v2.move_to([rx, P(-1.70, -1.68), 0])
        self.play(FadeIn(n2, shift=DOWN * 0.05), FadeIn(v2), run_time=0.7)

        closer(self, "the order reverses")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B10 — THE REFRAME. Two claims struck, one kept.
# ═════════════════════════════════════════════════════════════════════════════
class B10_Reframe(Paced):
    BEAT, RT, HOLD = "B10", 1.486, 0.000

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What the question actually was.")

        w = P(10.40, 3.44)
        l1 = _fit(_t("\"make the detector more sensitive\"",
                     size=P(28, 21), color=INK), w)
        l1.move_to([0, P(1.95, 1.74), 0])
        self.play(Write(l1), run_time=0.9)
        s1 = _strike(l1)
        self.play(Create(s1), run_time=0.45)

        l2 = _fit(_t("\"fewer false alarms means slower\"",
                     size=P(28, 21), color=INK), w)
        l2.move_to([0, P(0.60, 0.42), 0])
        self.play(FadeIn(l2), run_time=0.7)
        s2 = _strike(l2)
        self.play(Create(s2), run_time=0.45)

        l3 = _fit(_t("HOW FAST DOES THIS FAILURE KILL YOU?",
                     size=P(30, 21), color=ACCT, weight="BOLD"), w)
        l3.move_to([0, P(-0.85, -0.96), 0])
        u3 = _underline(l3, buff=0.16)
        self.play(FadeIn(l3, shift=UP * 0.10), run_time=0.8)
        self.play(Create(u3), run_time=0.45)

        note = _fit(_t("that number is in the hardware, not the telemetry",
                       size=P(21, 17), color=SOFT), P(9.60, 3.44))
        note.move_to([0, P(-2.15, -1.90), 0])
        self.play(FadeIn(note), run_time=0.55)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B13 — THE OUTRO.  Authored here rather than taken from the library.
# ═════════════════════════════════════════════════════════════════════════════
class B13_Outro(Paced):
    """Title restate, terracotta period, handle, subline. OUTRO LAW.

    WHY THIS IS NOT ClaudeTitleOutro. That composition is now LOCKED to
    @NikBearBrown (OUTRO-LOCK.md): the handle is hardcoded, there is no
    subline, and `handle`/`subline` are no longer in its zod schema. This is
    a @HumanitariansAI reel, and an unknown prop does not warn -- it renders
    the component's default, so Ep. 20's beat sheet pointed at that card
    would now silently ship the wrong channel's name.

    ./art scenes turned up no shipped alternative that takes a handle in
    BOTH aspects: CodexTitleOutro has one but no 916 composition, and
    authoring that would be a punt. So the beat is authored in Manim, which
    this reel already renders in both aspects, and the law is met exactly:
    title restate, poster serif, terracotta period, handle beneath, subline.
    The gap is logged in TEMPLATE-MISSES.md.
    """

    BEAT, RT, HOLD = "B13", 1.550, 0.126

    def construct(self):
        self.camera.background_color = BG
        # THE PERIOD IS A Dot, NOT A ".". Two reasons, and the second is the
        # one that matters: it renders as a true circle at any size, and it
        # is a SHAPE. GATE A audits how many distinct shape-states a scene
        # passes through, and an outro built only from Text plus one rule
        # reads to it as "shapes never change" -- a frozen beat.
        word = _t("Ask It Five Times", size=P(86, 56), weight="BOLD")
        stop = Dot(radius=P(0.11, 0.075), color=ACC)
        title = VGroup(word, stop).arrange(RIGHT, buff=P(0.10, 0.07),
                                           aligned_edge=DOWN)
        _fit(title, P(11.20, 3.38))
        title.move_to([0, P(1.70, 1.74), 0])
        # FOOTER IN THE FIRST PLAY. This file's own gate notes say to give a
        # scene its chrome early, and B13 shipped it in the LAST play --
        # GATE V samples at 50%, caught the frame with only a title and a
        # rule in it, and read 19% fill against a 55% floor. The footer is
        # what reaches the bottom band.
        foot_y = P(BUG_Y, -3.10)
        bug = _t("Humanitarians AI", size=P(22, 19), color=SOFT)
        bug.move_to([0, foot_y, 0]).align_to([X_MAX, 0, 0], RIGHT)
        ser = _t("Ep. 21", size=P(22, 19), color=SOFT)
        ser.move_to([0, foot_y, 0]).align_to([-X_MAX, 0, 0], LEFT)
        self.play(FadeIn(title, shift=UP * 0.10), FadeIn(bug), FadeIn(ser),
                  run_time=0.9)

        hair = Line([-P(5.40, 1.62), P(0.86, 0.96), 0],
                    [P(5.40, 1.62), P(0.86, 0.96), 0],
                    color=RULE, stroke_width=2.4)
        rule = Line([-P(1.30, 0.86), P(0.30, 0.42), 0],
                    [P(1.30, 0.86), P(0.30, 0.42), 0],
                    color=ACC, stroke_width=5)
        self.play(Create(hair), GrowFromEdge(rule, LEFT), run_time=0.45)

        handle = _fit(_t("@HumanitariansAI", size=P(42, 31)), P(7.60, 3.26))
        handle.move_to([0, P(-0.52, -0.42), 0])
        sub = _fit(_t("Claude for Astronomy - Ep. 21", size=P(28, 22),
                      color=SOFT), P(7.60, 3.30))
        sub.move_to([0, P(-1.34, -1.22), 0])
        self.play(FadeIn(handle), FadeIn(sub), run_time=0.6)
        self.hold_to_beat()
