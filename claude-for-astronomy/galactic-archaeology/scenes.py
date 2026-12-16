"""scenes.py - Manim scenes for galactic-archaeology.

*Change What You Plot.* - ai-explainer, claude-hai, Ep. 19.

PALETTE (Claude fidelity, per skills/make/ai-explainer/SKILL.md)
  cream  #F2F0E9  ground
  ink    #3D3929  all body text
  soft   #6E6A57  secondary text / citations      (4.7:1 on cream)
  ghost  #B9B4A0  STROKES AND FILLS ONLY - never text (2.0:1, fails WCAG)
  acc    #D97757  terracotta - the ONE accent, as a MARK: rule, ring, fill, chip
  accT   #A44A32  the darkened accent for accented TEXT (4.7:1 on cream)

COLOUR CONTRACT FOR THIS REEL - and it never flips
  On the PLATES, terracotta is THE ACCRETED SATELLITE - the thing we are
  trying to find - and ink is EVERYTHING ELSE, the smooth halo it is hiding
  inside. The whole episode is those two colours being indistinguishable in
  sky.png and unmistakable in iom.png, with nothing changed between them but
  the axes.

    B04  sky.png   terracotta scattered through ink: no pattern
    B06  iom.png   the same terracotta, one knot
    B05  orbit.png one star's path, and its one unmoving point

  OFF the plates, terracotta is the ordinary house accent: one emphasis per
  beat (a closer, a struck row, the half of a card that matters). That is not
  a second meaning for the colour, it is the brand's normal use of it, and no
  beat ever puts a plate's population next to an accent that means emphasis.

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

LAYOUT BAND PLAN (every scene obeys it - this is what keeps the gates green)
                        landscape      portrait
  title                   +3.02          +3.14
  hairline                +2.66          +2.84
  the figure       +2.40 .. -1.90   +2.62 .. -2.02
  the closing line        -2.50          -2.42   (terracotta rule 0.28 below)
  the citation            -3.20          -2.95
  the wordmark bug        -3.12          -3.28   (right-anchored, LOGO LAW)

PLATES - all five from assets/gen_gaia.py, which asserts NINE claims and
writes nothing if any fails. Plates carry IMAGERY ONLY; every label on screen
is placed here, OUTSIDE the plate, because a plate arrives as an ImageMobject
and GATE B is nearly blind to its interior.

PLATE GEOMETRY - ph = pw * (ih/iw). Do this arithmetic, do not assume it.
      sky     1880x980   0.52128      iom     1560x1040  0.66667
      orbit   1880x900   0.47872      funnel  1880x620   0.32979
      linkage 1560x820   0.52564
  The landscape figure band is 4.30 units tall, so iom.png caps at pw 6.4 and
  runs narrower still on the beats that need a label row underneath.

B07 HAS NO PLATE. Its four bars must GROW to 99/90 and then crawl to 33/28 --
that motion IS the beat -- and a plate is a still image. The numbers are the
ones gen_gaia.py asserts (C4, C5), restated here as constants.

GATE NOTES (inherited; every one of these was paid for on Eps. 03-18)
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
    character and Ep. 09 rendered it as stray digits. Words, not symbols.
  - Leave >= 0.15 units between any two elements. 0.04 is eleven pixels at 4K
    and reads as contact. GATE B samples FRAMES, so two elements revealed in
    different plays can overlap in the final composition and never be sampled
    together - Ep. 18 shipped two of those past a 20/20 strict pass. Do the
    box arithmetic by hand for anything placed on a shared line.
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
    "sky.png": 980.0 / 1880.0,
    "iom.png": 1040.0 / 1560.0,
    "orbit.png": 900.0 / 1880.0,
    "funnel.png": 620.0 / 1880.0,
    # linkage.png is CROPPED to its ink by the generator, so its size is not
    # the canvas it was drawn on. Re-read it after any change there.
    "linkage.png": 581.0 / 1556.0,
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
PLATE_X = -1.30        # landscape plates that carry a right-hand column
RCOL_X = 4.24          # centre of that column
RCOL_W = 3.44          # and its width: it spans x 2.52 .. 5.96

# funnel.png: bars 112 px tall from y=70, pitch 182; canvas 620 tall, centre
# 310. Manim y is UP and PIL y is DOWN, so the offset is negated. Get that
# backwards and a label points at the wrong row, which looks like a layout bug
# and is not.
FUNNEL_DY = [(310.0 - (70 + 56 + i * 182)) / 620.0 for i in range(3)]

# orbit.png: the rosette is centred on the left half, the box on the right.
ORBIT_DX = 0.25

# iom.png: the satellite knot sits essentially at the plate's centre -- the
# clump is at Lz ~ -29 against a span of several thousand, and at E = 1.60e5
# against a 0.5-99.5 percentile span centred near 1.58e5. Derived, not
# eyeballed: see gen_gaia.py's _iom_xy().
IOM_RING_DX, IOM_RING_DY = 0.006, 0.029
IOM_RING_R = 0.070          # as a fraction of plate WIDTH

# B07's numbers, asserted in gen_gaia.py as C4 and C5.
IOM_COMP, IOM_PUR = 0.99, 0.90
POS_COMP, POS_PUR = 0.33, 0.28


# ═════════════════════════════════════════════════════════════════════════════
#  B01 — PRESENTER
# ═════════════════════════════════════════════════════════════════════════════
class B01_Presenter(Paced):
    BEAT, RT, HOLD = "B01", 1.550, 0.440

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
        ser = _t("Ep. 19", size=P(21, 19), color=SOFT)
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

        a1 = _fit(_t("THE ALGORITHM", size=P(26, 23), weight="BOLD"), half_w)
        a1.move_to([a_at[0], a_at[1] + P(0.28, 0.24), 0])
        a2 = _fit(_t("was the easy part", size=P(20, 18), color=SOFT), half_w)
        a2.move_to([a_at[0], a_at[1] - P(0.26, 0.22), 0])
        self.play(FadeIn(a1, shift=DOWN * 0.06), FadeIn(a2), run_time=0.55)

        b1 = _fit(_t("THE AXES", size=P(26, 23), color=ACCT, weight="BOLD"),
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
    BEAT, RT, HOLD = "B02", 1.550, 0.583

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "The whole idea, in one breath.")

        cw, ch = P(10.40, 3.44), P(4.00, 4.20)
        cy = P(0.35, 0.30)
        card = _card(cw, ch, [0, cy, 0])
        self.play(Create(card), run_time=0.55)

        ys = (cy + ch * 0.30, cy, cy - ch * 0.30)
        heads = ("THE STARS SCATTER",
                 "THE ORBITS DO NOT",
                 "SO CHANGE THE AXES")
        subs = ("position forgets where they came from",
                "energy and angular momentum are conserved",
                None)
        for i, (h, sub, y) in enumerate(zip(heads, subs, ys)):
            col = ACCT if i == 2 else INK
            ht = _fit(_t(h, size=P(29, 23), color=col, weight="BOLD"),
                      cw - 0.70)
            ht.move_to([0, y + P(0.20, 0.17), 0])
            if sub:
                st = _fit(_t(sub, size=P(20, 17), color=SOFT), cw - 0.90)
                st.move_to([0, y - P(0.22, 0.19), 0])
                self.play(FadeIn(ht, shift=DOWN * 0.08), FadeIn(st),
                          run_time=0.6)
            else:
                self.play(FadeIn(ht, shift=DOWN * 0.08), run_time=0.6)
                self.play(Create(_underline(ht, buff=0.13)), run_time=0.35)

        closer(self, "same stars, same instant, nothing added")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B03 — THE DATA   plate: funnel.png
# ═════════════════════════════════════════════════════════════════════════════
class B03_TheData(Paced):
    BEAT, RT, HOLD = "B03", 1.550, 0.321

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What Gaia actually hands you.",
               cite="Gaia DR3 (Gaia Collaboration, Vallenari et al. 2023). "
                    "DR2 carried 7.2M radial velocities.")

        pw = P(7.60, 3.40)
        ph = _plate_h("funnel.png", pw)
        px, py = P(2.05, 0.0), P(0.55, 1.95)
        plate = _plate("funnel.png", pw, [px, py, 0])
        self.play(FadeIn(plate), run_time=0.7)

        # THE AXIS NOTE LANDS SECOND, BEFORE ANY ROW. 1.8e9 against 3.4e7 is a
        # factor of 53; without this the bars read linear and the gap looks
        # like "a bit smaller".
        note = _fit(_t("log scale - every rail is another x10",
                       size=P(20, 17), color=SOFT), pw * 0.95)
        note.move_to([px, py - ph / 2.0 - P(0.30, 0.26), 0])
        self.play(FadeIn(note), run_time=0.45)

        col_x = P(-4.20, 0.0)
        col_w = P(3.50, 3.44)
        rows = (("1.8 billion", "sources in DR3", INK),
                ("585 million", "five-parameter astrometry", INK),
                ("33.8 million", "with a RADIAL VELOCITY", ACCT))
        for i, (val, cap, col) in enumerate(rows):
            if PORTRAIT:
                ry = (0.42, -0.42, -1.26)[i]
            else:
                ry = py + FUNNEL_DY[i] * ph
            # THE ROW PITCH IS FIXED BY THE PLATE, so the type has to fit it.
            # Landscape rows are 0.736 units apart (they align to the bars),
            # and a 34 pt numeral plus a 19 pt caption at +-0.22 leaves only
            # 0.05 between one row's caption and the next row's numeral --
            # which reads as a single crowded block. 28/17 at +-0.18 clears
            # 0.15 both within a row and between rows.
            v = _fit(_t(val, size=P(28, 24), color=col, weight="BOLD"),
                     col_w * 0.92)
            v.move_to([col_x, ry + P(0.18, 0.18), 0])
            c = _fit(_t(cap, size=P(17, 15), color=SOFT), col_w)
            c.move_to([col_x, ry - P(0.18, 0.18), 0])
            self.play(FadeIn(v, shift=LEFT * 0.08), FadeIn(c), run_time=0.55)

        closer(self, "the sixth number is the scarce one")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B04 — WHERE THEY ARE   plate: sky.png
# ═════════════════════════════════════════════════════════════════════════════
class B04_WhereTheyAre(Paced):
    BEAT, RT, HOLD = "B04", 1.550, 0.323

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "Two populations. One sky.",
               cite="Synthetic populations; the satellite is built as a RADIAL "
                    "merger after Belokurov et al. 2018. See FACTCHECK F3.")

        pw = P(6.60, 3.40)
        ph = _plate_h("sky.png", pw)
        px, py = P(PLATE_X, 0.0), P(0.30, 1.62)
        plate = _plate("sky.png", pw, [px, py, 0])
        # BOTH POPULATIONS FADE UP TOGETHER. Revealing the satellite second
        # would tell the viewer which dots to look at -- and the entire point
        # of the beat is that nothing on this plate tells you that.
        self.play(FadeIn(plate), run_time=0.8)

        col_x = P(RCOL_X, 0.0)
        col_w = P(RCOL_W, 3.44)

        r1 = _legend_row("the smooth halo", [col_x, P(1.45, 0.35), 0],
                         col_w, INK, size=P(21, 18))
        self.play(FadeIn(r1), run_time=0.5)
        r2 = _legend_row("one swallowed galaxy", [col_x, P(0.90, -0.10), 0],
                         col_w, ACC, size=P(21, 18))
        self.play(FadeIn(r2), run_time=0.5)

        big = _fit(_t("86%", size=P(54, 42), color=ACCT, weight="BOLD"),
                   col_w * 0.60)
        big.move_to([col_x, P(-0.10, -0.85), 0])
        sub = _fit(_t("of sky cells - a shell, not a patch",
                      size=P(19, 16), color=SOFT), col_w)
        sub.move_to([col_x, P(-0.70, -1.35), 0])
        self.play(FadeIn(big, shift=UP * 0.08), FadeIn(sub), run_time=0.65)

        closer(self, "position tells you nothing")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B05 — WHAT ORBITS REMEMBER   plate: orbit.png
# ═════════════════════════════════════════════════════════════════════════════
class B05_WhatOrbitsRemember(Paced):
    BEAT, RT, HOLD = "B05", 1.550, 0.653

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What the orbit remembers.",
               cite="Energy and angular momentum are exactly conserved in any "
                    "spherically symmetric potential.")

        pw = P(6.80, 3.40)
        ph = _plate_h("orbit.png", pw)
        px, py = 0.0, P(0.62, 1.70)
        plate = _plate("orbit.png", pw, [px, py, 0])
        self.play(FadeIn(plate), run_time=0.7)

        lx = px - ORBIT_DX * pw
        rx = px + ORBIT_DX * pw
        # 2.90, NOT 3.20. The two labels sit side by side under their own
        # halves of the plate at x = -1.70 and +1.70; at 3.20 wide they close
        # to 0.16 units and read as one run-on line. 2.90 leaves 0.50.
        lab_w = P(2.90, 3.30)

        l1 = _fit(_t("ONE STAR, ten billion years of positions",
                     size=P(20, 17), color=INK), lab_w)
        l1.move_to([P(lx, 0.0), P(-1.30, 0.50), 0])
        self.play(FadeIn(l1), run_time=0.5)

        r1 = _fit(_t("the SAME star's energy and angular momentum",
                     size=P(20, 17), color=INK), lab_w)
        r1.move_to([P(rx, 0.0), P(-1.30, -0.20), 0])
        self.play(FadeIn(r1), run_time=0.5)

        r2 = _fit(_t("one point, and it never moves",
                     size=P(20, 17), color=ACCT, weight="BOLD"), lab_w)
        r2.move_to([P(rx, 0.0), P(-1.68, -0.60), 0])
        self.play(FadeIn(r2, shift=UP * 0.06), run_time=0.5)

        closer(self, "forgets where. remembers what.")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B06 — THE CLUMP   plate: iom.png        THE PAYOFF
# ═════════════════════════════════════════════════════════════════════════════
class B06_TheClump(Paced):
    BEAT, RT, HOLD = "B06", 1.550, 0.401

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "The same stars. New axes.",
               cite="Drawn from the SAME populations, same seeds, same run as "
                    "the previous beat. Only the axes differ.")

        pw = P(5.00, 3.00)
        ph = _plate_h("iom.png", pw)
        px, py = P(PLATE_X, 0.0), P(0.40, 1.50)
        plate = _plate("iom.png", pw, [px, py, 0])
        self.play(FadeIn(plate), run_time=0.7)

        col_x = P(RCOL_X, 0.0)
        col_w = P(RCOL_W, 3.44)

        xl = _fit(_t("x: angular momentum, Lz", size=P(20, 17), color=SOFT),
                  col_w)
        xl.move_to([col_x, P(1.70, 0.15), 0])
        self.play(FadeIn(xl), run_time=0.45)

        yl = _fit(_t("y: orbital energy", size=P(20, 17), color=SOFT), col_w)
        yl.move_to([col_x, P(1.25, -0.25), 0])
        self.play(FadeIn(yl), run_time=0.45)

        ring = Circle(radius=IOM_RING_R * pw, color=ACC, stroke_width=4.0,
                      fill_opacity=0.0)
        ring.move_to([px + IOM_RING_DX * pw, py + IOM_RING_DY * ph, 0])
        self.play(Create(ring), run_time=0.6)

        big = _fit(_t("the SAME stars", size=P(32, 26), color=ACCT,
                      weight="BOLD"), col_w * 0.96)
        big.move_to([col_x, P(0.25, -0.95), 0])
        sub = _fit(_t("as the previous beat", size=P(19, 16), color=SOFT),
                   col_w)
        sub.move_to([col_x, P(-0.25, -1.40), 0])
        self.play(FadeIn(big, shift=UP * 0.08), FadeIn(sub), run_time=0.6)

        closer(self, "one galaxy, one orbit, one knot")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B07 — TWO SPACES   no plate: the bars must GROW      THE LOAD-BEARING BEAT
# ═════════════════════════════════════════════════════════════════════════════
class B07_TwoSpaces(Paced):
    BEAT, RT, HOLD = "B07", 1.550, 0.369

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "One algorithm. Two spaces.",
               cite="Single linkage, ONE distance cut, the same stars. "
                    "Asserted in gen_gaia.py (C4, C5).")

        bar_l = P(-1.90, -1.58)
        bar_w = P(5.40, 2.13)
        bar_h = P(0.44, 0.34)
        cap_x = P(-4.30, 0.0)
        cap_w = P(3.30, 3.44)

        ys = (P(1.60, 1.20), P(1.00, 0.70), P(-0.65, -0.90), P(-1.25, -1.40))
        vals = (IOM_COMP, IOM_PUR, POS_COMP, POS_PUR)
        tracks = [_track(bar_l, y, bar_w, bar_h) for y in ys]
        bars = [_bar(bar_l, y, bar_w * v, bar_h) for y, v in zip(ys, vals)]
        self.play(*[Create(t) for t in tracks], run_time=0.6)

        g1 = _fit(_t(P("ENERGY +\nANGULAR MOMENTUM", "ENERGY + ANG. MOMENTUM"),
                     size=P(23, 19), color=ACCT, weight="BOLD"), cap_w)
        g1.move_to([cap_x, P(1.30, 1.72), 0])
        self.play(FadeIn(g1, shift=LEFT * 0.06), run_time=0.5)

        # EVERY VALUE SITS PAST THE END OF THE TRACK, AT A FIXED X -- not past
        # the end of its OWN bar. Anchoring to the bar put the label inside
        # the track outline for any bar shorter than ~95%, and GATE B caught
        # "90% pure" sitting on the track rectangle at x 4.13..5.17 with the
        # track running to 4.60. The row alignment already ties each number to
        # its bar; the x does not have to. Portrait shortens the text to the
        # bare figure: at 2.13 units of track there is no room for a word.
        v1 = self._val(P("99% complete", "99%"), ys[0])
        v2 = self._val(P("90% pure", "90%"), ys[1])
        self.play(GrowFromEdge(bars[0], LEFT), GrowFromEdge(bars[1], LEFT),
                  FadeIn(v1), FadeIn(v2), run_time=0.85)

        g2 = _fit(_t("POSITION", size=P(23, 19), weight="BOLD"), cap_w)
        g2.move_to([cap_x, P(-0.95, -0.20), 0])
        self.play(FadeIn(g2, shift=LEFT * 0.06), run_time=0.5)

        v3 = self._val(P("33% complete", "33%"), ys[2])
        v4 = self._val(P("28% pure", "28%"), ys[3])
        self.play(GrowFromEdge(bars[2], LEFT), GrowFromEdge(bars[3], LEFT),
                  FadeIn(v3), FadeIn(v4), run_time=0.85)

        note = _fit(_t("the same algorithm, the same cut, the same stars",
                       size=P(20, 16), color=SOFT), P(7.60, 3.44))
        note.move_to([P(1.20, 0.0), P(-1.78, -1.85), 0])
        self.play(FadeIn(note), run_time=0.5)

        closer(self, "the axes did all of that")
        self.hold_to_beat()

    @staticmethod
    def _val(text, y):
        """A value label in the column just right of the track.

        Positioned from a CONSTANT, never from the label's own measured width
        -- GATE A's stub gives Text no width, so anything derived from it
        lands off-frame under the pre-flight.
        """
        m = _t(text, size=P(21, 17), color=INK, weight="BOLD")
        _fit(m, P(2.10, 0.70))
        m.move_to([P(4.85, 1.15), y, 0])
        return m


# ═════════════════════════════════════════════════════════════════════════════
#  B08 — THE REAL HALO   plate: linkage.png
# ═════════════════════════════════════════════════════════════════════════════
class B08_TheRealHalo(Paced):
    BEAT, RT, HOLD = "B08", 1.550, 0.201

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "On the real halo.",
               cite="Lovdal et al. 2022, A&A 665, A57 (Gaia EDR3). "
                    "Gaia-Enceladus: Helmi et al. 2018, Nature 563.")

        # Wider than the other plated beats because linkage.png is short:
        # 7.0 x 2.61 keeps the figure band filled and still clears the
        # right-hand column (2.52..5.96) by 0.32.
        pw = P(7.00, 3.40)
        ph = _plate_h("linkage.png", pw)
        px, py = P(PLATE_X, 0.0), P(0.50, 1.90)
        plate = _plate("linkage.png", pw, [px, py, 0])
        self.play(FadeIn(plate), run_time=0.7)

        cut = _fit(_t("the cut: keep only groups above 3 sigma",
                      size=P(20, 17), color=SOFT), pw * 0.98)
        cut.move_to([px, py - ph / 2.0 - P(0.30, 0.26), 0])
        self.play(FadeIn(cut), run_time=0.5)

        col_x = P(RCOL_X, 0.0)
        col_w = P(RCOL_W, 3.44)

        # MEASURED, NOT GUESSED. Rendered EB Garamond runs about 0.0093 Manim
        # units of height per font_size point, so "67" at 66 pt is 0.62 units
        # tall -- not the ~0.4 a quick glance assumes. At y = 1.45 with the
        # caption at 0.95 the two boxes closed to 0.09 units, which reads as
        # contact at 4K. GATE B passed it; the rendered frame did not.
        big = _fit(_t("67", size=P(66, 48), color=ACCT, weight="BOLD"),
                   col_w * 0.52)
        big.move_to([col_x, P(1.55, 0.45), 0])
        cap = _fit(_t("significant groups", size=P(21, 18), color=SOFT),
                   col_w)
        cap.move_to([col_x, P(0.90, -0.12), 0])
        self.play(FadeIn(big, shift=DOWN * 0.08), FadeIn(cap), run_time=0.65)

        share = _fit(_t("~12% of the halo sample", size=P(21, 18), color=INK),
                     col_w)
        share.move_to([col_x, P(0.25, -0.55), 0])
        self.play(FadeIn(share), run_time=0.45)

        # NOT "Gaia-Enceladus, ~10 Gyr ago" in portrait. The subline below
        # already says "about 10 billion years ago", so the portrait variant
        # printed the same fact twice, one line apart. Every gate passed it --
        # it is a content duplication, not a geometry error - and it was
        # visible the moment a rendered portrait frame was opened.
        nm = _fit(_t("Gaia-Enceladus", size=P(25, 20), weight="BOLD"), col_w)
        nm.move_to([col_x, P(-0.70, -1.15), 0])
        sb = _fit(_t("about 10 billion years ago", size=P(19, 16), color=SOFT),
                  col_w)
        sb.move_to([P(col_x, 0.0), P(-1.15, -1.55), 0])
        self.play(FadeIn(nm, shift=UP * 0.06), FadeIn(sb), run_time=0.6)

        closer(self, "a galaxy, named from its orbits")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B09 — THE CATCH   the attack on this episode's own claim
# ═════════════════════════════════════════════════════════════════════════════
class B09_TheCatch(Paced):
    BEAT, RT, HOLD = "B09", 1.550, 0.326

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "A clump is not a history.",
               cite="Hercules stream: bar resonances (Dehnen 2000; "
                    "Perez-Villegas et al. 2017; Asano et al. 2020). Contested.")

        cw, ch = P(10.40, 3.44), P(3.30, 4.10)
        cy = P(0.35, 0.30)
        card = _card(cw, ch, [0, cy, 0])
        head = _fit(_t("A SIGNIFICANT CLUMP", size=P(28, 22), weight="BOLD"),
                    cw - 0.80)
        head.move_to([0, cy + ch * 0.33, 0])
        self.play(Create(card), FadeIn(head), run_time=0.7)

        r1 = _fit(_t("a galaxy we swallowed", size=P(26, 21), color=INK),
                  cw - 0.90)
        r1.move_to([0, cy + ch * 0.06, 0])
        self.play(FadeIn(r1), run_time=0.5)

        r2 = _fit(_t("or a resonance with our own bar", size=P(26, 21),
                     color=INK), cw - 0.90)
        r2.move_to([0, cy - ch * 0.16, 0])
        self.play(FadeIn(r2, shift=DOWN * 0.06), run_time=0.55)

        her = _fit(_t("the Hercules stream", size=P(24, 19), color=ACCT,
                      weight="BOLD"), cw - 1.10)
        her.move_to([0, cy - ch * 0.36, 0])
        self.play(FadeIn(her), run_time=0.5)

        closer(self, "the clump is real. the history is not.")
        self.hold_to_beat()


# ═════════════════════════════════════════════════════════════════════════════
#  B10 — THE TELL
# ═════════════════════════════════════════════════════════════════════════════
class B10_TheTell(Paced):
    BEAT, RT, HOLD = "B10", 1.550, 0.125

    def construct(self):
        self.camera.background_color = BG
        chrome(self, "What it cannot tell you.")

        w = P(10.60, 3.44)
        l1 = _fit(_t("IT FINDS GROUPS IN WHATEVER SPACE YOU GIVE IT",
                     size=P(30, 22), weight="BOLD"), w)
        l1.move_to([0, P(1.60, 1.90), 0])
        self.play(FadeIn(l1, shift=DOWN * 0.08), run_time=0.7)

        ra = _fit(_t("and tells you the space was right", size=P(26, 20),
                     color=INK), w * 0.88)
        ra.move_to([0, P(0.70, 0.80), 0])
        self.play(FadeIn(ra), run_time=0.5)
        self.play(Create(_strike(ra)), run_time=0.4)

        rb = _fit(_t("and tells you the group is a history", size=P(26, 20),
                     color=INK), w * 0.88)
        rb.move_to([0, P(0.00, 0.00), 0])
        self.play(FadeIn(rb), run_time=0.5)
        self.play(Create(_strike(rb)), run_time=0.4)

        acc = _fit(_t("both of those are yours", size=P(34, 26), color=ACCT,
                      weight="BOLD"), w * 0.80)
        acc.move_to([0, P(-0.95, -1.10), 0])
        self.play(FadeIn(acc, shift=UP * 0.10), run_time=0.65)

        closer(self, "choose the axes. then try to break them.")
        self.hold_to_beat()
