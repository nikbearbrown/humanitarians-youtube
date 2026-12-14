"""scenes.py — portrait (9:16) Manim scenes for insider-signals-scoring/vertical.

Rendered by run.sh at 2160x3840 → frame is 4.5 x 8 units.
Palette: cream #FAF9F5, ink #3D3929. INK ONLY — no terracotta text or fills.
Explicit font on every Text: EB Garamond. GHOST is for shapes only.
Math is MathTex. Every label is >= size 32 (GATE T portrait floor) and all
text sits inside the title-safe box (x within ±1.95, y between -2.85 and 3.4)
— the portrait layout rules that passed final in insider-buying-noise/vertical.
Same numbers as the 16:9 scenes; the DATA block and its asserts are copied
from ../scenes.py (Mycroft insider-signals @ 2c52d54, see ../SOURCES.md).
"""
from manim import *
import math

BG    = ManimColor("#FAF9F5")
INK   = ManimColor("#3D3929")
SOFT  = ManimColor("#6E6A57")   # >= 4.5:1 on cream
GHOST = ManimColor("#A8A491")   # shapes only

# Portrait sync: Manim CE takes pixel dims from -r W,H but leaves frame_width
# at the 16:9 default (14.22).
try:
    _pw, _ph = config.pixel_width, config.pixel_height
    if _pw and _ph and abs(config.frame_width - config.frame_height * _pw / _ph) > 0.01:
        config.frame_width = config.frame_height * (_pw / _ph)
except Exception:
    pass

SAFE_W = 3.9

# ---- DATA (Mycroft insider-signals @ 2c52d54) -------------------------------
# RUN_LOG.md 2026-12-05 "SIGNALS built": funnel (first rule that excludes).
VERIFIED = 78_495
R2, R1, R3, R4, R10 = 699, 3_032, 4_028, 5_630, 2_060
EARLIER = R2 + R1 + R3 + R4 + R10
assert EARLIER == 15_449                       # derived (SOURCES.md)
IN_SCOPE = VERIFIED - EARLIER
assert IN_SCOPE == 63_046                      # Rule 12 counts: "In-scope eligible buys 63,046"
FUND_BUYS = 12_600                             # Rule 12: "12,600 at fund issuers"
ELIGIBLE = IN_SCOPE - FUND_BUYS
assert ELIGIBLE == 50_446                      # RUN_LOG / status.md / Rule 12
# fund_lookup_summary.json
ISSUERS, FUNDS, NOT_FUNDS, UNKNOWN = 4_005, 508, 3_497, 0
assert FUNDS + NOT_FUNDS + UNKNOWN == ISSUERS
# Rule 13 role weights and size factors
ROLES = [("CEO / CFO", "3"), ("Director", "2"), ("Other officer", "1.5"),
         ("10% owner", "1"), ("Other", "0.5")]
SIZES = [("Under $25k", "0"), ("$25k to $100k", "1"), ("$100k to $1M", "2"),
         ("$1M and over", "3")]
# Illustration only (not a real cluster): CEO buys $250k, director $50k.
assert 3 * 2 + 2 * 1 == 8
# RUN_LOG.md SIGNALS / G4: clusters, labels, T_strong, SKIP.
CLUSTERS, STRONG, WATCH, SKIP = 4_341, 518, 3_823, 23_303
assert STRONG + WATCH == CLUSTERS
T_STRONG = 12
RANK = math.ceil(0.9 * CLUSTERS)               # nearest-rank 90th percentile
assert RANK == 3_907                           # derived (SOURCES.md)
assert f"{100 * SKIP / ELIGIBLE:.2f}" == "46.19"
STRONG_P1, STRONG_P2 = 160, 358                # 2023 Q2–2024 Q2 · 2024 Q3–2026 Q3
assert STRONG_P1 + STRONG_P2 == STRONG


