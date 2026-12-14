"""scenes.py — Manim scenes for insider-signals-scoring (16:9).

Palette: cream #FAF9F5, ink #3D3929. INK ONLY — no terracotta text or fills
(GATE T §8.3; carried over from insider-buying-noise / p-value). Explicit font
on every Text: EB Garamond. GHOST is for shapes only, never text. Math is
MathTex. Emphasis is bold weight + an ink box, never colour.

Every on-screen number is a constant below, copied from the committed Mycroft
insider-signals files at commits 9a21a37 / 838dde3 / 78872e5 / 2c52d54
(PRE_REGISTRATION.md Rules 12–13, logs/RUN_LOG.md, status.md,
data/verified/fund_lookup_summary.json) and cross-checked by asserts; see
SOURCES.md for the file each one comes from. No return, price move or
performance number appears anywhere: the Rule 14 backtest has not been run.
Clip lengths match mp3/timings.json within the compiler's ±5% retime window.
"""
from manim import *
import math

BG    = ManimColor("#FAF9F5")   # claude cream
INK   = ManimColor("#3D3929")   # warm ink — all text and fills
SOFT  = ManimColor("#6E6A57")   # secondary text (>= 4.5:1 on cream)
GHOST = ManimColor("#A8A491")   # shapes only

SAFE_W = 12.4                   # usable width inside the 14.22-unit frame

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
    # Lay out at 4x then scale down: Pango kerning at small sizes collapses
    # word spaces; the big layout keeps them. Long lines at 4x wrap, so 2x there.
    m = 4 if len(text) * size < 1100 else 2
    kw = {"font_size": size * m, "color": color or INK, "font": "EB Garamond"}
    if weight:
        kw["weight"] = weight
    t = Text(text, **kw).scale(1 / m)
    if fit and t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


class B01_HesitantWriter(Scene):
    """Beat 2 BLUF, hesitant writer. 'Several insiders buying together' /
    'is a sign the stock will rise.' types in; the second line dims and
    backspaces out; 'is a pattern I can score.' types in its place.
    Ink only. ~5.9s (audio 5.86s, incl. 0.8s lead silence)."""

    def construct(self):
        self.camera.background_color = BG

        line1 = _label("Several insiders buying together", size=64, fit=False)
        wrong = _label("is a sign the stock will rise.", size=64, fit=False)
        right = _label("is a pattern I can score.", size=64, fit=False)
        allw = max(line1.width, wrong.width, right.width)
        k = min(1.0, 11.6 / allw)
        for t in (line1, wrong, right):
            t.scale(k)
        gap = 0.45
        line1.move_to(UP * 0.55)
        wrong.next_to(line1, DOWN, buff=gap, aligned_edge=LEFT)
        right.next_to(line1, DOWN, buff=gap, aligned_edge=LEFT)
        left_x = -allw * k / 2
        for t in (line1, wrong, right):
            t.shift(RIGHT * (left_x - t.get_left()[0]))
        dy = -VGroup(line1, right).get_center()[1]
        for t in (line1, wrong, right):
            t.shift(UP * dy)

        note = _label("Narration: AI voice (Kokoro)", size=36, color=SOFT).move_to(DOWN * 2.7)
        self.add(note)

        self.wait(0.3)
        self.play(AddTextLetterByLetter(line1), run_time=0.6)
        self.play(AddTextLetterByLetter(wrong), run_time=0.6)
        self.wait(0.4)
        self.play(wrong.animate.set_color(SOFT), run_time=0.25)
        self.play(RemoveTextLetterByLetter(wrong), run_time=0.4)
        self.play(AddTextLetterByLetter(right), run_time=0.7)
        self.wait(2.61)


