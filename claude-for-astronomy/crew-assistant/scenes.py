"""scenes.py - Manim scenes for crew-assistant.

*Bring It Aboard.* - ai-explainer, claude-hai, Ep. 24.

PALETTE (Claude fidelity, per skills/make/ai-explainer/SKILL.md)
  cream  #F2F0E9  ground
  ink    #3D3929  all body text
  soft   #6E6A57  secondary text / citations      (4.7:1 on cream)
  ghost  #B9B4A0  STROKES AND FILLS ONLY - never text (2.0:1, fails WCAG)
  acc    #D97757  terracotta - the ONE accent, as a MARK: rule, ring, fill, chip
  accT   #A44A32  the darkened accent for accented TEXT (4.7:1 on cream)

COLOUR CONTRACT FOR THIS REEL - and it never flips
  Terracotta is TIME SPENT WAITING ON EARTH: light-time, the ground's own
  turnaround, and an assistant whose thinking happens on the ground. Ink is
  AN ANSWER GIVEN ABOARD. So in B06 and B07 the brain-aboard bar is the only
  bar with any ink in it, and B08 shows that even there most of the bar is
  still terracotta. Ghost and faint are scaffolding and never text.

NO PLATES IN THIS REEL. Every chart is drawn here, natively, from
assets/crewq.py, which is IMPORTED - so no number on screen is restated by
hand, and GATE B can see every bar and every label (it is nearly blind to the
inside of an ImageMobject). assets/check_crew.py asserts the ten spoken
claims; run it before rendering.

LOGO LAW. No IBM, Airbus, Amazon, Lockheed Martin, DLR or NASA mark exists in
icons/logos/, so NO BEAT REFERS VISUALLY TO A COMPANY. Nodes and bars say "the
station's assistant" and "a data centre in Frankfurt"; the names are spoken
and appear only in the small citation line.

THIS FILE IS ASPECT-AWARE - IT RENDERS BOTH CUTS
  16:9 (3840x2160) and 9:16 (2160x3840). Manim keeps frame_height = 8.0 in
  both, so the VERTICAL band plan is identical either way; only the
  horizontal extent changes - x +-6.15 landscape, x +-1.80 portrait.
  Portrait is NOT a crop: it restacks.

  EVERY SCENE PLAYS THE SAME NUMBER OF REVEALS IN BOTH ASPECTS. No self.play()
  sits inside an `if PORTRAIT` branch - only COORDINATES differ. And where a
  P() picks a different STRING it picks a SHORTER one, never a longer one.

LAYOUT BAND PLAN (every scene obeys it - this is what keeps the gates green)
                        landscape      portrait
  title                   +3.02          +3.14
  hairline                +2.66          +2.84
  the figure       +2.40 .. -1.90   +2.62 .. -2.02
  the closing line        -2.50          -2.42   (terracotta rule 0.28 below)
  the citation            -3.20          -2.95
  the wordmark bug        -3.12          -3.28   (right-anchored, LOGO LAW)

LESSONS CARRIED IN FROM EPS. 22-23, designed out before drawing
  - A horizontal run that mixes ascenders and descenders goes through _row(),
    which puts it on ONE BASELINE; bounding-box centring does not.
  - Two labels side by side are sized against EACH OTHER, not the half-frame.
    A pair that meets edge to edge is 0% overlap to GATE B and touching to a
    viewer.
  - A gate threshold is not a layout budget. Leave >= 0.15 units between any
    two elements, computed from ~0.0093 Manim units of height per font_size
    point of rendered EB Garamond.
  - The outro's period sits on the median glyph bottom, not the box bottom.
  - Give every scene its footer EARLY. GATE V samples at 50% and 85%.
  - Stay inside the proven animation vocabulary: FadeIn, Create, Write,
    GrowFromEdge.
  - Compile with --height 2160 (16:9) and --height 3840 (9:16).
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
_REF_PT = 96


def _text(txt, size, color, weight=None, slant=None):
    """EVERY Text in this file is SET AT 96 PT AND SCALED DOWN.

    Manim's Text loses its word spaces at small font sizes: set directly at
    23 pt, "the lookups the assistant answers" rendered as "thelookups
    theassistant answers", and every row label in the reel had the same
    collapsed spacing. Set at 96 and scaled to 23, the same string spaces
    normally. Height still follows ~0.0093 units per requested point, because
    the scale is exactly size / ref. Every gate passed the collapsed version.

    AND IT MUST STAY ONE LINE. Pango lays text out in a fixed-width box, so
    a long string set at 96 pt WRAPS: the first citation line came out three
    lines deep (0.54 units tall at 17 pt, where one line is ~0.18) and
    crossed the bottom of the safe area. A single line of EB Garamond is
    about 0.0105 units tall per point, so anything over 0.016 per point has
    wrapped; step the reference size down until it has not.
    """
    m = None
    for ref in (_REF_PT, 64, 48, 32, max(int(size), 1)):
        kw = {"font_size": ref, "color": color}
        if SERIF:
            kw["font"] = SERIF
        if weight:
            kw["weight"] = weight
        if slant:
            kw["slant"] = slant
        m = Text(txt, **kw)
        m.scale(float(size) / ref)
        if float(m.height) <= 0.016 * float(size):
            return m
    return m


def _t(txt, size=26, color=None, weight=None):
    return _text(txt, size, color if color is not None else INK, weight)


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
    return _text(txt, size, color, slant="ITALIC")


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
    e = _text(exp_txt, size * 0.66, base.get_color(), slant="ITALIC")
    e.next_to(base, RIGHT, buff=0.05)
    rise = 0.0093 * size * 0.42
    e.shift(UP * rise)
    return VGroup(base, e)




# ─────────────────────────────────────────────────────────────────────────────
#  The numbers: IMPORTED from assets/crewq.py, never restated by hand
# ─────────────────────────────────────────────────────────────────────────────
import math  # noqa: E402
import sys as _sys  # noqa: E402

_sys.path.insert(0, str(HERE / "assets"))
import crewq as Q  # noqa: E402

R_ST = Q.rtt_s(Q.STATION_ONE_WAY_KM)
R_MO = Q.rtt_s(Q.MOON_KM)
R_MN = Q.rtt_s(Q.MARS_NEAR_KM)
R_MF = Q.rtt_s(Q.MARS_FAR_KM)


def _sub(base, sub_txt, size):
    """A real subscript: two-thirds size, italic, dropped below the baseline.

    Written flat, "ta" reads as a product of two variables. Stub-safe: with
    no glyph geometry the drop collapses and the subscript sits beside the
    base.
    """
    s = _text(sub_txt, size * 0.66, base.get_color(), slant="ITALIC")
    s.next_to(base, RIGHT, buff=0.03)
    s.shift(DOWN * (0.0093 * size * 0.30))
    return VGroup(base, s)


def _glyph(c, size, color=INK, italic=False):
    """ONE math glyph, carrying its OWN height above the baseline.

    A centred dot, a minus and a plus do not sit on the baseline; an italic
    f hangs below it. Aligning every token's bottom to the baseline -- the
    first fix for B05 -- dropped the dot to a full stop and the minus to an
    underscore, and floated the f. Set beside a reference "x" (which sits
    exactly on the baseline) the font itself says where the glyph belongs;
    _base_off records it. Stub-safe: with no glyphs the offset is 0.
    """
    sl = "ITALIC" if italic else None
    ref = _text("x" + c, size, color, slant=sl)
    gl = [q for q in ref.submobjects if len(getattr(q, "points", [])) > 0]
    if len(gl) >= 2:
        g = gl[-1].copy()
        g._base_off = float(g.get_bottom()[1]) - float(gl[0].get_bottom()[1])
        return g
    m = _text(c, size, color, slant=sl)
    m._base_off = 0.0
    return m


def _mrow(tokens):
    """An equation run with PER-GAP spacing, on one baseline.

    tokens = [(mobject, gap_before), ...]. Operators get a real space either
    side; parentheses hug what they enclose. A uniform buff cannot do both,
    and MATH-TYPESETTING.md wants grouping visible.
    """
    parts = [m for m, _ in tokens]
    for i in range(1, len(parts)):
        parts[i].next_to(parts[i - 1], RIGHT, buff=tokens[i][1])
    def base_of(m):
        # isinstance, not hasattr: GATE A's stub answers ANY attribute with
        # a callable, so hasattr() is true there and the arithmetic breaks.
        off = m.__dict__.get("_base_off") if hasattr(m, "__dict__") else None
        if isinstance(off, (int, float)):
            return float(m.get_bottom()[1]) - off
        gl = [q for q in m.family_members_with_points()]
        if gl:
            bb = sorted(q.get_bottom()[1] for q in gl)
            return bb[len(bb) // 2]
        return float(m.get_bottom()[1])
    line = base_of(parts[0])
    for m in parts:
        m.shift(UP * (line - base_of(m)))
    return VGroup(*parts)


def _at_left(m, x, y):
    m.move_to([0, y, 0])
    m.align_to([x, 0, 0], LEFT)
    return m


def _at_right(m, x, y):
    m.move_to([0, y, 0])
    m.align_to([x, 0, 0], RIGHT)
    return m


def _label_run(name, value, size, vcol=INK):
    """A row label: the name, then its value in bold, ON ONE BASELINE."""
    return _row([_t(name, size=size, color=INK),
                 _t(value, size=size, color=vcol, weight="BOLD")], buff=0.24)


def _segs(x_left, y, W, vmax, segs, h):
    """A bar built from coloured segments, laid end to end from x_left."""
    parts, x = [], x_left
    for v, c in segs:
        w = W * float(v) / float(vmax)
        parts.append(_bar(x, y, w, h, c))
        x += w
    return VGroup(*parts)


def _legend(y, w):
    """What the two colours mean. Same in every chart; never flips."""
    # THE LABEL HUGS ITS DOT. _legend_row centres its label in whatever
    # width is left, which for a short label leaves the dot stranded a
    # third of the row away from the words it keys -- the first render of
    # B06 showed exactly that. Here the label starts a fixed gap after the
    # dot, so the pair reads as one item at any width.
    def item(text, col, x, yy, size):
        r = P(0.11, 0.09)
        d = Dot([x + r, yy, 0], radius=r, color=col)
        lab = _t(text, size=size, color=INK)
        _at_left(lab, x + 2 * r + P(0.16, 0.12), yy)
        return VGroup(d, lab)
    if PORTRAIT:
        return VGroup(item("answered aboard", INK, -1.10, y + 0.20, 15),
                      item("waiting on Earth", ACC, -1.10, y - 0.18, 15))
    return VGroup(item("answered aboard", INK, -3.40, y, 19),
                  item("waiting on Earth", ACC, 0.60, y, 19))


def _budget_rows(scene, rows, vmax, y0=None):
    """Three labelled bars, one reveal each, in either aspect.

    rows = [(name_landscape, name_portrait, value_text, segments), ...]
    The label sits ABOVE its bar, left-aligned, so the layout never depends
    on how long a bar is -- a bar can be a sliver or the full width and its
    label still has the whole row.
    """
    xl, W = P(-5.40, -1.72), P(10.80, 3.44)
    pitch = P(1.10, 1.15)
    y0 = P(1.85, 2.10) if y0 is None else y0
    ls, h = P(23, 16), P(0.34, 0.28)
    for i, (nl, np_, val, segs) in enumerate(rows):
        y = y0 - i * pitch
        lab = _fit(_label_run(P(nl, np_), val, ls), W)
        _at_left(lab, xl, y)
        bar = _segs(xl, y - P(0.40, 0.36), W, vmax, segs, h)
        scene.play(FadeIn(lab), GrowFromEdge(bar, LEFT), run_time=0.8)


# ═════════════════════════════════════════════════════════════════════════════
#  B01 — PRESENTER.
# ═════════════════════════════════════════════════════════════════════════════
class B01_Presenter(Paced):
    BEAT, RT, HOLD = "B01", 1.550, 0.434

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

        ser = _t("Ep. 24", size=P(21, 19), color=SOFT)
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

        a1 = _t("THE SMARTEST BRAIN", size=P(26, 23), weight="BOLD")
        b1 = _t("A BRAIN ABOARD", size=P(26, 23), color=ACCT, weight="BOLD")
        # ONE SIZE FOR THE PAIR. Fitted separately, the longer heading was
        # shrunk below its neighbour and the two read as unequal claims.
        # Both take the SMALLER of the two fit factors, measured unfitted.
        _fa = [half_w / float(m.width) for m in (a1, b1) if float(m.width) > 0]
        if _fa and min(_fa) < 1.0:
            a1.scale(min(_fa))
            b1.scale(min(_fa))
        a1.move_to([a_at[0], a_at[1] + P(0.28, 0.24), 0])
        a2 = _t("is what you would build", size=P(20, 18), color=SOFT)
        b2 = _t("is what you need", size=P(20, 18), color=SOFT)
        _fb = [half_w / float(m.width) for m in (a2, b2) if float(m.width) > 0]
        if _fb and min(_fb) < 1.0:
            a2.scale(min(_fb))
            b2.scale(min(_fb))
        a2.move_to([a_at[0], a_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2), run_time=0.55)

        b1.move_to([b_at[0], b_at[1] + P(0.28, 0.24), 0])
        b2.move_to([b_at[0], b_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(b1, shift=DOWN * 0.06), FadeIn(b2), run_time=0.55)

        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B03 — THE LIGHT.  Round trips on a log axis, against the ground's 5 min.
# ═════════════════════════════════════════════════════════════════════════════
class B03_Light(Paced):
    """A DOT PLOT, NOT BARS. On a log axis a bar has to start somewhere
    arbitrary (here it would be 0.1 s), and its length then means nothing.
    A dot at the value, on a faint guide, says only what is true."""

    BEAT, RT, HOLD = "B03", 1.550, 0.175

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Light is fast. The ground is not.",
               cite="Round-trip light-time, log axis. The station's is a "
                    "lower bound: up to a relay in geostationary orbit and "
                    "back down (C1, C2).")

        xl, W = P(-5.40, -1.72), P(10.80, 3.44)
        lo, hi = math.log10(0.1), math.log10(3600.0)

        def X(t):
            return xl + W * (math.log10(t) - lo) / (hi - lo)

        top, pitch = P(1.62, 1.72), P(0.80, 0.86)
        ax_y = P(-1.50, -1.52)
        axis = Line([xl, ax_y, 0], [xl + W, ax_y, 0], color=GHOST,
                    stroke_width=2.2)
        ticks, tlabs = VGroup(), VGroup()
        marks = ((1, "1 s"), (10, "10 s"), (60, "1 min"), (600, "10 min"),
                 (3600, "1 h"))
        for t, s in marks:
            ticks.add(Line([X(t), ax_y, 0], [X(t), ax_y - 0.10, 0],
                           color=GHOST, stroke_width=2.2))
            lab = _t(s, size=P(17, 13), color=SOFT)
            if t == 3600:
                _at_right(lab, xl + W, ax_y - 0.27)
            else:
                lab.move_to([X(t), ax_y - 0.27, 0])
            tlabs.add(lab)
        self.play(Create(axis), FadeIn(ticks), FadeIn(tlabs), run_time=0.8)

        rows = (("the station", R_ST), ("the Moon", R_MO),
                ("Mars, nearest", R_MN), ("Mars, farthest", R_MF))
        for i, (nm, R) in enumerate(rows):
            y = top - i * pitch
            val = ("%.2f s" % R) if R < 60 else ("%.1f min" % (R / 60.0))
            lab = _fit(_label_run(nm, val, P(21, 16)), P(7.0, 2.30))
            _at_left(lab, xl, y)
            dy = y - P(0.36, 0.34)
            guide = Line([xl, dy, 0], [X(R), dy, 0], color=RULE,
                         stroke_width=2.0)
            dot = Dot([X(R), dy, 0], radius=P(0.11, 0.085), color=ACC)
            self.play(FadeIn(lab), Create(guide), FadeIn(dot), run_time=0.7)

        gx = X(Q.T_GROUND)
        gl = DashedLine([gx, ax_y, 0], [gx, top + 0.24, 0], color=INK,
                        stroke_width=3.0, dash_length=0.09)
        gt = _fit(_t("the ground thinks: 5 min", size=P(20, 14), color=INK,
                     weight="BOLD"), P(4.0, 1.90))
        gt.move_to([gx, top + 0.42, 0])
        if float(gt.get_right()[0]) > X_MAX - 0.04:
            gt.align_to([X_MAX - 0.04, 0, 0], RIGHT)
        self.play(Create(gl), FadeIn(gt), run_time=0.8)

        closer(self, "near Earth, the light is not the wait")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B04 — THE ROUTE.  Where the first crew assistant did its thinking.
# ═════════════════════════════════════════════════════════════════════════════
def _node(name, sub, at, w, h, accent=False):
    card = _card(w, h, at, stroke=ACC if accent else GHOST,
                 sw=3.0 if accent else 1.8)
    n = _fit(_t(name, size=P(21, 17), color=ACCT if accent else INK,
                weight="BOLD"), w - 0.22)
    s = _fit(_t(sub, size=P(16, 13), color=SOFT), w - 0.22)
    n.move_to([at[0], at[1] + P(0.20, 0.12), 0])
    s.move_to([at[0], at[1] - P(0.22, 0.14), 0])
    return VGroup(card, n, s)


def _hop(a, b):
    return Arrow(a, b, buff=0.0, color=ACC, stroke_width=3.0,
                 max_tip_length_to_length_ratio=0.45, tip_length=0.12)


class B04_Route(Paced):
    BEAT, RT, HOLD = "B04", 1.550, 1.158

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "The first one thought in Frankfurt.",
               cite="CIMON (Airbus, DLR, IBM), first used November 2018. "
                    "Route per Airbus: satellite, Columbus Control Centre, "
                    "BIOTESC Lucerne, IBM Cloud Frankfurt.")

        spec = (("the assistant", "aboard the station"),
                ("relay satellite", "geostationary orbit"),
                ("ground station", "Germany"),
                ("ground team", "Lucerne"),
                ("speech model", "data centre, Frankfurt"))
        if PORTRAIT:
            w, h, cx = 2.60, 0.62, -0.25
            ys = [2.12 - 0.85 * i for i in range(5)]
            ats = [[cx, y, 0] for y in ys]
        else:
            w, h, cy = 2.08, 1.14, 0.95
            xs = [-4.76 + 2.38 * i for i in range(5)]
            ats = [[x, cy, 0] for x in xs]
        nodes = [_node(n, s, at, w, h, accent=(i == 4))
                 for i, ((n, s), at) in enumerate(zip(spec, ats))]

        def link(i):
            a, b = ats[i], ats[i + 1]
            if PORTRAIT:
                return _hop([a[0], a[1] - h / 2.0 - 0.03, 0],
                            [b[0], b[1] + h / 2.0 + 0.03, 0])
            return _hop([a[0] + w / 2.0 + 0.03, a[1], 0],
                        [b[0] - w / 2.0 - 0.03, b[1], 0])

        self.play(FadeIn(nodes[0]), run_time=0.6)
        self.play(*[FadeIn(nodes[i]) for i in (1, 2, 3)],
                  *[Create(link(i)) for i in (0, 1, 2)], run_time=1.0)
        self.play(FadeIn(nodes[4]), Create(link(3)), run_time=0.7)

        if PORTRAIT:
            rx = 1.50
            a5, a1 = ats[4], ats[0]
            back = VGroup(
                Line([a5[0] + w / 2.0, a5[1], 0], [rx, a5[1], 0], color=ACC,
                     stroke_width=3.0),
                Line([rx, a5[1], 0], [rx, a1[1], 0], color=ACC,
                     stroke_width=3.0),
                _hop([rx, a1[1], 0], [a1[0] + w / 2.0 + 0.02, a1[1], 0]))
            note_y = -1.86
        else:
            ry = -0.62
            a5, a1 = ats[4], ats[0]
            back = VGroup(
                Line([a5[0], a5[1] - h / 2.0, 0], [a5[0], ry, 0], color=ACC,
                     stroke_width=3.0),
                Line([a5[0], ry, 0], [a1[0], ry, 0], color=ACC,
                     stroke_width=3.0),
                _hop([a1[0], ry, 0], [a1[0], a1[1] - h / 2.0 - 0.02, 0]))
            note_y = -1.00
        note = _fit(_t("and back, for every sentence", size=P(21, 15),
                       color=SOFT), P(6.0, 3.10))
        note.move_to([0, note_y, 0])
        self.play(Create(back), FadeIn(note), run_time=0.9)

        closer(self, "its brain stayed on Earth")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B05 — THE BUDGET.  Words first, then the structured symbols.
# ═════════════════════════════════════════════════════════════════════════════
class B05_Budget(Paced):
    BEAT, RT, HOLD = "B05", 1.550, 0.681

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "So count the waiting.",
               cite="n: questions a day. f: the share that are lookups. t "
                    "(subscript a): the assistant's answer time. R: round-trip "
                    "light. T: the ground's turnaround.")

        y = P(1.50, 1.20)
        lab = _fit(_t("the crew's wait, per day", size=P(27, 21), color=INK),
                   P(4.10, 3.10))
        lab.move_to([P(-3.60, 0.0), P(y, 2.34), 0])
        eq = _t("=", size=P(32, 26), color=INK)
        eq.move_to([P(-0.90, 0.0), P(y, 1.84), 0])
        self.play(FadeIn(lab), FadeIn(eq), run_time=0.6)

        w1 = _t("the lookups the assistant answers", size=P(23, 17),
                color=INK)
        _fit(w1, P(6.90, 3.30))
        w1.move_to([P(2.30, 0.0), P(y + 0.40, 1.30), 0])
        w2 = _row([_t("+", size=P(23, 17), color=INK),
                   _t("the rest, which wait for the ground", size=P(23, 17),
                      color=INK)])
        _fit(w2, P(6.90, 3.30))
        w2.move_to([P(2.30, 0.0), P(y - 0.40, 0.80), 0])
        self.play(FadeIn(w1), FadeIn(w2), run_time=0.85)

        # n[ f·t_a + (1 − f)(R + T) ]. Variables italic; digits, operators,
        # brackets upright (MATH-TYPESETTING.md). The first draft italicised
        # "(1 - f)" whole -- slanted parens, a slanted 1, a hyphen for the
        # minus -- and used an upright "x" for multiplication right beside
        # italic variables, where it read as a variable x. Products are now
        # juxtaposed, with one centred dot where two letters would collide.
        s = P(34, 26)
        op, hug = P(0.16, 0.11), P(0.035, 0.025)

        def U(c):
            return _glyph(c, s)

        def I(c):
            return _glyph(c, s, italic=True)
        sym = _mrow([(I("n"), 0), (U("["), hug), (I("f"), op * 0.6),
                     (U("\u00b7"), hug), (_sub(I("t"), "a", s), hug),
                     (U("+"), op), (U("("), op), (U("1"), hug),
                     (U("\u2212"), op * 1.05), (I("f"), op * 0.55),
                     (U(")"), hug), (U("("), hug), (I("R"), hug),
                     (U("+"), op), (I("T"), op), (U(")"), hug),
                     (U("]"), op * 0.6)])
        _fit(sym, P(8.40, 3.40))
        sym.move_to([P(2.30, 0.0), P(-0.20, -0.06), 0])
        self.play(FadeIn(sym, shift=UP * 0.06), run_time=0.9)

        if PORTRAIT:
            asm = VGroup(
                _fit(_t("assumed: 20 questions a day, 9 in 10 lookups",
                        size=14, color=SOFT), 3.40),
                _fit(_t("15 s per answer, 5 min for the ground",
                        size=14, color=SOFT), 3.40))
            asm[0].move_to([0, -0.92, 0])
            asm[1].move_to([0, -1.24, 0])
        else:
            asm = VGroup(_fit(_t(
                "assumed: 20 questions a day  -  9 in 10 are lookups  -  "
                "15 s per answer  -  5 min for the ground", size=19,
                color=SOFT), 10.6))
            asm[0].move_to([0, -1.22, 0])
        self.play(FadeIn(asm), run_time=0.6)

        closer(self, "the lookups are the part it can take")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B06 — THE STATION.  Where the brain lives barely matters here.
# ═════════════════════════════════════════════════════════════════════════════
class B06_Station(Paced):
    BEAT, RT, HOLD = "B06", 1.550, 0.742

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "At the station, it barely mattered.",
               cite="Minutes of waiting per crew day at the station, with the "
                    "assumptions stated in B05. Linear axis (C3, C4).")
        g, c, a = (Q.w_ground(R_ST) / 60, Q.w_cloud(R_ST) / 60,
                   Q.w_aboard(R_ST) / 60)
        lk, jd = Q.lookups_s() / 60, Q.judgment_s(R_ST) / 60
        vmax = g * 1.04
        _budget_rows(self, [
            ("ask the ground for everything", "ask the ground",
             "%.1f min" % g, [(g, ACC)]),
            ("an assistant thinking on Earth", "brain on Earth",
             "%.1f min" % c, [(c, ACC)]),
            ("the same assistant, aboard", "brain aboard",
             "%.1f min" % a, [(lk, INK), (jd, ACC)])], vmax)
        self.play(FadeIn(_legend(P(-1.50, -1.30), P(3.60, 3.00))),
                  run_time=0.5)
        sec = Q.w_cloud(R_ST) - Q.w_aboard(R_ST)
        closer(self, "thinking in Frankfurt: %d seconds a day"
               % int(round(sec)))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B07 — MARS.  The same three bars, in hours.
# ═════════════════════════════════════════════════════════════════════════════
class B07_Mars(Paced):
    BEAT, RT, HOLD = "B07", 1.550, 1.417

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "At Mars, it decides everything.",
               cite="Hours of waiting per crew day at Mars-farthest, 401 "
                    "million km. Callisto (Lockheed Martin, Amazon, Cisco) "
                    "flew on Artemis I. Linear axis (C5).")
        g, c, a = (Q.w_ground(R_MF) / 3600, Q.w_cloud(R_MF) / 3600,
                   Q.w_aboard(R_MF) / 3600)
        lk, jd = Q.lookups_s() / 3600, Q.judgment_s(R_MF) / 3600
        vmax = g * 1.04
        _budget_rows(self, [
            ("ask the ground for everything", "ask the ground",
             "%.1f h" % g, [(g, ACC)]),
            ("an assistant thinking on Earth", "brain on Earth",
             "%.1f h" % c, [(c, ACC)]),
            ("the same assistant, aboard", "brain aboard",
             "%.1f h" % a, [(lk, INK), (jd, ACC)])], vmax)
        self.play(FadeIn(_legend(P(-1.50, -1.30), P(3.60, 3.00))),
                  run_time=0.5)
        closer(self, "brain aboard: %.1f hours, not %.0f" % (a, c))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B08 — THE SPLIT.  Questions against time: the proportions invert.
# ═════════════════════════════════════════════════════════════════════════════
class B08_Split(Paced):
    BEAT, RT, HOLD = "B08", 1.518, 0.000

    def construct(self):
        self.camera.background_color = BG
        a_h = Q.w_aboard(R_MF) / 3600
        chrome(self, "Where the hours go.",
               cite="Brain aboard, Mars-farthest: the same %.1f hours, split "
                    "by kind of question. Each bar is 100%% (C6)." % a_h)
        xl, W = P(-5.40, -1.72), P(10.80, 3.44)
        nl, h = P(23, 17), P(0.40, 0.32)
        sl = P(20, 15)
        n_look = int(round(Q.N_Q * Q.F_LOOKUP))
        n_judg = Q.N_Q - n_look
        lk, jd = Q.lookups_s() / 60, Q.judgment_s(R_MF) / 60
        share = jd / (lk + jd)
        rows = (("the %d questions" % Q.N_Q, P(1.55, 1.85),
                 [(n_look, INK), (n_judg, ACC)],
                 "%d lookups" % n_look, "%d judgment calls" % n_judg),
                ("the %.1f hours of waiting" % a_h, P(-0.20, 0.10),
                 [(lk, INK), (jd, ACC)],
                 "%.1f min" % lk, "%.0f min" % jd))
        for name, y, segs, left, right in rows:
            n = _fit(_t(name, size=nl, color=INK, weight="BOLD"), W)
            _at_left(n, xl, y)
            by = y - P(0.42, 0.40)
            track = _track(xl, by, W, h)
            self.play(FadeIn(n), Create(track), run_time=0.6)
            tot = sum(v for v, _ in segs)
            bar = _segs(xl, by, W, tot, segs, h)
            ly = by - h / 2.0 - P(0.26, 0.22)
            lt = _fit(_t(left, size=sl, color=INK), P(4.6, 1.40))
            _at_left(lt, xl, ly)
            rt = _fit(_t(right, size=sl, color=ACCT, weight="BOLD"),
                      P(4.6, 1.70))
            _at_right(rt, xl + W, ly)
            self.play(GrowFromEdge(bar, LEFT), FadeIn(lt), FadeIn(rt),
                      run_time=0.8)
        closer(self, "%.0f%% of the wait is two questions" % (100 * share))
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B09 — THE FLOOR.  The falsification of "just make it faster".
# ═════════════════════════════════════════════════════════════════════════════
class B09_Floor(Paced):
    BEAT, RT, HOLD = "B09", 1.550, 0.630

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Faster doesn't move the floor.",
               cite="Brain aboard, Mars-farthest. The floor is (1 - f) of "
                    "asking the ground: one tenth, at any distance and any "
                    "speed (C7, C8). Linear axis.")
        jd = Q.judgment_s(R_MF) / 60
        t1 = Q.w_aboard(R_MF) / 60
        t2 = Q.w_aboard(R_MF, ta=Q.T_ASSIST / 10.0) / 60
        lk1 = Q.lookups_s() / 60
        lk2 = Q.lookups_s(ta=Q.T_ASSIST / 10.0) / 60
        vmax = 115.0
        xl, W = P(-5.40, -1.72), P(10.80, 3.44)
        fx = xl + W * jd / vmax
        y0 = P(1.50, 1.80)

        _budget_rows(self, [
            ("the assistant today, 15 s an answer", "today, 15 s",
             "%.1f min" % t1, [(lk1, INK), (jd, ACC)]),
            ("ten times faster, 1.5 s", "10x faster",
             "%.1f min" % t2, [(lk2, INK), (jd, ACC)]),
            ("infinitely fast", "infinitely fast",
             "%.1f min" % jd, [(jd, ACC)])], vmax, y0=y0)

        # The floor's label sits ABOVE the first row, so the rows start
        # lower here than in B06/B07. At the shared y0 the label pressed
        # against the title hairline (0.18 units clear) on the first render.
        top = y0 + P(0.36, 0.32)
        bot = y0 - 2 * P(1.10, 1.15) - P(0.62, 0.56)
        fl = DashedLine([fx, bot, 0], [fx, top, 0], color=INK,
                        stroke_width=3.0, dash_length=0.09)
        ft = _fit(_t(P("the floor: two judgment calls",
                       "floor: 2 judgment calls"), size=P(20, 14),
                     color=INK, weight="BOLD"), P(4.40, 1.70))
        ft.move_to([fx, top + 0.18, 0])
        if float(ft.get_right()[0]) > X_MAX - 0.04:
            ft.align_to([X_MAX - 0.04, 0, 0], RIGHT)
        self.play(Create(fl), FadeIn(ft), run_time=0.8)

        closer(self, "the floor is what it must not answer")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B10 — THE REFRAME.
# ═════════════════════════════════════════════════════════════════════════════
class B10_Reframe(Paced):
    BEAT, RT, HOLD = "B10", 1.102, 0.000

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What the design question is.")

        w = P(10.40, 3.44)
        l1 = _fit(_t("\"build a smarter assistant\"", size=P(28, 20),
                     color=INK), w)
        l1.move_to([0, P(1.95, 1.74), 0])
        self.play(Write(l1), run_time=0.9)
        s1 = _strike(l1)
        self.play(Create(s1), run_time=0.45)

        l2 = _fit(_t("\"build a faster assistant\"", size=P(28, 20),
                     color=INK), w)
        l2.move_to([0, P(0.60, 0.42), 0])
        self.play(FadeIn(l2), run_time=0.7)
        s2 = _strike(l2)
        self.play(Create(s2), run_time=0.45)

        l3 = _fit(_t("KNOW WHERE THE BRAIN LIVES.", size=P(32, 23),
                     color=ACCT, weight="BOLD"), w)
        l3.move_to([0, P(-0.85, -0.96), 0])
        u3 = _underline(l3, buff=0.16)
        self.play(FadeIn(l3, shift=UP * 0.10), run_time=0.8)
        self.play(Create(u3), run_time=0.45)

        note = _fit(_t("and which questions are its to answer",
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
    @NikBearBrown (OUTRO-LOCK.md): the handle is hardcoded and `handle` /
    `subline` are not in its zod schema, so an unknown prop would silently
    render the wrong channel. Authored here instead.
    """

    BEAT, RT, HOLD = "B13", 1.550, 0.076

    def construct(self):
        self.camera.background_color = BG
        # ON THE BASELINE, NOT THE BOUNDING BOX: the median glyph bottom.
        word = _t("Bring It Aboard", size=P(90, 58), weight="BOLD")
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

        foot_y = P(BUG_Y, -3.10)
        bug = _t("Humanitarians AI", size=P(22, 19), color=SOFT)
        bug.move_to([0, foot_y, 0]).align_to([X_MAX, 0, 0], RIGHT)
        ser = _t("Ep. 24", size=P(22, 19), color=SOFT)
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
        sub = _fit(_t("Claude for Astronomy - Ep. 24", size=P(28, 22),
                      color=SOFT), P(7.60, 3.30))
        sub.move_to([0, P(-1.34, -1.22), 0])
        self.play(FadeIn(handle), FadeIn(sub), run_time=0.6)
        self.hold_to_beat()