def _label(text, size=32, color=None, weight=None, fit=True, max_w=SAFE_W):
    m = 4 if len(text) * size < 1100 else 2      # long lines at 4x wrap in Pango
    kw = {"font_size": size * m, "color": color or INK, "font": "EB Garamond"}
    if weight:
        kw["weight"] = weight
    t = Text(text, **kw).scale(1 / m)
    if fit and t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


def _stack(lines, size, weight=None, color=None, buff=0.14, aligned_edge=None):
    """Several lines at ONE shared scale (so they match)."""
    ts = [_label(l, size=size, weight=weight, color=color, fit=False) for l in lines]
    g = VGroup(*ts).arrange(DOWN, buff=buff, **({"aligned_edge": aligned_edge} if aligned_edge is not None else {}))
    if g.width > SAFE_W:
        g.scale_to_fit_width(SAFE_W)
    return g


class B01_HesitantWriter(Scene):
    """'Several insiders' / 'buying together' / 'is a sign the' / 'stock will
    rise.' types in; the wrong lines dim and backspace out; 'is a pattern' /
    'I can score.' types in. ~5.9s (audio 5.86s, incl. 0.8s lead silence)."""

    def construct(self):
        self.camera.background_color = BG

        size = 44
        head = VGroup(_label("Several insiders", size=size, fit=False),
                      _label("buying together", size=size, fit=False))
        wrong = VGroup(_label("is a sign the", size=size, fit=False),
                       _label("stock will rise.", size=size, fit=False))
        right = VGroup(_label("is a pattern", size=size, fit=False),
                       _label("I can score.", size=size, fit=False))
        allw = max(t.width for t in [*head, *wrong, *right])
        k = min(1.0, 3.7 / allw)
        for t in (*head, *wrong, *right):
            t.scale(k)
        gap = 0.3
        for grp in (head, wrong, right):
            grp.arrange(DOWN, buff=gap, aligned_edge=LEFT)
        head.move_to(UP * 0.9)
        wrong.next_to(head, DOWN, buff=gap, aligned_edge=LEFT)
        right.next_to(head, DOWN, buff=gap, aligned_edge=LEFT)
        left_x = -allw * k / 2
        for t in (head, wrong, right):
            t.shift(RIGHT * (left_x - t.get_left()[0]))
        dy = -VGroup(head, right).get_center()[1]
        for t in (head, wrong, right):
            t.shift(UP * dy)

        note = _stack(["Narration: AI voice", "(Kokoro)"], size=32, color=SOFT, buff=0.08)
        note.move_to(DOWN * 2.8)
        self.add(note)

        self.wait(0.3)
        self.play(AddTextLetterByLetter(head[0]), run_time=0.3)
        self.play(AddTextLetterByLetter(head[1]), run_time=0.3)
        self.play(AddTextLetterByLetter(wrong[0]), run_time=0.3)
        self.play(AddTextLetterByLetter(wrong[1]), run_time=0.3)
        self.wait(0.35)
        self.play(wrong.animate.set_color(SOFT), run_time=0.25)
        self.play(RemoveTextLetterByLetter(wrong[1]), run_time=0.2)
        self.play(RemoveTextLetterByLetter(wrong[0]), run_time=0.2)
        self.play(AddTextLetterByLetter(right[0]), run_time=0.35)
        self.play(AddTextLetterByLetter(right[1]), run_time=0.35)
        self.wait(2.66)