class B02_Eligible(Scene):
    """'Eligible Buys' waterfall: 78,495 verified → earlier filters −15,449 →
    63,046 in scope → fund issuers −12,600 (508 of 4,005 issuers) → 50,446
    eligible, boxed. Footer: the four fund criteria. ~4.9s (audio 4.90s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("Eligible Buys", size=44, weight="BOLD").move_to(UP * 3.0)
        X0, W = -0.3, 4.9
        k = W / VERIFIED
        LX = -0.6                                # right edge of the label column
        NX = 6.2                                 # right edge of the number column

        def row(i, name, lo, hi, number, solid, bold=False):
            y = 1.95 - i * 0.8
            lbl = _label(name, size=34, weight="BOLD" if bold else None, max_w=5.5)
            lbl.move_to([LX - lbl.width / 2, y, 0])
            w = max((hi - lo) * k, 0.04)
            if solid:
                bar = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=INK, fill_opacity=1)
            else:
                bar = Rectangle(width=w, height=0.5, stroke_color=INK, stroke_width=2.5,
                                fill_color=GHOST, fill_opacity=1)
            bar.move_to([X0 + (lo + hi) / 2 * k, y, 0])
            num = _label(number, size=34, weight="BOLD" if bold else None)
            num.move_to([NX - num.width / 2, y, 0])
            return VGroup(lbl, bar, num)

        r0 = row(0, "Verified buys", 0, VERIFIED, f"{VERIFIED:,}", True, bold=True)
        r1 = row(1, "Earlier filters (Rules 1–4, 10)", IN_SCOPE, VERIFIED, f"−{EARLIER:,}", False)
        r2 = row(2, "In scope", 0, IN_SCOPE, f"{IN_SCOPE:,}", True)
        r3 = row(3, "Fund issuers (Rule 12)", ELIGIBLE, IN_SCOPE, f"−{FUND_BUYS:,}", False)
        r4 = row(4, "Eligible buys", 0, ELIGIBLE, f"{ELIGIBLE:,}", True, bold=True)
        box = SurroundingRectangle(r4, color=INK, stroke_width=4, buff=0.14, corner_radius=0.08)
        rule = Line([X0 - 0.05, 2.35, 0], [X0 - 0.05, 1.95 - 4 * 0.8 - 0.35, 0],
                    color=GHOST, stroke_width=2)
        note = _label(f"{FUNDS} of {ISSUERS:,} issuers are funds", size=36, weight="BOLD")
        note.move_to(DOWN * 2.3)
        foot = _label("Fund = name, fund filings, BDC election, or Schedule 12",
                      size=30, color=SOFT).move_to(DOWN * 2.95)

        self.play(Write(title), Create(rule), FadeIn(r0), FadeIn(r1), FadeIn(r2), run_time=0.6)
        self.wait(0.3)
        self.play(FadeIn(r3, shift=DOWN * 0.15), run_time=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.7)
        self.play(FadeIn(r4, shift=DOWN * 0.15), run_time=0.5)
        self.play(Create(box), run_time=0.35)
        self.play(FadeIn(foot), run_time=0.4)
        self.wait(1.15)


class B03_ClusterWindow(Scene):
    """'Cluster Window' (illustration): one company's filing timeline; the
    window d0 → d0 + 30 days opens at the first filing; Insider A and
    Insider B inside it, B marked 'signal date'; Insider C outside.
    ~4.5s (audio 4.46s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("Cluster Window", size=44, weight="BOLD").move_to(UP * 3.0)
        meta = _label("One company's filings, by date · Illustration", size=32, color=SOFT)
        meta.next_to(title, DOWN, buff=0.2)

        Y = -0.2
        DAY = 0.22
        x0 = -5.2
        axis = Arrow([-6.1, Y, 0], [6.1, Y, 0], color=INK, stroke_width=4, buff=0,
                     max_tip_length_to_length_ratio=0.03)
        days_lbl = _label("days", size=30, color=SOFT).next_to(axis.get_end(), DOWN, buff=0.2)
        days_lbl.align_to(axis, RIGHT)

        win = Rectangle(width=30 * DAY, height=1.3, stroke_color=INK, stroke_width=3,
                        fill_color=GHOST, fill_opacity=0.35)
        win.move_to([x0 + 15 * DAY, Y, 0])
        brace = MathTex(r"d_0 \;\rightarrow\; d_0 + 30\ \text{days}", font_size=52, color=INK)
        brace.next_to(win, UP, buff=0.25)

        def dot(day, name, bold=False):
            d = Dot([x0 + day * DAY, Y, 0], radius=0.17, color=INK)
            t = _label(name, size=32, weight="BOLD" if bold else None)
            t.next_to(d, DOWN, buff=0.55)
            return VGroup(d, t)

        a = dot(0, "Insider A")
        b = dot(18, "Insider B", bold=True)
        c = dot(41, "Insider C")
        c[0].set_color(SOFT)
        c_note = _label("outside the window", size=30, color=SOFT).next_to(c[1], DOWN, buff=0.12)
        ring = Circle(radius=0.3, color=INK, stroke_width=4).move_to(b[0])
        sig = _label("2nd insider = signal date", size=34, weight="BOLD")
        sig.next_to(b[1], DOWN, buff=0.18)
        foot = _label("Joint filers count as one insider", size=34).move_to(DOWN * 2.95)

        self.play(Write(title), FadeIn(meta), GrowArrow(axis), FadeIn(days_lbl), run_time=0.5)
        self.play(FadeIn(a, scale=0.8), run_time=0.25)
        self.play(FadeIn(win), Write(brace), run_time=0.55)
        self.play(FadeIn(b, scale=0.8), run_time=0.2)
        self.play(Create(ring), FadeIn(sig), run_time=0.3)
        self.play(FadeIn(c), FadeIn(c_note), FadeIn(foot), run_time=0.25)
        self.wait(2.41)


class B04_Score(Scene):
    """'Score = Σ role weight × size factor'; role column and size column;
    CEO / CFO 3 bold and boxed in ink on 'CEOs and CFOs weigh most';
    worked illustration 3×2 + 2×1 = 8. INK ONLY. ~5.2s (audio 5.23s)."""

    def construct(self):
        self.camera.background_color = BG

        eq = MathTex(r"\text{Score}", r"=", r"\sum_{\text{insiders}}",
                     r"\text{role weight}", r"\times", r"\text{size factor}",
                     font_size=60, color=INK).move_to(UP * 2.95)

        def column(header, rows, cx, bold_first=False):
            h = _label(header, size=38, weight="BOLD")
            h.move_to([cx, 1.55, 0])
            items = VGroup()
            for i, (name, val) in enumerate(rows):
                y = 0.95 - i * 0.5
                bold = bold_first and i == 0
                n = _label(name, size=34, weight="BOLD" if bold else None)
                v = _label(val, size=34, weight="BOLD" if bold else None)
                n.move_to([cx - 2.6, y, 0], aligned_edge=LEFT)
                v.move_to([cx + 2.4, y, 0], aligned_edge=RIGHT)
                items.add(VGroup(n, v))
            under = Line([cx - 2.6, 1.25, 0], [cx + 2.4, 1.25, 0], color=GHOST, stroke_width=2)
            return h, under, items

        rh, ru, roles = column("Role weight", ROLES, -3.3, bold_first=True)
        sh, su, sizes = column("Size factor", SIZES, 3.3)
        box = RoundedRectangle(width=roles[0].width + 0.24, height=roles[0].height + 0.24,
                               corner_radius=0.08, color=INK, stroke_width=4).move_to(roles[0])

        ex = MathTex(r"\underbrace{3 \times 2}_{\text{CEO, \$250k}}", r"+",
                     r"\underbrace{2 \times 1}_{\text{Director, \$50k}}", r"=", r"8",
                     font_size=48, color=INK)
        ex_lbl = _label("Illustration, not a real cluster", size=30, color=SOFT)
        ex_g = VGroup(ex, ex_lbl).arrange(DOWN, buff=0.12).move_to(DOWN * 2.3)

        self.play(Write(eq), run_time=0.6)
        self.play(Create(ru), Create(su),
                  LaggedStart(FadeIn(rh), FadeIn(sh),
                              *[FadeIn(r) for r in roles], *[FadeIn(s) for s in sizes],
                              lag_ratio=0.08), run_time=1.0)
        self.wait(1.0)
        self.play(Create(box), run_time=0.4)
        self.play(FadeIn(ex_g), run_time=0.6)
        self.wait(1.63)


class B05_Threshold(Scene):
    """'The STRONG Bar': rank axis 1 … 4,341 (no score distribution drawn);
    marker at rank ⌈0.9 × 4,341⌉ = 3,907; T_strong = 12 boxed; 'From scores
    only, never returns'; whole-period limitation. ~5.3s (audio 5.26s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("The STRONG Bar", size=44, weight="BOLD").move_to(UP * 3.0)
        cap = _label("All 4,341 clusters, ranked by score", size=32, color=SOFT)
        cap.next_to(title, DOWN, buff=0.2)

        Y = 1.05
        L, R = -5.6, 5.6
        axis = Line([L, Y, 0], [R, Y, 0], color=INK, stroke_width=4)
        t1 = Line([L, Y - 0.15, 0], [L, Y + 0.15, 0], color=INK, stroke_width=4)
        t2 = Line([R, Y - 0.15, 0], [R, Y + 0.15, 0], color=INK, stroke_width=4)
        l1 = _label("rank 1", size=30, color=SOFT).next_to(t1, DOWN, buff=0.15).align_to(t1, LEFT)
        l2 = _label(f"rank {CLUSTERS:,}", size=30, color=SOFT).next_to(t2, DOWN, buff=0.15).align_to(t2, RIGHT)
        mx = L + (R - L) * (RANK - 1) / (CLUSTERS - 1)
        upper = Rectangle(width=R - mx, height=0.36, stroke_width=0, fill_color=GHOST,
                          fill_opacity=0.8).move_to([(mx + R) / 2, Y, 0])
        marker = Line([mx, Y - 0.35, 0], [mx, Y + 0.35, 0], color=INK, stroke_width=7)
        mlbl = _label(f"rank {RANK:,}", size=32, weight="BOLD").next_to(marker, UP, buff=0.12)

        e1 = MathTex(r"\lceil 0.9 \times 4{,}341 \rceil", r"=", r"\lceil 3{,}906.9 \rceil",
                     r"=", r"3{,}907", font_size=56, color=INK).move_to(DOWN * 0.3)
        e2 = MathTex(r"T_{\text{strong}}", r"=", r"\text{score at rank } 3{,}907", r"=", r"12",
                     font_size=56, color=INK).move_to(DOWN * 1.4)
        ring = SurroundingRectangle(e2[4], color=INK, stroke_width=4, buff=0.14, corner_radius=0.08)
        f1 = _label("From scores only, never returns", size=36, weight="BOLD").move_to(DOWN * 2.4)
        f2 = _label("Limitation: the bar uses scores from the whole 2023–2026 period",
                    size=30, color=SOFT).move_to(DOWN * 3.0)

        self.play(Write(title), FadeIn(cap), Create(axis), FadeIn(t1), FadeIn(t2),
                  FadeIn(l1), FadeIn(l2), run_time=0.5)
        self.play(FadeIn(upper), Create(marker), FadeIn(mlbl), Write(e1), run_time=0.8)
        self.wait(0.4)
        self.play(Write(e2), run_time=0.7)
        self.wait(0.5)
        self.play(Create(ring), run_time=0.35)
        self.wait(0.3)
        self.play(FadeIn(f1), FadeIn(f2), run_time=0.4)
        self.wait(1.31)


class B07_Labels(Scene):
    """'4,341 Clusters': one bar of all clusters; STRONG 518 fills solid
    ink, WATCH 3,823 fills ghost; 518 + 3,823 = 4,341; SKIP 23,303 buys
    (46.19% of eligible); STRONG by period 160 · 358. ~5.2s (audio 5.23s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label(f"{CLUSTERS:,} Clusters", size=44, weight="BOLD").move_to(UP * 3.0)
        BW, Y = 12.0, 1.5
        frame = Rectangle(width=BW, height=1.1, color=INK, stroke_width=3).move_to(UP * Y)
        ws = BW * STRONG / CLUSTERS
        s_fill = Rectangle(width=ws, height=1.1, stroke_width=0, fill_color=INK, fill_opacity=1)
        s_fill.move_to(frame.get_left() + RIGHT * ws / 2)
        w_fill = Rectangle(width=BW - ws, height=1.1, stroke_width=0, fill_color=GHOST,
                           fill_opacity=0.8)
        w_fill.move_to(frame.get_right() + LEFT * (BW - ws) / 2)
        s_lbl = _label(f"STRONG {STRONG}", size=46, weight="BOLD")
        s_lbl.next_to(frame, DOWN, buff=0.25).align_to(frame, LEFT)
        w_lbl = _label(f"WATCH {WATCH:,}", size=46)
        w_lbl.next_to(frame, DOWN, buff=0.25).align_to(frame, RIGHT)
        eq = MathTex(r"518 + 3{,}823 = 4{,}341", font_size=64, color=INK).move_to(DOWN * 0.75)
        skip = _label(f"SKIP: {SKIP:,} buys in no cluster (46.19% of eligible)", size=40)
        skip.move_to(DOWN * 1.85)
        per = _label(f"STRONG by period: 2023 Q2–2024 Q2 {STRONG_P1} · 2024 Q3–2026 Q3 {STRONG_P2}",
                     size=34, color=SOFT).move_to(DOWN * 2.8)

        self.play(Write(title), Create(frame), FadeIn(skip), FadeIn(per), run_time=0.6)
        self.wait(1.1)
        self.play(FadeIn(s_fill), FadeIn(s_lbl), run_time=0.6)
        self.wait(0.8)
        self.play(FadeIn(w_fill), FadeIn(w_lbl), run_time=0.6)
        self.play(Write(eq), run_time=0.4)
        self.wait(1.13)


class B11_OutroCard(Scene):
    """Title-restate outro as a Manim card (replaces OutroSeries so the outro
    can carry the in-scene AI-voice disclosure, inside title-safe; same card
    as vertical/B11_OutroCard, which passed final in insider-buying-noise).
    Eyebrow '@HumanitariansAI', the title, ink underline drawing in;
    'Narration: AI voice (Kokoro)' visible for the whole beat. ~4.3s
    (audio 4.30s)."""

    def construct(self):
        self.camera.background_color = BG

        eyebrow = _label("@HumanitariansAI", size=36, color=SOFT, weight="BOLD")
        line = _label("From 50,000 Insider Buys to 518 Strong Signals", size=60, max_w=11.6)
        group = VGroup(eyebrow, line).arrange(DOWN, buff=0.5).move_to(UP * 0.5)
        underline = Line(LEFT * 1.2, RIGHT * 1.2, color=INK, stroke_width=5)
        underline.next_to(line, DOWN, buff=0.45)
        note = _label("Narration: AI voice (Kokoro)", size=36, color=SOFT).move_to(DOWN * 2.7)

        self.add(note)
        self.play(FadeIn(eyebrow, shift=UP * 0.1), run_time=0.5)
        self.wait(0.4)
        self.play(FadeIn(line, shift=UP * 0.1), run_time=0.7)
        self.wait(0.3)
        self.play(Create(underline), run_time=0.6)
        self.wait(1.8)
