"""scenes.py - Manim scenes for literature-assistant.

*Ask for the List.* - ai-explainer, claude-hai, Ep. 23.

PALETTE (Claude fidelity, per skills/make/ai-explainer/SKILL.md)
  cream  #F2F0E9  ground
  ink    #3D3929  all body text
  soft   #6E6A57  secondary text / citations      (4.7:1 on cream)
  ghost  #B9B4A0  STROKES AND FILLS ONLY - never text (2.0:1, fails WCAG)
  acc    #D97757  terracotta - the ONE accent, as a MARK: rule, ring, fill, chip
  accT   #A44A32  the darkened accent for accented TEXT (4.7:1 on cream)

COLOUR CONTRACT FOR THIS REEL - and it never flips
  Terracotta is THE CHOICE THAT GOES WRONG: what one person actually manages
  to read, the summary's k = 1, the un-indexed case, and the optimum you are
  being steered away from. Ink is what you read deliberately, and a search
  that is working. Ghost and faint are scaffolding and never text.

    B03  growth.png   the read line, flat on the axis against 1.3 million
    B04  recall.png   the chosen k, marked on the good retriever's curve
    B06  cost.png     the two minima
    B08  summary.png  the summary's bar - the convenient one
    B09  weak.png     the curve with no minimum at all

  B04'S WEAK CURVE IS GHOST, NOT TERRACOTTA. It is scaffolding at that point
  in the film: the beat is about the good retriever, and the poor one is only
  there so the shape of "good" means something. It becomes the subject in
  B09, where it is drawn in ink and the accent goes to the case that has no
  answer.

THIS FILE IS ASPECT-AWARE - IT RENDERS BOTH CUTS
  16:9 (3840x2160) and 9:16 (2160x3840). Manim keeps frame_height = 8.0 in
  both, so the VERTICAL band plan is identical either way; only the
  horizontal extent changes - x +-6.15 landscape, x +-1.80 portrait.
  Portrait is NOT a crop: it restacks.

  EVERY SCENE PLAYS THE SAME NUMBER OF REVEALS IN BOTH ASPECTS. No self.play()
  sits inside an `if PORTRAIT` branch - only COORDINATES differ. That is what
  makes RT_PORTRAIT unnecessary. And where a P() picks a different STRING it
  picks a SHORTER one, never a longer one that absorbs the line below it.

LAYOUT BAND PLAN (every scene obeys it - this is what keeps the gates green)
                        landscape      portrait
  title                   +3.02          +3.14
  hairline                +2.66          +2.84
  the figure       +2.40 .. -1.90   +2.62 .. -2.02
  the closing line        -2.50          -2.42   (terracotta rule 0.28 below)
  the citation            -3.20          -2.95
  the wordmark bug        -3.12          -3.28   (right-anchored, LOGO LAW)

PLATES - all five from assets/gen_lit.py, which asserts TEN claims and writes
nothing if any fails. Plates carry IMAGERY ONLY; every label on screen is
placed here, OUTSIDE the plate, because a plate arrives as an ImageMobject
and GATE B is nearly blind to its interior.

PLATE GEOMETRY - ph = pw * (ih/iw). Do this arithmetic, do not assume it.
      growth  1880x900   0.47872      recall  1880x880   0.46809
      cost    1880x820   0.43617      summary 1880x760   0.40426
      weak    1880x860   0.45745

  THE CANVASES ARE TALL ON PURPOSE. Ep. 22 shipped three plates at ~0.37 and
  each left about a third of the frame empty between the plate's lower edge
  and the closing line - top-clustered, which FILL-THE-CANVAS LAW calls a
  defect and which every gate passed. The plate anchor here is derived from
  the plate's own height, in BOTH aspects (_plate_top), never a literal.

B05 AND B07 HAVE NO PLATE. B05 builds the cost equation as a structured
layout, and B07's two questions must ARRIVE at their numbers on the spoken
figures - a plate is a still image.

MATH TYPESETTING (docs/MATH-TYPESETTING.md)
  There is no LaTeX and no matplotlib on this machine, so Manim's MathTex is
  unavailable. That doc forbids a silent fall back to a prose line and
  permits "an equivalent structured layout". B05 sets

        C(k) = (1 - g)^k * D  +  k * c

  with a REAL superscript (_sup), italic variables and upright operators.
  The superscript is the load-bearing part: written flat as "(1-g)k D" the
  expression says the miss probability GROWS with k, which is the exact
  opposite of the beat. The algebra is checked against litsearch.cost() in
  FACTCHECK F4 - pretty typography is not a correctness check.

GATE NOTES (inherited; every one paid for on Eps. 03-22)
  - import numpy as np explicitly: GATE A's stub does not re-export it.
  - Never build a Line from a Text's get_left(); under the stub a Text has no
    width. Use _underline() / _strike().
  - Never position a label from another Text's .width either. Position from
    the CONTAINER.
  - A strike-through must set _qc_intentional or GATE B calls it text-on-curve.
  - ImageMobject is not a VMobject: group it with Group, never VGroup.
  - A plate's IMAGE is invisible to GATE B but its FRAME is a Rectangle and
    therefore a curve. Hang a caption off the plate's FRAME, never off an
    interior feature's offset: Ep. 22 hung three captions from the panels'
    lower edge and all three crossed the bottom rule in portrait.
  - VGroup.arrange centres BOUNDING BOXES, not baselines. A run with mixed
    ascenders and descenders lands on two different lines and no gate sees
    it. Use _row(), which aligns on the median glyph bottom.
  - NEVER use a glyph outside the font's coverage. EB Garamond has no "check"
    character and no multiplication sign; this reel writes "x".
  - Leave >= 0.15 units between any two elements, and compute both boxes
    first: rendered EB Garamond runs ~0.0093 Manim units of height per
    font_size point.
  - Give every scene its footer EARLY. GATE V samples at 50% and 85%.
  - Same-colour-on-same-colour is invisible to EVERY gate. Read the frames.
  - Stay inside the proven animation vocabulary: FadeIn, Create, Write,
    GrowFromEdge. All four are in GATE A's stub.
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
    "growth.png": 900.0 / 1880.0,
    "recall.png": 880.0 / 1880.0,
    "cost.png": 820.0 / 1880.0,
    "summary.png": 760.0 / 1880.0,
    "weak.png": 860.0 / 1880.0,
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


def _sup(base, exp_txt, size):
    """A real superscript: the exponent raised to the base's cap height and
    set two-thirds the size.

    NOT DECORATION. Written flat, "(1-g)k D" says the miss probability grows
    WITH k, which is the opposite of what the beat claims; the exponent is
    the whole content of the term. MATH-TYPESETTING.md permits a structured
    layout where MathTex is unavailable, which it is on this host.

    Stub-safe: with no glyph geometry the raise collapses to zero and the
    exponent simply sits beside the base.
    """
    e = _t(exp_txt, size=int(size * 0.66), color=base.get_color())
    if SERIF:
        e = Text(exp_txt, font=SERIF, font_size=int(size * 0.66),
                 color=base.get_color(), slant="ITALIC")
    e.next_to(base, RIGHT, buff=0.05)
    rise = 0.0093 * size * 0.42
    e.shift(UP * rise)
    return VGroup(base, e)


# ─────────────────────────────────────────────────────────────────────────────
#  Plate placement, and plate-internal coordinates
# ─────────────────────────────────────────────────────────────────────────────
PLATE_X = -1.80        # landscape plates that carry a right-hand column
RCOL_X = 4.24          # centre of that column
RCOL_W = 3.44          # and its width: it spans x 2.52 .. 5.96

# The numbers gen_lit.py asserts. Restated here, not recomputed: a scene must
# never be able to disagree with the plate beside it.
PAPERS_YEAR = "25,000"        # refereed astronomy papers in a year
GROWTH_PCT = 3.5              # compound growth in that rate            (C1)
DOUBLE_Y = 20                 # so the literature doubles every N years (C1)
CAREER_Y = 30
CAREER_PAPERS = "1,290,567"   # published across that career            (C2)
CAREER_READ = "3,000"         # and read by one person                  (C2)
READ_PCT = 0.23               # which is this percent                   (C2)
G_GOOD, G_WEAK = 0.15, 0.02   # the retriever, as one number            (C3)
TOP20_PCT = 96                # recall at 20 results for g = 0.15       (C3)
K_BIG, K_SMALL = 40, 2        # the two optima                          (C4)
C_BIG, C_SMALL = 23.0, 3.9    # expected hours at each                  (C6, C8)
C_SUMMARY = "1,700"           # expected hours at k = 1, big question   (C7)
SUMMARY_X = 74                # times worse than reading K_BIG          (C7)
K_WEAK, C_WEAK = 217, 133     # the poor retriever's optimum and bill   (C9)
WEAK_X = 5.8                  # times the good retriever's bill         (C9)
D_BIG_LABEL = "a person-year"
D_SMALL_LABEL = "an afternoon"

# Plate-internal coordinates, printed by gen_lit.py from the geometry it
# drew. Never eyeballed; re-read them if a canvas size changes.
MIN_BIG_DX, MIN_BIG_DY = -0.2983, -0.2265      # cost.png, left minimum
MIN_SMALL_DX, MIN_SMALL_DY = 0.1008, 0.0734    # cost.png, right minimum
WEAK_MIN_DX, WEAK_MIN_DY = 0.0528, -0.2977     # weak.png, the shallow one
PANEL_CX = (-0.2325, 0.2325)                   # cost.png, the panel centres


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

        ser = _t("Ep. 23", size=P(21, 19), color=SOFT)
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

        a1 = _fit(_t("THE SUMMARY", size=P(26, 23), weight="BOLD"), half_w)
        a1.move_to([a_at[0], a_at[1] + P(0.28, 0.24), 0])
        a2 = _fit(_t("is what you want", size=P(20, 18), color=SOFT), half_w)
        a2.move_to([a_at[0], a_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2), run_time=0.55)

        b1 = _fit(_t("THE LIST", size=P(26, 23), color=ACCT, weight="BOLD"),
                  half_w)
        b1.move_to([b_at[0], b_at[1] + P(0.28, 0.24), 0])
        b2 = _fit(_t("is what you need", size=P(20, 18), color=SOFT), half_w)
        b2.move_to([b_at[0], b_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(b1, shift=DOWN * 0.06), FadeIn(b2), run_time=0.55)

        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B03 — THE LITERATURE, against one person.
# ═════════════════════════════════════════════════════════════════════════════
class B03_Growth(Paced):
    BEAT, RT, HOLD = "B03", 1.550, 0.106

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Nobody has read it.",
               cite="Cumulative refereed astronomy papers over a %d-year "
                    "career at %s a year growing %.1f%%, against %d read a "
                    "year. Linear axis. assets/gen_lit.py."
                    % (CAREER_Y, PAPERS_YEAR, GROWTH_PCT, 100))

        pw = P(8.20, 3.44)
        ph = _plate_h("growth.png", pw)
        pat = [P(-1.90, 0.0), _plate_top(ph), 0]
        plate = _plate("growth.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        g = _stack(CAREER_PAPERS, "published in a %d-year career" % CAREER_Y,
                   [P(RCOL_X, 0.0), P(1.34, -0.20), 0], col_w, INK,
                   vs=P(36, 29), cs=P(19, 16))
        self.play(FadeIn(g, shift=LEFT * 0.06), run_time=0.7)
        g2 = _stack(CAREER_READ, "read by one person - %.2f%%" % READ_PCT,
                    [P(RCOL_X, 0.0), P(-0.56, -1.26), 0], col_w, ACCT,
                    vs=P(36, 29), cs=P(19, 16))
        self.play(FadeIn(g2, shift=LEFT * 0.06), run_time=0.7)

        closer(self, "it doubles every %d years" % DOUBLE_Y,
               cx=P(-1.90, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B04 — WHAT A SEARCH ACTUALLY RETURNS.
# ═════════════════════════════════════════════════════════════════════════════
class B04_Recall(Paced):
    BEAT, RT, HOLD = "B04", 1.550, 0.423

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "A ranked list, not an answer.",
               cite="P(the paper is in the first k results) = 1 - (1-g)^k, "
                    "for a decent retriever and a poor one (C3).")

        pw = P(8.20, 3.44)
        ph = _plate_h("recall.png", pw)
        pat = [P(-1.90, 0.0), _plate_top(ph), 0]
        plate = _plate("recall.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        a = _marker_row("g = %.2f: %d%% by 20" % (G_GOOD, TOP20_PCT),
                        [P(RCOL_X, 0.0), P(1.42, -0.16), 0], col_w, INK,
                        size=P(20, 17))
        b = _marker_row("g = %.2f: a keyword miss" % G_WEAK,
                        [P(RCOL_X, 0.0), P(0.72, -0.74), 0], col_w, GHOST,
                        size=P(20, 17))
        self.play(FadeIn(a, shift=LEFT * 0.06), FadeIn(b, shift=LEFT * 0.06),
                  run_time=0.8)

        c = _stack("k", "how many you choose to read",
                   [P(RCOL_X, 0.0), P(-0.70, -1.56), 0], col_w, ACCT,
                   vs=P(38, 30), cs=P(18, 15))
        self.play(FadeIn(c, shift=LEFT * 0.06), run_time=0.7)

        closer(self, "the only knob you actually turn", cx=P(-1.90, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B05 — THE COST OF STOPPING AT k.  Structured, because flat it lies.
# ═════════════════════════════════════════════════════════════════════════════
class B05_CostMath(Paced):
    BEAT, RT, HOLD = "B05", 1.550, 0.345

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Which makes reading an arithmetic problem.",
               cite="C(k) = (1-g)^k D + k c. D what a miss costs, c the "
                    "hours one result takes. Structured layout, no LaTeX on "
                    "this host (C5).")

        y = P(1.46, 1.20)
        lab = _fit(_t("what stopping at k costs", size=P(27, 21), color=INK),
                   P(4.10, 3.10))
        lab.move_to([P(-3.60, 0.0), P(y, 2.34), 0])
        eq = _t("=", size=P(32, 26), color=INK)
        eq.move_to([P(-0.90, 0.0), P(y, 1.76), 0])
        self.play(FadeIn(lab), FadeIn(eq), run_time=0.6)

        # Words first, so the SHAPE is readable before any symbol lands.
        w1 = _row([_t("chance you missed it", size=P(23, 18), color=INK),
                   _t("x", size=P(23, 18), color=INK),
                   _t("what a miss costs", size=P(23, 18), color=INK)])
        _fit(w1, P(6.90, 3.30))
        w1.move_to([P(2.30, 0.0), P(y + 0.40, 1.20), 0])
        w2 = _row([_t("+", size=P(23, 18), color=INK),
                   _t("hours you spent reading", size=P(23, 18), color=INK)])
        _fit(w2, P(6.90, 3.30))
        w2.move_to([P(2.30, 0.0), P(y - 0.40, 0.66), 0])
        self.play(FadeIn(w1), FadeIn(w2), run_time=0.85)

        # Then the symbols, on one baseline, with a REAL exponent.
        miss = _sup(_ital("(1 - g)", P(32, 26)), "k", P(32, 26))
        sym = _row([miss,
                    _t("x", size=P(32, 26), color=INK),
                    _ital("D", P(32, 26)),
                    _t("+", size=P(32, 26), color=INK),
                    _ital("k", P(32, 26)),
                    _t("x", size=P(32, 26), color=INK),
                    _ital("c", P(32, 26))], buff=0.20)
        _fit(sym, P(7.40, 3.36))
        sym.move_to([P(2.30, 0.0), P(-0.56, -0.56), 0])
        self.play(FadeIn(sym, shift=UP * 0.06), run_time=0.9)

        out = _fit(_t("read one more, or risk having missed it",
                      size=P(28, 21), color=ACCT, weight="BOLD"),
                   P(9.40, 3.44))
        out.move_to([0, P(-1.90, -1.96), 0])
        und = _underline(out, buff=0.14)
        self.play(FadeIn(out, shift=UP * 0.08), run_time=0.7)
        self.play(Create(und), run_time=0.4)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B06 — AND IT HAS A MINIMUM.  Two questions, two panels.
# ═════════════════════════════════════════════════════════════════════════════
class B06_Curve(Paced):
    BEAT, RT, HOLD = "B06", 1.550, 0.341

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Both of these have a best answer.",
               cite="C(k) for the same retriever and two values of D. The "
                    "y-scales are NOT shared and the k-ranges differ: 0-120 "
                    "left, 0-12 right (C4, C6, C8).")

        # 7.60 WIDE, NOT 9.40. cost.png is the tallest plate in the reel
        # (0.436), and at 9.40 it stood 4.10 units high in a figure band that
        # is 4.30 -- which left 0.20 for two captions and a note, so the note
        # lay across the plate's own bottom rule and the captions collided
        # with the closing line. GATE B caught both. Width is the only lever:
        # the height follows from the ratio.
        pw = P(7.60, 3.44)
        ph = _plate_h("cost.png", pw)
        # PORTRAIT HANGS LOWER. A 2.29:1 plate is only 1.50 units tall in a
        # 4.64-unit portrait band, so hung at the top it left a third of the
        # frame empty between the captions and the closing line.
        pat = [0, _plate_top(ph, P(0.10, 0.95)), 0]
        plate = _plate("cost.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        # THE CAPTIONS HANG OFF THE PLATE'S BOTTOM EDGE and sit at the PANEL
        # CENTRES the generator printed -- not at the minima, which are at
        # different places inside each panel. Their width is bounded by the
        # distance BETWEEN those centres (0.465 * pw), not by the half-frame.
        cap_y = pat[1] - ph / 2.0 - P(0.52, 0.50)
        #
        # PORTRAIT IS 1.36, NOT 1.60. The panel centres are 0.465 * 3.44 =
        # 1.60 apart in portrait, so a 1.60-wide caption met its neighbour
        # EXACTLY -- "a miss costs a person-year" ran straight into "a miss
        # costs an afternoon". GATE B saw 0% overlap and passed it. The
        # portrait string drops "a miss" (shorter only -- never longer).
        cap_w = P(3.30, 1.36)
        _mc = P("a miss costs %s", "costs %s")
        s1 = _stack("read %d" % K_BIG, _mc % D_BIG_LABEL,
                    [pat[0] + PANEL_CX[0] * pw, cap_y, 0], cap_w,
                    ACCT, vs=P(32, 24), cs=P(19, 13))
        s2 = _stack("read %d" % K_SMALL, _mc % D_SMALL_LABEL,
                    [pat[0] + PANEL_CX[1] * pw, cap_y, 0], cap_w,
                    ACCT, vs=P(32, 24), cs=P(19, 13))
        # ONE BASELINE ACROSS THE PAIR. _stack centres each caption on its
        # bounding box, and "person-year" has descenders that "afternoon"
        # lacks, so the two captions sat on two different lines. At 15 pt
        # the longer one was also _fit-shrunk to a smaller size than its
        # neighbour; 13 pt fits both (1.153 and 1.185 measured) unscaled.
        def _base(m):
            b = sorted(q.get_bottom()[1] for q in m.family_members_with_points())
            return b[len(b) // 2] if b else float(m.get_bottom()[1])
        s2[0].shift(UP * (_base(s1[0]) - _base(s2[0])))
        s2[1].shift(UP * (_base(s1[1]) - _base(s2[1])))
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.8)

        # NO NOTE LINE HERE. It used to read "same model, same list - only
        # the stakes changed", wedged between the captions and the closing
        # line at gaps of 0.145 and 0.17 units. GATE B passed it -- the boxes
        # do not quite overlap -- but three centred lines that close together
        # read as one grey wall, and the sentence is already carried by the
        # narration and restated as B07's closing line.
        closer(self, "%dx the reading, and only the stakes changed"
               % (K_BIG // K_SMALL))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B07 — THE TWO QUESTIONS.  Drawn here: the rows must ARRIVE.
# ═════════════════════════════════════════════════════════════════════════════
class B07_TwoQuestions(Paced):
    BEAT, RT, HOLD = "B07", 1.550, 0.747

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "The question decides, not the tool.",
               cite="Expected hours at each optimum, same retriever "
                    "(g = %.2f), %.1f h to read one result (C4, C6, C8)."
                    % (G_GOOD, 0.5))

        cw, ch = P(10.60, 2.56), P(3.52, 4.30)
        cy = P(0.80, 0.32)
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

        h1 = _fit(_t("HAS ANYONE DONE THIS?", size=P(21, 18), color=SOFT,
                     weight="BOLD"), half)
        h1.move_to([ax, ay + P(0.78, 0.70), 0])
        a1 = _fit(_t("read %d" % K_BIG, size=P(30, 24), color=ACCT,
                     weight="BOLD"), half)
        a1.move_to([ax, ay + P(0.06, 0.02), 0])
        a2 = _fit(_t("%.0f expected hours" % C_BIG, size=P(19, 17),
                     color=SOFT), half)
        a2.move_to([ax, ay - P(0.62, 0.58), 0])
        self.play(FadeIn(h1), FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2),
                  run_time=0.85)

        h2 = _fit(_t("WHAT IS THE BEST VALUE?", size=P(21, 18), color=SOFT,
                     weight="BOLD"), half)
        h2.move_to([bx, by + P(0.78, 0.70), 0])
        b1 = _fit(_t("read %d" % K_SMALL, size=P(30, 24), weight="BOLD"),
                  half)
        b1.move_to([bx, by + P(0.06, 0.02), 0])
        b2 = _fit(_t("%.1f expected hours" % C_SMALL, size=P(19, 17),
                     color=SOFT), half)
        b2.move_to([bx, by - P(0.62, 0.58), 0])
        self.play(FadeIn(h2), FadeIn(b1, shift=DOWN * 0.06), FadeIn(b2),
                  run_time=0.85)

        out = _fit(_t("what a miss costs is not in the literature",
                      size=P(27, 20), color=ACCT, weight="BOLD"),
                   P(9.80, 3.44))
        out.move_to([0, P(-1.48, -2.10), 0])
        self.play(FadeIn(out, shift=UP * 0.07), run_time=0.65)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B08 — WHAT THE SUMMARY COSTS.
# ═════════════════════════════════════════════════════════════════════════════
class B08_Summary(Paced):
    BEAT, RT, HOLD = "B08", 1.550, 0.157

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "A summary is k = 1, chosen for you.",
               cite="Expected hours on the question whose miss costs %s. "
                    "Linear axis (C7)." % D_BIG_LABEL)

        # 8.20, NOT 9.40. At 9.40 this plate stood 3.80 units high, which
        # pushed the caption row to y -2.30 and put "one paragraph: k = 1"
        # STRAIGHT THROUGH the closing line. GATE B passed it: the vertical
        # overlap was 0.034 units, about 12% of the closer's height, under
        # its min-overlap threshold. A gate threshold is not a layout budget.
        pw = P(8.20, 3.44)
        ph = _plate_h("summary.png", pw)
        pat = [0, _plate_top(ph, 0.10), 0]
        plate = _plate("summary.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        cap_y = pat[1] - ph / 2.0 - P(0.56, 0.52)
        s1 = _stack("%s h" % C_SUMMARY, "one paragraph: k = 1",
                    [P(-3.10, 0.0), cap_y, 0], P(4.40, 2.00), ACCT,
                    vs=P(34, 26), cs=P(19, 16))
        s2 = _stack("%.0f h" % C_BIG, "the list: k = %d" % K_BIG,
                    [P(3.10, 0.0), P(cap_y, cap_y - 1.00), 0],
                    P(4.40, 2.00), INK, vs=P(34, 26), cs=P(19, 16))
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.8)

        closer(self, "%d times, for one paragraph" % SUMMARY_X)
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B09 — THE CATCH.  Where the argument stops working.
# ═════════════════════════════════════════════════════════════════════════════
class B09_Weak(Paced):
    BEAT, RT, HOLD = "B09", 1.550, 0.527

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "And sometimes there is no best k.",
               cite="C(k) for a poor retriever (g = %.2f) and for a paper "
                    "that is not indexed at all. Same axis, because here "
                    "the heights are the comparison (C9, C10)."
                    % G_WEAK)

        pw = P(7.80, 3.44)
        ph = _plate_h("weak.png", pw)
        pat = [P(PLATE_X, 0.0), _plate_top(ph, 0.10), 0]
        plate = _plate("weak.png", pw, pat)
        self.play(FadeIn(plate), run_time=0.8)

        col_w = P(RCOL_W, 3.44)
        a = _stack("%d results" % K_WEAK, "poor retrieval: %.0f hours"
                   % C_WEAK, [P(RCOL_X, 0.0), P(1.30, -0.26), 0], col_w,
                   INK, vs=P(32, 26), cs=P(18, 15))
        self.play(FadeIn(a, shift=LEFT * 0.06), run_time=0.7)

        rx = pat[0] + WEAK_MIN_DX * pw
        ry = pat[1] + WEAK_MIN_DY * ph
        ring = Circle(radius=P(0.26, 0.15), color=ACC, stroke_width=4.0)
        ring.move_to([rx, ry, 0])
        self.play(Create(ring), run_time=0.6)

        b = _stack("no minimum", "not in the index: every result is cost",
                   [P(RCOL_X, 0.0), P(-0.56, -1.34), 0], col_w, ACCT,
                   vs=P(32, 26), cs=P(18, 15))
        self.play(FadeIn(b, shift=LEFT * 0.06), run_time=0.7)

        closer(self, "then stop searching and ask a person",
               cx=P(PLATE_X, 0.0))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B10 — THE REFRAME.
# ═════════════════════════════════════════════════════════════════════════════
class B10_Reframe(Paced):
    BEAT, RT, HOLD = "B10", 1.486, 0.000

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What the skill actually is.")

        w = P(10.40, 3.44)
        l1 = _fit(_t("\"a better model writes a better summary\"",
                     size=P(28, 20), color=INK), w)
        l1.move_to([0, P(1.95, 1.74), 0])
        self.play(Write(l1), run_time=0.9)
        s1 = _strike(l1)
        self.play(Create(s1), run_time=0.45)

        l2 = _fit(_t("\"reading more results is always safer\"",
                     size=P(28, 20), color=INK), w)
        l2.move_to([0, P(0.60, 0.42), 0])
        self.play(FadeIn(l2), run_time=0.7)
        s2 = _strike(l2)
        self.play(Create(s2), run_time=0.45)

        l3 = _fit(_t("DECIDE HOW DEEP TO READ.", size=P(32, 23), color=ACCT,
                     weight="BOLD"), w)
        l3.move_to([0, P(-0.85, -0.96), 0])
        u3 = _underline(l3, buff=0.16)
        self.play(FadeIn(l3, shift=UP * 0.10), run_time=0.8)
        self.play(Create(u3), run_time=0.45)

        note = _fit(_t("and know when the search cannot help you at all",
                       size=P(21, 16), color=SOFT), P(9.80, 3.44))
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
    subline, and `handle`/`subline` are no longer in its zod schema. An
    unknown prop does not warn -- it renders the component's default, so a
    @HumanitariansAI beat sheet pointing at that card would silently ship
    the wrong channel's name. No shipped alternative takes a handle in BOTH
    aspects, so the beat is authored here. Logged in TEMPLATE-MISSES.md.
    """

    BEAT, RT, HOLD = "B13", 1.550, 0.126

    def construct(self):
        self.camera.background_color = BG
        # ON THE BASELINE, NOT THE BOUNDING BOX. aligned_edge=DOWN aligns to
        # the box bottom, which here is the descender of the y -- Ep. 22
        # shipped a first cut whose period hung a full descender below the
        # line and read as a stray mark on the hairline. The median glyph
        # bottom recovers the baseline whatever the descenders do.
        word = _t("Ask for the List", size=P(90, 58), weight="BOLD")
        stop = Dot(radius=P(0.12, 0.080), color=ACC)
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

        # FOOTER IN THE FIRST PLAY. GATE V samples at 50%, and a frame
        # holding only a title and a rule reads as underfill.
        foot_y = P(BUG_Y, -3.10)
        bug = _t("Humanitarians AI", size=P(22, 19), color=SOFT)
        bug.move_to([0, foot_y, 0]).align_to([X_MAX, 0, 0], RIGHT)
        ser = _t("Ep. 23", size=P(22, 19), color=SOFT)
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
        sub = _fit(_t("Claude for Astronomy - Ep. 23", size=P(28, 22),
                      color=SOFT), P(7.60, 3.30))
        sub.move_to([0, P(-1.34, -1.22), 0])
        self.play(FadeIn(handle), FadeIn(sub), run_time=0.6)
        self.hold_to_beat()