class B02_Eligible(Scene):
    """Portrait waterfall (label above each bar, number right): 78,495 →
    −15,449 → 63,046 → −12,600 → 50,446 boxed; '508 of 4,005 issuers / are
    funds'; fund criteria footer. ~4.9s (audio 4.90s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("Eligible Buys", size=40, weight="BOLD").move_to(UP * 3.05)
        X0, W = -1.8, 2.3
        k = W / VERIFIED
        NX = 1.82

        def row(i, name, lo, hi, number, solid, bold=False):
            y = 2.32 - i * 0.78
            lbl = _label(name, size=32, weight="BOLD" if bold else None)
            lbl.move_to([X0, y + 0.17, 0], aligned_edge=LEFT)
            w = max((hi - lo) * k, 0.04)
            if solid:
                bar = Rectangle(width=w, height=0.22, stroke_width=0, fill_color=INK, fill_opacity=1)
            else:
                bar = Rectangle(width=w, height=0.22, stroke_color=INK, stroke_width=2,
                                fill_color=GHOST, fill_opacity=1)
            bar.move_to([X0 + (lo + hi) / 2 * k, y - 0.2, 0])
            num = _label(number, size=32, weight="BOLD" if bold else None)
            num.move_to([NX, y + 0.17, 0], aligned_edge=RIGHT)
            return VGroup(lbl, bar, num)

        r0 = row(0, "Verified buys", 0, VERIFIED, f"{VERIFIED:,}", True, bold=True)
        r1 = row(1, "Earlier filters", IN_SCOPE, VERIFIED, f"−{EARLIER:,}", False)
        r2 = row(2, "In scope", 0, IN_SCOPE, f"{IN_SCOPE:,}", True)
        r3 = row(3, "Fund issuers", ELIGIBLE, IN_SCOPE, f"−{FUND_BUYS:,}", False)
        r4 = row(4, "Eligible buys", 0, ELIGIBLE, f"{ELIGIBLE:,}", True, bold=True)
        box = SurroundingRectangle(r4, color=INK, stroke_width=4, buff=0.05, corner_radius=0.08)
        note = _stack([f"{FUNDS} of {ISSUERS:,} issuers", "are funds"], size=34, weight="BOLD")
        note.move_to(DOWN * 1.68)
        foot = _stack(["Fund = name, fund filings,", "BDC election, Schedule 12"],
                      size=32, color=SOFT).move_to(DOWN * 2.6)

        self.play(Write(title), FadeIn(r0), FadeIn(r1), FadeIn(r2), run_time=0.6)
        self.wait(0.3)
        self.play(FadeIn(r3, shift=DOWN * 0.1), run_time=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.7)
        self.play(FadeIn(r4, shift=DOWN * 0.1), run_time=0.5)
        self.play(Create(box), run_time=0.35)
        self.play(FadeIn(foot), run_time=0.4)
        self.wait(1.15)


class B03_ClusterWindow(Scene):
    """Portrait cluster window (illustration): time runs down one company's
    filing axis; the 30-day window is a shaded strip from Insider A's filing;
    Insider B inside it = signal date; Insider C outside. ~4.5s (audio 4.46s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("Cluster Window", size=44, weight="BOLD").move_to(UP * 3.02)
        brace = MathTex(r"d_0 \rightarrow d_0 + 30\ \text{days}", font_size=48, color=INK)
        brace.scale_to_fit_width(3.6).move_to(UP * 2.5)

        AX = -1.45
        TOP = 1.85
        DAY = 0.1
        axis = Arrow([AX, 2.1, 0], [AX, -2.75, 0], color=INK, stroke_width=4, buff=0,
                     max_tip_length_to_length_ratio=0.04)
        win = Rectangle(width=0.55, height=30 * DAY, stroke_color=INK, stroke_width=3,
                        fill_color=GHOST, fill_opacity=0.35)
        win.move_to([AX, TOP - 15 * DAY, 0])
        LX = -1.0

        def dot(day):
            return Dot([AX, TOP - day * DAY, 0], radius=0.11, color=INK)

        a = dot(0)
        a_l = _label("Insider A", size=34).move_to([LX, TOP, 0], aligned_edge=LEFT)
        b = dot(18)
        b_l = _stack(["Insider B", "2nd insider =", "signal date"], size=34, weight="BOLD",
                     buff=0.08, aligned_edge=LEFT)
        b_l.move_to([LX, TOP - 18 * DAY - 0.35, 0], aligned_edge=LEFT)
        ring = Circle(radius=0.2, color=INK, stroke_width=4).move_to(b)
        c = dot(41).set_color(SOFT)
        c_l = _stack(["Insider C", "outside window"], size=32, color=SOFT, buff=0.08,
                     aligned_edge=LEFT)
        c_l.move_to([LX, TOP - 41 * DAY - 0.1, 0], aligned_edge=LEFT)
        ill = _label("Illustration", size=32, color=SOFT).move_to([LX, 1.1, 0], aligned_edge=LEFT)
        foot = _stack(["Joint filers", "count once"], size=32, buff=0.08, aligned_edge=LEFT)
        foot.move_to([LX, -1.42, 0], aligned_edge=LEFT)

        self.play(Write(title), GrowArrow(axis), FadeIn(ill), run_time=0.5)
        self.play(FadeIn(a, scale=0.8), FadeIn(a_l), run_time=0.25)
        self.play(FadeIn(win), Write(brace), run_time=0.55)
        self.play(FadeIn(b, scale=0.8), run_time=0.2)
        self.play(Create(ring), FadeIn(b_l), run_time=0.3)
        self.play(FadeIn(c), FadeIn(c_l), FadeIn(foot), run_time=0.25)
        self.wait(2.41)


class B04_Score(Scene):
    """Portrait score: MathTex 'Score = Σ_insiders role weight × size factor'
    on two lines; role table (CEO / CFO 3 bold, ink box); size table, which
    gives way to the worked illustration 3×2 + 2×1 = 8 for the last part of
    the beat. INK ONLY. ~5.2s (audio 5.23s)."""

    def construct(self):
        self.camera.background_color = BG

        eq = VGroup(MathTex(r"\text{Score} = \sum_{\text{insiders}}", font_size=48, color=INK),
                    MathTex(r"\text{role weight} \times \text{size factor}", font_size=48, color=INK))
        eq.arrange(DOWN, buff=0.15).move_to(UP * 2.7)
        if eq.width > SAFE_W:
            eq.scale_to_fit_width(SAFE_W)

        def table(header, rows, y0, bold_first=False):
            h = _label(header, size=36, weight="BOLD").move_to([-1.85, y0, 0], aligned_edge=LEFT)
            items = VGroup()
            for i, (name, val) in enumerate(rows):
                y = y0 - 0.45 - i * 0.42
                bold = bold_first and i == 0
                n = _label(name, size=32, weight="BOLD" if bold else None)
                v = _label(val, size=32, weight="BOLD" if bold else None)
                n.move_to([-1.75, y, 0], aligned_edge=LEFT)
                v.move_to([1.75, y, 0], aligned_edge=RIGHT)
                items.add(VGroup(n, v))
            under = Line([-1.85, y0 - 0.22, 0], [1.85, y0 - 0.22, 0], color=GHOST, stroke_width=2)
            return h, under, items

        rh, ru, roles = table("Role weight", ROLES, 1.75, bold_first=True)
        sh, su, sizes = table("Size factor", SIZES, -0.75)
        box = RoundedRectangle(width=3.7, height=roles[0].height + 0.16,
                               corner_radius=0.06, color=INK, stroke_width=4).move_to([0, roles[0].get_center()[1], 0])

        ex = VGroup(MathTex(r"3 \times 2 + 2 \times 1 = 8", font_size=56, color=INK),
                    _stack(["CEO $250k + director $50k", "Illustration, not a real cluster"],
                           size=32, color=SOFT, buff=0.08))
        ex[0].scale_to_fit_width(3.5)
        ex.arrange(DOWN, buff=0.22).move_to(DOWN * 1.55)

        self.play(Write(eq), run_time=0.6)
        self.play(Create(ru), Create(su),
                  LaggedStart(FadeIn(rh), *[FadeIn(r) for r in roles],
                              FadeIn(sh), *[FadeIn(s) for s in sizes], lag_ratio=0.08),
                  run_time=1.0)
        self.wait(1.0)
        self.play(Create(box), run_time=0.4)
        self.play(FadeOut(sh), FadeOut(su), FadeOut(sizes), run_time=0.3)
        self.play(FadeIn(ex), run_time=0.4)
        self.wait(1.53)


class B05_Threshold(Scene):
    """Portrait STRONG bar: rank axis 1 … 4,341 (no distribution drawn);
    marker at rank 3,907; ⌈0.9 × 4,341⌉ = 3,907; T_strong = 12 boxed;
    scores only; whole-period limitation. ~5.3s (audio 5.26s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("The STRONG Bar", size=44, weight="BOLD").move_to(UP * 3.02)
        cap = _label("4,341 clusters, by score", size=32, color=SOFT).move_to(UP * 2.5)

        Y = 1.5
        L, R = -1.8, 1.8
        axis = Line([L, Y, 0], [R, Y, 0], color=INK, stroke_width=4)
        t1 = Line([L, Y - 0.12, 0], [L, Y + 0.12, 0], color=INK, stroke_width=4)
        t2 = Line([R, Y - 0.12, 0], [R, Y + 0.12, 0], color=INK, stroke_width=4)
        l1 = _label("1", size=32, color=SOFT).next_to(t1, DOWN, buff=0.12)
        l2 = _label(f"{CLUSTERS:,}", size=32, color=SOFT).next_to(t2, DOWN, buff=0.12)
        l2.align_to(t2, RIGHT)
        mx = L + (R - L) * (RANK - 1) / (CLUSTERS - 1)
        upper = Rectangle(width=R - mx, height=0.26, stroke_width=0, fill_color=GHOST,
                          fill_opacity=0.8).move_to([(mx + R) / 2, Y, 0])
        marker = Line([mx, Y - 0.28, 0], [mx, Y + 0.28, 0], color=INK, stroke_width=7)
        mlbl = _label(f"rank {RANK:,}", size=32, weight="BOLD")
        mlbl.move_to([R, Y + 0.5, 0], aligned_edge=RIGHT)

        e1 = VGroup(MathTex(r"\lceil 0.9 \times 4{,}341 \rceil", font_size=40, color=INK),
                    MathTex(r"= \lceil 3{,}906.9 \rceil = 3{,}907", font_size=40, color=INK))
        e1.arrange(DOWN, buff=0.15)
        if e1.width > 3.7:
            e1.scale_to_fit_width(3.7)
        e1.move_to(UP * 0.3)
        e2 = MathTex(r"T_{\text{strong}}", r"=", r"12", font_size=56, color=INK).move_to(DOWN * 0.65)
        ring = SurroundingRectangle(e2[2], color=INK, stroke_width=4, buff=0.12, corner_radius=0.08)
        e2c = _label("score at rank 3,907", size=32, color=SOFT).move_to(DOWN * 1.2)
        f1 = _stack(["From scores only,", "never returns"], size=34, weight="BOLD",
                    buff=0.08).move_to(DOWN * 1.95)
        f2 = _stack(["Limitation: uses the whole", "2023–2026 period"], size=32, color=SOFT,
                    buff=0.08).move_to(DOWN * 2.85)

        self.play(Write(title), FadeIn(cap), Create(axis), FadeIn(t1), FadeIn(t2),
                  FadeIn(l1), FadeIn(l2), run_time=0.5)
        self.play(FadeIn(upper), Create(marker), FadeIn(mlbl), Write(e1), run_time=0.8)
        self.wait(0.4)
        self.play(Write(e2), FadeIn(e2c), run_time=0.7)
        self.wait(0.5)
        self.play(Create(ring), run_time=0.35)
        self.wait(0.3)
        self.play(FadeIn(f1), FadeIn(f2), run_time=0.4)
        self.wait(1.31)


class B07_Labels(Scene):
    """Portrait labels: bar of all 4,341 clusters, STRONG 518 solid ink,
    WATCH 3,823 ghost; 518 + 3,823 = 4,341; SKIP 23,303 buys (46.19%);
    STRONG by period 160 · 358. ~5.2s (audio 5.23s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label(f"{CLUSTERS:,} Clusters", size=44, weight="BOLD").move_to(UP * 3.02)
        BW, Y = 3.8, 2.3
        frame = Rectangle(width=BW, height=0.6, color=INK, stroke_width=3).move_to(UP * Y)
        ws = BW * STRONG / CLUSTERS
        s_fill = Rectangle(width=ws, height=0.6, stroke_width=0, fill_color=INK, fill_opacity=1)
        s_fill.move_to(frame.get_left() + RIGHT * ws / 2)
        w_fill = Rectangle(width=BW - ws, height=0.6, stroke_width=0, fill_color=GHOST,
                           fill_opacity=0.8)
        w_fill.move_to(frame.get_right() + LEFT * (BW - ws) / 2)
        s_lbl = _label(f"STRONG {STRONG}", size=40, weight="BOLD").move_to([-1.9, 1.6, 0], aligned_edge=LEFT)
        w_lbl = _label(f"WATCH {WATCH:,}", size=40).move_to([1.9, 1.05, 0], aligned_edge=RIGHT)
        eq = MathTex(r"518 + 3{,}823 = 4{,}341", font_size=48, color=INK).move_to(UP * 0.3)
        eq.scale_to_fit_width(3.6)
        skip = _stack([f"SKIP: {SKIP:,} buys", "in no cluster", "(46.19% of eligible)"],
                      size=32, buff=0.08).move_to(DOWN * 0.8)
        per = _stack(["STRONG by period:", f"2023 Q2–2024 Q2: {STRONG_P1}", f"2024 Q3–2026 Q3: {STRONG_P2}"],
                     size=32, color=SOFT, buff=0.08).move_to(DOWN * 2.27)

        self.play(Write(title), Create(frame), FadeIn(skip), FadeIn(per), run_time=0.6)
        self.wait(1.1)
        self.play(FadeIn(s_fill), FadeIn(s_lbl), run_time=0.6)
        self.wait(0.8)
        self.play(FadeIn(w_fill), FadeIn(w_lbl), run_time=0.6)
        self.play(Write(eq), run_time=0.4)
        self.wait(1.13)


class B11_OutroCard(Scene):
    """Portrait title card standing in for the landscape OutroSeries (no
    OutroSeries916), as in insider-buying-noise/vertical. Eyebrow
    '@HumanitariansAI', the title on four lines, ink underline drawing in;
    in-scene disclosure 'Narration: AI voice (Kokoro)' for the whole beat,
    inside title-safe. ~4.3s (audio 4.30s)."""

    def construct(self):
        self.camera.background_color = BG

        eyebrow = _label("@HumanitariansAI", size=34, color=SOFT, weight="BOLD")
        line = _stack(["From 50,000", "Insider Buys", "to 518", "Strong Signals"], size=50, buff=0.18)
        group = VGroup(eyebrow, line).arrange(DOWN, buff=0.55).move_to(UP * 0.25)
        underline = Line(LEFT * 0.75, RIGHT * 0.75, color=INK, stroke_width=5)
        underline.next_to(line, DOWN, buff=0.4)
        note = _stack(["Narration: AI voice", "(Kokoro)"], size=32, color=SOFT, buff=0.08)
        note.move_to(DOWN * 2.8)

        self.add(note)
        self.play(FadeIn(eyebrow, shift=UP * 0.1), run_time=0.5)
        self.wait(0.4)
        self.play(FadeIn(line, shift=UP * 0.1), run_time=0.7)
        self.wait(0.3)
        self.play(Create(underline), run_time=0.6)
        self.wait(1.8)
