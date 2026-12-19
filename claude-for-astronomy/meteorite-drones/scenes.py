"""scenes.py - Manim scenes for meteorite-drones.

*Fly Higher.* - ai-explainer, claude-hai, Ep. 22.

PALETTE (Claude fidelity, per skills/make/ai-explainer/SKILL.md)
  cream  #F2F0E9  ground
  ink    #3D3929  all body text
  soft   #6E6A57  secondary text / citations      (4.7:1 on cream)
  ghost  #B9B4A0  STROKES AND FILLS ONLY - never text (2.0:1, fails WCAG)
  acc    #D97757  terracotta - the ONE accent, as a MARK: rule, ring, fill, chip
  accT   #A44A32  the darkened accent for accented TEXT (4.7:1 on cream)

COLOUR CONTRACT FOR THIS REEL - and it never flips
  Terracotta is THE STONE, and THE QUANTITY THAT DOES NOT FIT. Ink is the
  search itself: the flown track, the bars, the curve while it is still
  paying. Ghost and faint are scaffolding - grid, axes, field outline, the
  unflown rows - and never text.

    B03  field.png   the stone, one terracotta dot in 20 km2
    B04  review.png  the review bar that runs past the end of the week
    B05  gsd.png     no accent at all: three samplings of ONE stone
    B07  rate.png    the kink, where the airframe takes over from the camera
    B09  payoff.png  the grade that cannot finish inside the window

  B05 CARRIES NO ACCENT ON PURPOSE. Its three panels are the same stone at
  16, 8 and 4 pixels, and the beat's claim is that the third one is not
  recognisable. Putting a terracotta ring on it would hand the viewer the
  very discrimination the beat says the camera destroyed.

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

PLATES - all five from assets/gen_search.py, which asserts TEN claims and
writes nothing if any fails. Plates carry IMAGERY ONLY; every label on screen
is placed here, OUTSIDE the plate, because a plate arrives as an ImageMobject
and GATE B is nearly blind to its interior.

PLATE GEOMETRY - ph = pw * (ih/iw). Do this arithmetic, do not assume it.
      field   1880x950   0.50532      review  1880x600   0.31915
      gsd     1880x700   0.37234      rate    1880x980   0.52128
      payoff  1880x980   0.52128

  THE CANVASES ARE TALLER THAN THEY FIRST WERE. field, rate and payoff all
  shipped at 1880x700-720, which at the widths this band allows left a third
  of the frame empty between the plate's lower edge and the closing line --
  a top-clustered graphic, which FILL-THE-CANVAS LAW calls a defect and
  which every gate passed. The content is laid out in fractions of the
  canvas, so a taller canvas scales it rather than padding it.

B06 AND B08 HAVE NO PLATE. B06 builds the sampling equation as a structured
fraction (see _frac below) and B08's three rows must ARRIVE at their numbers
on the spoken figures - a plate is a still image.

MATH TYPESETTING (docs/MATH-TYPESETTING.md)
  There is no LaTeX and no matplotlib on this machine, so Manim's MathTex is
  unavailable. That doc forbids a silent fall back to a prose line, and it
  permits "an equivalent structured layout". _frac() is that: numerator and
  denominator are separate grouped mobjects, the bar is a real rule sized to
  the wider of the two, variables are ITALIC and operators upright. B06 sets

                n = d f / (p h)

  which is the composition of GSD = p h / f with n = d / GSD. The algebra is
  checked against search.pixels_on_stone() in FACTCHECK F3 - pretty
  typography is not a correctness check.

GATE NOTES (inherited; every one of these was paid for on Eps. 03-21)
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
    label inside it is not. Ep. 21's B09 printed two captions straight across
    its own figure and GATE B passed it TWICE. Every landscape plate with a
    right-hand column clears that column (2.52..5.96) by at least 0.32, and
    no caption is placed within 0.25 of a plate's bottom edge.
  - NEVER write `pat[0] +- pw * k` for a label OUTSIDE a plate.
  - NEVER use a glyph outside the font's coverage. EB Garamond has no "check"
    character and no multiplication sign; this reel writes "x" and "sq km".
  - Leave >= 0.15 units between any two elements, and compute both boxes
    first: rendered EB Garamond runs ~0.0093 Manim units of height per
    font_size point, so a 30 pt value is 0.28 tall.
  - Budget a portrait band DOWNWARD FROM FIG_TOP, never from a literal y.
  - Give every scene its footer EARLY. GATE V samples each beat at 50% and
    85%, and a beat whose chrome arrives in the last play reads as underfill.
  - Same-colour-on-same-colour is invisible to EVERY gate. Read the frames.
  - Stay inside the proven animation vocabulary: FadeIn, Create, Write,
    GrowFromEdge. All four are in GATE A's stub.
  - Render ONE Manim process at a time per reel folder, and never while
    Remotion is rendering into the same folder.
  - Compile with --height 2160 (16:9) and --height 3840 (9:16). compile.py
    DEFAULTS TO 720 and says nothing about it.
  - ClaudeTitleOutro is LOCKED to @NikBearBrown, so B13 is authored here.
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
    "field.png": 950.0 / 1880.0,
    "review.png": 600.0 / 1880.0,
    "gsd.png": 700.0 / 1880.0,
    "rate.png": 980.0 / 1880.0,
    "payoff.png": 980.0 / 1880.0,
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

# The numbers gen_search.py asserts. Restated here, not recomputed: a scene
# must never be able to disagree with the plate beside it.
AREA_KM2 = 20                 # predicted strewn field                   (C6)
STONE_CM = 6                  # the fragment being looked for            (C2)
WINDOW_H = 15                 # flyable hours before the weather turns   (C6)
GSD30_CM = 0.82               # ground per pixel at 30 m                 (C1)
ALT_16, ALT_8, ALT_4 = 13.7, 27.4, 54.7      # metres, per grade         (C2)
HRS_16, HRS_8, HRS_4 = 45.1, 11.3, 5.6       # flight hours              (C6-C8)
FRAMES_8 = 74216              # images returned by that flight           (C9)
REVIEW_H = 82                 # hours to look at them at 4 s each        (C9)
CANDIDATES = 74               # the model's shortlist                    (C10)
V_MAX = 15                    # the airframe's own speed limit           (C3)
KINK_M = 27.4                 # where that limit takes over              (C3)
STEP_1, STEP_2 = 4, 2         # what each halving of the pixel floor buys (C8)

# Plate-internal coordinates, printed by gen_search.py from the geometry it
# drew. Never eyeballed; re-read them if a canvas size changes.
STONE_DX, STONE_DY = 0.1936, -0.1020      # field.png, the stone
KINK_DX, KINK_DY = -0.1256, -0.1077       # rate.png, the kink
PANEL_DX = (-0.3112, 0.0000, 0.3112)      # gsd.png, the three panel centres
PANEL_BOT_DY = -0.3149                    # and their lower edge


def _plate_top(ph, pad=0.06):
    """Hang a plate from the TOP of the figure band, in either aspect.

    The portrait y used to be a literal per scene, chosen before the plate's
    height was known. When the canvases grew, each literal silently became
    either an overlap with the stacks below or a fresh void. Deriving it from
    FIG_TOP and the plate's own height is the same arithmetic landscape has
    always used, and it cannot drift out of date.
    """
    return FIG_TOP - ph / 2.0 - pad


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


def _row(parts, buff=0.18):
    """A horizontal run of mobjects sharing ONE BASELINE.

    VGroup.arrange(RIGHT) centres each member on its BOUNDING BOX, so
    "stone width" and "focal length" -- different ascenders, different
    descenders -- land on two different lines inside the same product, and
    the multiplication sign floats above both. aligned_edge=DOWN only swaps
    the problem for descenders: "length" would then sit high because of its
    g. The median glyph bottom recovers the real baseline, the same way
    _strike() recovers the x-height, and everything is shifted onto the
    FIRST member's baseline so the run reads left to right off one line.

    Stub-safe: with no glyph geometry every baseline is the same and the
    shift is zero.
    """
    g = VGroup(*parts)
    g.arrange(RIGHT, buff=buff)
    bases = []
    for m in parts:
        gl = [q for q in m.family_members_with_points()]
        if gl:
            bb = sorted(q.get_bottom()[1] for q in gl)
            bases.append(bb[len(bb) // 2])
        else:
            bases.append(float(m.get_bottom()[1]))
    for m, b in zip(parts, bases):
        m.shift(UP * (bases[0] - b))
    return g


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
    falling back to a prose line like "d f / p h", which is exactly the
    ambiguous `a b / c d` string it names -- and here the ambiguity is not
    academic: read flat, that string says n grows with h.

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
        ser = _t("Ep. 22", size=P(21, 19), color=SOFT)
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

        a1 = _fit(_t("THE FLYING", size=P(26, 23), weight="BOLD"), half_w)
        a1.move_to([a_at[0], a_at[1] + P(0.28, 0.24), 0])
        a2 = _fit(_t("is the cheap half", size=P(20, 18), color=SOFT), half_w)
        a2.move_to([a_at[0], a_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2), run_time=0.55)

        b1 = _fit(_t("THE ALTITUDE", size=P(26, 23), color=ACCT,
                     weight="BOLD"), half_w)
        b1.move_to([b_at[0], b_at[1] + P(0.28, 0.24), 0])
        b2 = _fit(_t("is what you buy", size=P(20, 18), color=SOFT), half_w)
        b2.move_to([b_at[0], b_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(b1, shift=DOWN * 0.06), FadeIn(b2), run_time=0.55)

        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B03 — THE HAYSTACK.  Twenty square kilometres, and one dot.
# ═════════════════════════════════════════════════════════════════════════════
class B03_Field(Paced):
    BEAT, RT, HOLD = "B03", 1.550, 0.106

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "A fall zone, three days old.",
               cite="A %d sq km predicted strewn field; grid squares are "
                    "1 km. Flown rows in ink, unflown dashed. "
                    "assets/gen_search.py." % AREA_KM2)

        # 8.20 at x -1.90 spans -6.00..2.20, which clears the right column
        # (2.52) by the 0.32 the band plan requires and leaves 0.15 inside
        # X_MAX.
        pw = P(8.20, 3.44)
        ph = _plate_h("field.png", pw)
        pat = [P(-1.90, 0.0), _plate_top(ph), 0]
        plate = _plate("field.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        g = _stack("%d sq km" % AREA_KM2, "the predicted fall zone",
                   [P(RCOL_X, 0.0), P(1.34, -0.14), 0], col_w, INK,
                   vs=P(38, 30), cs=P(19, 16))
        g2 = _stack("%d cm" % STONE_CM, "the stone inside it",
                    [P(RCOL_X, 0.0), P(-0.56, -1.22), 0], col_w, ACCT,
                    vs=P(38, 30), cs=P(19, 16))
        self.play(FadeIn(g, shift=LEFT * 0.06), FadeIn(g2, shift=LEFT * 0.06),
                  run_time=0.8)

        # THE RING ARRIVES ONLY AFTER THE NARRATION HAS ASKED. Its position
        # comes from the generator's own arithmetic, not from the eye. The
        # dot is already on the plate and is roughly two pixels wide there:
        # that it cannot be seen until it is ringed is the beat, not a flaw.
        rx = pat[0] + STONE_DX * pw
        ry = pat[1] + STONE_DY * ph
        ring = Circle(radius=P(0.30, 0.17), color=ACC, stroke_width=4.0)
        ring.move_to([rx, ry, 0])
        self.play(Create(ring), run_time=0.7)

        closer(self, "it is in there somewhere", cx=P(-1.90, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B04 — WHY THERE IS A MODEL AT ALL.
# ═════════════════════════════════════════════════════════════════════════════
class B04_Review(Paced):
    BEAT, RT, HOLD = "B04", 1.550, 0.423

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "The flying is the cheap half.",
               cite="Hours, linear axis. Flight at 8 px; the dashed edge is "
                    "the %d-hour weather window; review at 4 s a frame "
                    "(C6, C9)." % WINDOW_H)

        # WIDE, because the three captions below sit at +-4.10 and a
        # narrower plate leaves them pointing at nothing.
        pw = P(9.80, 3.44)
        ph = _plate_h("review.png", pw)
        pat = [0, _plate_top(ph, 0.10), 0]
        plate = _plate("review.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        # THE COLOUR IS THE KEY. Each value is set in the colour of the bar
        # it names -- ink, soft, terracotta, top to bottom -- so the three
        # captions below map onto three bars above without a leader line
        # crossing the plate. Ep. 21's B09 drew captions ACROSS its own
        # figure and GATE B passed it twice, because a plate's interior is
        # invisible to the gate.
        row_y = P(-1.24, -0.30)
        cw = P(3.40, 3.44)
        s1 = _stack("%.1f h" % HRS_8, "to fly the whole field",
                    [P(-4.10, 0.0), row_y, 0], cw, INK,
                    vs=P(34, 28), cs=P(18, 16))
        s2 = _stack("%d h" % WINDOW_H, "before the weather turns",
                    [P(0.0, 0.0), P(row_y, -1.12), 0], cw, SOFT,
                    vs=P(34, 28), cs=P(18, 16))
        s3 = _stack("%d h" % REVIEW_H, "to look at every frame by eye",
                    [P(4.10, 0.0), P(row_y, -1.94), 0], cw, ACCT,
                    vs=P(34, 28), cs=P(18, 16))
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.7)
        self.play(FadeIn(s3, shift=UP * 0.06), run_time=0.6)

        closer(self, "%s frames, and %d rocks to walk to"
               % (f"{FRAMES_8:,}", CANDIDATES))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B05 — THE SAME STONE, THREE TIMES.  No accent on this plate.
# ═════════════════════════════════════════════════════════════════════════════
class B05_Sampling(Paced):
    BEAT, RT, HOLD = "B05", 1.550, 0.157

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "But only if the camera resolved it.",
               cite="One %d cm stone, sampled at three altitudes. Area "
                    "filter down, nearest-neighbour up -- the pixel is the "
                    "unit (C1, C2)." % STONE_CM)

        pw = P(8.00, 3.44)
        ph = _plate_h("gsd.png", pw)
        pat = [0, _plate_top(ph), 0]
        plate = _plate("gsd.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        # THE CAPTIONS HANG FROM THE PLATE'S OWN BOTTOM EDGE, not from the
        # panels' lower edge. Hanging them off PANEL_BOT_DY put them INSIDE
        # the plate -- the panels stop at 0.315 of the plate height from the
        # centre, and the frame runs to 0.5 -- so in portrait all three sat
        # across the bottom rule and GATE B called them text-on-curve. Only
        # the HORIZONTAL mapping needs the generator's coordinates; the
        # vertical one needs the frame. 0.52 clears it by 0.20 in landscape
        # and 0.26 in portrait, both over the 0.15 the band plan asks for.
        cap_y = pat[1] - ph / 2.0 - P(0.52, 0.50)
        labels = (("16 px", "%.1f m up" % ALT_16),
                  ("8 px", "%.1f m up" % ALT_8),
                  ("4 px", "%.1f m up" % ALT_4))
        marks = []
        for dx, (a, b) in zip(PANEL_DX, labels):
            col = ACCT if a == "4 px" else INK
            marks.append(_stack(a, b, [pat[0] + dx * pw, cap_y, 0],
                                P(2.30, 1.02), col,
                                vs=P(32, 20), cs=P(18, 13)))
        self.play(*[FadeIn(m) for m in marks], run_time=0.8)

        note = _fit(_t("twice the altitude, half the pixels on the stone",
                       size=P(22, 17), color=SOFT), P(9.20, 3.40))
        note.move_to([0, P(-1.74, -1.20), 0])
        self.play(FadeIn(note), run_time=0.55)

        closer(self, "the third one is not a stone any more")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B06 — THE GEOMETRY.  Structured, because the flat string lies.
# ═════════════════════════════════════════════════════════════════════════════
class B06_Geometry(Paced):
    BEAT, RT, HOLD = "B06", 1.550, 0.345

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Pixels on the stone, from four numbers.",
               cite="n = d f / (p h). d stone width, f focal length, "
                    "p pixel pitch, h altitude. Structured layout, no LaTeX "
                    "on this host (C1, C2).")

        # THE LABEL SHARES THE BAR'S LINE IN LANDSCAPE and takes its own line
        # in portrait, where a fraction 3.3 units wide leaves nothing beside
        # it. Ep. 21 hung this label 1.1 units above its own fraction and the
        # three parts read as a stray phrase and an unrelated ratio.
        y = P(1.64, 1.14)
        lab = _fit(_t("pixels across the stone", size=P(27, 22), color=INK),
                   P(3.70, 2.90))
        lab.move_to([P(-4.00, -0.60), P(y, 2.36), 0])
        eq = _t("=", size=P(32, 26), color=INK)
        eq.move_to([P(-1.72, 0.70), P(y, 2.36), 0])
        self.play(FadeIn(lab), FadeIn(eq), run_time=0.6)

        # Words first, so the SHAPE of the ratio is readable before digits
        # land on it -- and the shape is the lesson: altitude is downstairs.
        # BUILT AS GROUPS, NOT ONE STRING. Set as a single Text, EB
        # Garamond kerns "width x focal" so tightly that it reads
        # "widthx focal" -- the multiplication sign welds to the word before
        # it. The numeric row below was already a group for this reason; the
        # word row has to match it or the two rows disagree about spacing.
        num = _row([_t("stone width", size=P(24, 19), color=INK),
                    _t("x", size=P(24, 19), color=INK),
                    _t("focal length", size=P(24, 19), color=INK)])
        _fit(num, P(4.90, 3.26))
        den = _row([_t("pixel pitch", size=P(24, 19), color=INK),
                    _t("x", size=P(24, 19), color=INK),
                    _t("ALTITUDE", size=P(24, 19), color=INK)])
        _fit(den, P(4.90, 3.26))
        fr = _frac(num, den, [P(1.40, 0.0), y, 0], size=P(24, 19))
        self.play(FadeIn(fr[0]), Create(fr[1]), FadeIn(fr[2]), run_time=0.9)

        num2 = _row([_ital("6 cm", P(30, 25)),
                     _t("x", size=P(30, 25), color=INK),
                     _ital("8.8 mm", P(30, 25))], buff=0.16)
        den2 = _row([_ital("2.41 um", P(30, 25)),
                     _t("x", size=P(30, 25), color=INK),
                     _ital("27.4 m", P(30, 25))], buff=0.16)
        fr2 = _frac(num2, den2, [P(1.40, 0.0), P(-0.26, -0.72), 0],
                    size=P(30, 25))
        self.play(FadeIn(fr2[0]), Create(fr2[1]), FadeIn(fr2[2]),
                  run_time=0.9)

        out = _fit(_t("8 pixels - and %.1f m is as high as that model flies"
                      % ALT_8, size=P(28, 21), color=ACCT, weight="BOLD"),
                   P(9.60, 3.44))
        out.move_to([0, P(-1.92, -2.02), 0])
        und = _underline(out, buff=0.14)
        self.play(FadeIn(out, shift=UP * 0.08), run_time=0.7)
        self.play(Create(und), run_time=0.4)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B07 — WHAT ALTITUDE IS WORTH.
# ═════════════════════════════════════════════════════════════════════════════
class B07_Rate(Paced):
    BEAT, RT, HOLD = "B07", 1.550, 0.341

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Why altitude is the whole budget.",
               cite="Ground covered per hour against altitude, both axes "
                    "linear. Swath and blur-limited speed both grow with h "
                    "(C4, C5).")

        pw = P(7.60, 3.44)
        ph = _plate_h("rate.png", pw)
        pat = [P(PLATE_X, 0.0), _plate_top(ph, 0.12), 0]
        plate = _plate("rate.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        a = _stack("h squared", "swath x speed, both linear in h",
                   [P(RCOL_X, 0.0), P(1.28, -0.30), 0], col_w, INK,
                   vs=P(32, 26), cs=P(18, 15))
        self.play(FadeIn(a, shift=LEFT * 0.06), run_time=0.7)

        rx = pat[0] + KINK_DX * pw
        ry = pat[1] + KINK_DY * ph
        ring = Circle(radius=P(0.26, 0.15), color=ACC, stroke_width=4.0)
        ring.move_to([rx, ry, 0])
        self.play(Create(ring), run_time=0.6)

        b = _stack("%.1f m" % KINK_M, "the airframe hits %d m/s" % V_MAX,
                   [P(RCOL_X, 0.0), P(-0.54, -1.34), 0], col_w, ACCT,
                   vs=P(32, 26), cs=P(18, 15))
        self.play(FadeIn(b, shift=LEFT * 0.06), run_time=0.7)

        closer(self, "above that, the curve stops bending",
               cx=P(PLATE_X, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B08 — THREE MODELS, ONE FIELD.  Drawn here: the rows must ARRIVE.
# ═════════════════════════════════════════════════════════════════════════════
class B08_Grades(Paced):
    BEAT, RT, HOLD = "B08", 1.550, 0.747

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "The same field, three classifiers.",
               cite="Flight hours for %d sq km at each model's pixel floor, "
                    "against a %d-hour window (C6, C7, C8)."
               % (AREA_KM2, WINDOW_H))

        # PORTRAIT STACKS THE THREE GRADES, so each third is measured from
        # ITS OWN centre. Reusing the landscape offsets (which are measured
        # from the card centre) put Ep. 21's top heading above the card and
        # onto the hairline, and GATE B caught it as text-on-curve.
        cw, ch = P(11.00, 2.44), P(3.52, 4.44)
        cy = P(0.82, 0.30)
        card = _card(cw, ch, [0, cy, 0])
        self.play(Create(card), run_time=0.55)

        if PORTRAIT:
            splits = [Line([-cw / 2.0 + 0.12, cy + ch * (1.0 / 6.0), 0],
                           [cw / 2.0 - 0.12, cy + ch * (1.0 / 6.0), 0],
                           color=RULE, stroke_width=2.2),
                      Line([-cw / 2.0 + 0.12, cy - ch * (1.0 / 6.0), 0],
                           [cw / 2.0 - 0.12, cy - ch * (1.0 / 6.0), 0],
                           color=RULE, stroke_width=2.2)]
            cols = [(0.0, cy + ch / 3.0), (0.0, cy), (0.0, cy - ch / 3.0)]
            colw = cw - 0.60
            dy_h, dy_v, dy_n = 0.56, 0.00, -0.50
        else:
            splits = [Line([-cw / 6.0, cy - ch / 2.0 + 0.12, 0],
                           [-cw / 6.0, cy + ch / 2.0 - 0.12, 0],
                           color=RULE, stroke_width=2.2),
                      Line([cw / 6.0, cy - ch / 2.0 + 0.12, 0],
                           [cw / 6.0, cy + ch / 2.0 - 0.12, 0],
                           color=RULE, stroke_width=2.2)]
            cols = [(-cw / 3.0, cy), (0.0, cy), (cw / 3.0, cy)]
            colw = cw / 3.0 - 0.44
            dy_h, dy_v, dy_n = 0.74, 0.02, -0.68
        self.play(Create(splits[0]), Create(splits[1]), run_time=0.35)

        rows = (("16 PX FLOOR", "%.1f h" % HRS_16, "3x the window", ACCT),
                ("8 PX FLOOR", "%.1f h" % HRS_8, "fits, with margin", INK),
                ("4 PX FLOOR", "%.1f h" % HRS_4, "half a day", INK))
        for (x, yy), (head, val, note, col) in zip(cols, rows):
            h = _fit(_t(head, size=P(21, 19), color=SOFT, weight="BOLD"),
                     colw)
            h.move_to([x, yy + dy_h, 0])
            v = _fit(_t(val, size=P(34, 27), color=col, weight="BOLD"), colw)
            v.move_to([x, yy + dy_v, 0])
            n = _fit(_t(note, size=P(19, 17), color=SOFT), colw)
            n.move_to([x, yy + dy_n, 0])
            self.play(FadeIn(h), FadeIn(v, shift=DOWN * 0.06), FadeIn(n),
                      run_time=0.72)

        out = _fit(_t("the pixel floor decides whether the search happens "
                      "at all", size=P(26, 19), color=ACCT, weight="BOLD"),
                   P(10.20, 3.44))
        out.move_to([0, P(-1.52, -2.12), 0])
        self.play(FadeIn(out, shift=UP * 0.07), run_time=0.65)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B09 — THE CATCH.  The falsification, computed rather than cited.
# ═════════════════════════════════════════════════════════════════════════════
class B09_Payoff(Paced):
    BEAT, RT, HOLD = "B09", 1.550, 0.527

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "And the next halving is worth less.",
               cite="Flight hours per grade, log axis -- equal savings are "
                    "equal drops. The dashed line is the window (C5, C8).")

        pw = P(7.60, 3.44)
        ph = _plate_h("payoff.png", pw)
        pat = [P(PLATE_X, 0.0), _plate_top(ph, 0.12), 0]
        plate = _plate("payoff.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        a = _stack("%dx" % STEP_1, "16 px to 8 px",
                   [P(RCOL_X, 0.0), P(1.28, -0.30), 0], col_w, INK,
                   vs=P(38, 30), cs=P(19, 16))
        self.play(FadeIn(a, shift=LEFT * 0.06), run_time=0.7)

        b = _stack("%dx" % STEP_2, "8 px to 4 px",
                   [P(RCOL_X, 0.0), P(-0.54, -1.34), 0], col_w, ACCT,
                   vs=P(38, 30), cs=P(19, 16))
        self.play(FadeIn(b, shift=LEFT * 0.06), run_time=0.7)

        closer(self, "the aircraft ran out before the camera did",
               cx=P(PLATE_X, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B10 — THE REFRAME.
# ═════════════════════════════════════════════════════════════════════════════
class B10_Reframe(Paced):
    BEAT, RT, HOLD = "B10", 1.486, 0.000

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What the better model actually bought.")

        w = P(10.40, 3.44)
        l1 = _fit(_t("\"a better model finds more meteorites\"",
                     size=P(28, 20), color=INK), w)
        l1.move_to([0, P(1.95, 1.74), 0])
        self.play(Write(l1), run_time=0.9)
        s1 = _strike(l1)
        self.play(Create(s1), run_time=0.45)

        l2 = _fit(_t("\"resolution and coverage are separate problems\"",
                     size=P(28, 20), color=INK), w)
        l2.move_to([0, P(0.60, 0.42), 0])
        self.play(FadeIn(l2), run_time=0.7)
        s2 = _strike(l2)
        self.play(Create(s2), run_time=0.45)

        l3 = _fit(_t("A BETTER MODEL BUYS ALTITUDE.",
                     size=P(32, 22), color=ACCT, weight="BOLD"), w)
        l3.move_to([0, P(-0.85, -0.96), 0])
        u3 = _underline(l3, buff=0.16)
        self.play(FadeIn(l3, shift=UP * 0.10), run_time=0.8)
        self.play(Create(u3), run_time=0.45)

        note = _fit(_t("what altitude is worth is set by the airframe and "
                       "the weather", size=P(21, 16), color=SOFT),
                    P(9.80, 3.44))
        note.move_to([0, P(-2.15, -1.90), 0])
        self.play(FadeIn(note), run_time=0.55)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B13 — THE OUTRO.  Authored here rather than taken from the library.
# ═════════════════════════════════════════════════════════════════════════════
class B13_Outro(Paced):
    """Title restate, terracotta period, handle, subline. OUTRO LAW.

    WHY THIS IS NOT ClaudeTitleOutro. That composition is LOCKED to
    @NikBearBrown (OUTRO-LOCK.md): the handle is hardcoded, there is no
    subline, and `handle`/`subline` are no longer in its zod schema. This is
    a @HumanitariansAI reel, and an unknown prop does not warn -- it renders
    the component's default, so a beat sheet pointing at that card would
    silently ship the wrong channel's name.

    ./art scenes turned up no shipped alternative that takes a handle in
    BOTH aspects: CodexTitleOutro has one but no 916 composition. So the
    beat is authored in Manim, which this reel already renders in both
    aspects, and the law is met exactly. The gap is in TEMPLATE-MISSES.md.
    """

    BEAT, RT, HOLD = "B13", 1.550, 0.126

    def construct(self):
        self.camera.background_color = BG
        # THE PERIOD IS A Dot, NOT A ".". It renders as a true circle at any
        # size, and it is a SHAPE: GATE A audits how many distinct
        # shape-states a scene passes through, and an outro built only from
        # Text plus one rule reads to it as "shapes never change".
        # ON THE BASELINE, NOT THE BOUNDING BOX. aligned_edge=DOWN aligns
        # to the box bottom, which in "Fly Higher" is the descender of the
        # g -- so the period hung a full descender BELOW the line and read as
        # a stray dot resting on the hairline. The median glyph bottom
        # recovers the baseline itself whatever the descenders do; it is the
        # same trick _strike() uses, with the same stub-safe fallback.
        word = _t("Fly Higher", size=P(96, 64), weight="BOLD")
        stop = Dot(radius=P(0.12, 0.082), color=ACC)
        stop.next_to(word, RIGHT, buff=P(0.11, 0.075))
        _g = [g for g in word.family_members_with_points()]
        if _g:
            _b = sorted(g.get_bottom()[1] for g in _g)
            _base = _b[len(_b) // 2]
            stop.move_to([stop.get_center()[0],
                          _base + float(stop.height) / 2.0, 0])
        title = VGroup(word, stop)
        _fit(title, P(10.60, 3.34))
        title.move_to([0, P(1.70, 1.74), 0])
        # FOOTER IN THE FIRST PLAY. The gate notes above say to give a scene
        # its chrome early, and Ep. 21's B13 shipped it in the LAST play --
        # GATE V sampled at 50%, caught a frame holding only a title and a
        # rule, and read 19% fill against a 55% floor.
        foot_y = P(BUG_Y, -3.10)
        bug = _t("Humanitarians AI", size=P(22, 19), color=SOFT)
        bug.move_to([0, foot_y, 0]).align_to([X_MAX, 0, 0], RIGHT)
        ser = _t("Ep. 22", size=P(22, 19), color=SOFT)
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
        sub = _fit(_t("Claude for Astronomy - Ep. 22", size=P(28, 22),
                      color=SOFT), P(7.60, 3.30))
        sub.move_to([0, P(-1.34, -1.22), 0])
        self.play(FadeIn(handle), FadeIn(sub), run_time=0.6)
        self.hold_to_beat()
