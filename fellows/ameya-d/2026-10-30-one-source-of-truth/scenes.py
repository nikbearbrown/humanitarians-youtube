"""
Manim scenes for da-one-source-of-truth (Donor-Assistant series Ep.1 - ingestion).
Claude fidelity palette. Grounded in DECISIONS.md D1/D4/D8 + reports/step0_profile.md.
SAFE |x|<=6.0, |y|<=3.3. TARGET filled from measured Kokoro audio durations.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01_Decision": 23.10, "B02_WhatCameIn": 18.28, "B03_CheckOut": 18.90,
          "B04_Lookalikes": 19.35, "B06_WhyRefuse": 18.79, "B07_Provenance": 17.24, "B08_Split": 17.07}


def _bg(s): s.camera.background_color = BG


def _fill(s, key, tail=1.0):
    try:
        elapsed = s.renderer.time
    except Exception:
        elapsed = 0.0
    s.wait(max(tail, TARGET.get(key, 0.0) - elapsed))


def _title(txt, size=46):
    return Text(txt, color=INK, font_size=size, weight="BOLD").to_edge(UP, buff=0.5)


def _chip(label, w=2.5, h=1.05, fill=INK, op=0.10, fs=30, tcol=INK, mono=False):
    box = RoundedRectangle(width=w, height=h, corner_radius=0.14, fill_color=fill,
                           fill_opacity=op, stroke_color=fill, stroke_width=3)
    t = Text(label, color=tcol, font_size=fs, weight="BOLD",
             font=("monospace" if mono else "sans-serif")).move_to(box.get_center())
    return VGroup(box, t)


def _stat(num, lab, col=INK):
    n = Text(num, color=col, font_size=64, weight="BOLD")
    l = Text(lab, color=MUTE, font_size=24, weight="BOLD")
    return VGroup(n, l).arrange(DOWN, buff=0.18)


class B01_Decision(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The First Decision: The Source"), shift=DOWN * 0.2), run_time=0.6)
        chosen = VGroup(
            Text("CHOSEN", color=GOOD, font_size=28, weight="BOLD"),
            _chip("Charity Navigator Data API", w=6.2, h=1.1, fill=GOOD, op=0.12, fs=30),
            Text("the single source of truth", color=INK, font_size=24),
        ).arrange(DOWN, buff=0.28).move_to([-3.2, 0.1, 0])
        rejected = VGroup(
            Text("REJECTED", color=BAD, font_size=28, weight="BOLD"),
            _chip("IRS BMF", w=4.2, h=0.8, fill=BAD, op=0.08, fs=26),
            _chip("IRS 990 XML", w=4.2, h=0.8, fill=BAD, op=0.08, fs=26),
            _chip("ProPublica", w=4.2, h=0.8, fill=BAD, op=0.08, fs=26),
        ).arrange(DOWN, buff=0.22).move_to([3.3, 0.0, 0])
        self.play(FadeIn(chosen, shift=RIGHT * 0.1), run_time=0.7); self.wait(2.2)
        self.play(FadeIn(rejected, shift=LEFT * 0.1), run_time=0.7); self.wait(2.0)
        foot = Text("one source = no conflicting numbers to reconcile", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B01_Decision")


class B02_WhatCameIn(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("What Came In"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("20,253", "organizations", INK),
            _stat("5", "requests", ACCENT),
            _stat("11 / 10,000", "quota used", GOOD),
        ).arrange(RIGHT, buff=1.3).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        sub = VGroup(
            Text("slice: Hunger + Housing and Homelessness, nationwide", color=INK, font_size=28, weight="BOLD"),
            Text("keyed by EIN, never by name  -  raw stored once, fetched_at per field", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B02_WhatCameIn")


class B03_CheckOut(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Does It Check Out?"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("mission present          97.5%", w=8.4, h=0.95, fill=INK, op=0.08, fs=30, mono=True),
            _chip("bad EIN formats              0", w=8.4, h=0.95, fill=GOOD, op=0.10, fs=30, mono=True),
            _chip("duplicate EINs               0", w=8.4, h=0.95, fill=GOOD, op=0.10, fs=30, mono=True),
            _chip("stars vs CN bands        100%", w=8.4, h=0.95, fill=GOOD, op=0.14, fs=30, mono=True),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.1, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.6)
        self.wait(2.0)
        foot = Text("100% consistency is what lets the system trust a number later", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.55)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03_CheckOut")


class B04_Lookalikes(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("One Source Is Not Simple"), shift=DOWN * 0.2), run_time=0.6)

        def stat(num, l1, l2, col):
            n = Text(num, color=col, font_size=58, weight="BOLD")
            a = Text(l1, color=MUTE, font_size=22, weight="BOLD")
            b = Text(l2, color=MUTE, font_size=22, weight="BOLD")
            return VGroup(n, VGroup(a, b).arrange(DOWN, buff=0.1)).arrange(DOWN, buff=0.22)
        row = VGroup(
            stat("958", "names contain", "'Habitat for Humanity'", ACCENT),
            stat("121", "EINs: exact name", "'Habitat ... Int'l'", INK),
            stat("63%", "of slice is", "affordable housing", BAD),
        ).arrange(RIGHT, buff=0.9).move_to([0, 0.35, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.5)
        self.wait(2.2)
        foot = Text("real name collisions + real skew = a harder retrieval test", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04_Lookalikes")


class B06_WhyRefuse(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Why Refusing Is Right"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("built for CN, on CN's own product", w=8.6, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("no reconciliation, fewer failure points", w=8.6, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("answers always match the source", w=8.6, h=0.95, fill=GOOD, op=0.12, fs=28),
            _chip("survives the data trial ending", w=8.6, h=0.95, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        _fill(self, "B06_WhyRefuse")


class B07_Provenance(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Every Record Carries Its Provenance"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("CN API", w=2.6, h=1.1, fill=ACCENT, op=0.12, fs=28),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("raw JSONL\n(never edited)", w=3.0, h=1.1, fill=INK, op=0.08, fs=24),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("clean + index", w=3.0, h=1.1, fill=GOOD, op=0.10, fs=26),
        ).arrange(RIGHT, buff=0.4).move_to([0, 0.5, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.6)
        self.wait(1.8)
        sub = VGroup(
            Text("EIN is the key, never the name", color=INK, font_size=28, weight="BOLD"),
            Text("each field: where it came from + when it was fetched", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B07_Provenance")


class B08_Split(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("One Origin, Two Tables"), shift=DOWN * 0.2), run_time=0.6)

        def panel(x, head, stat, lines, col):
            box = RoundedRectangle(width=5.4, height=3.2, corner_radius=0.16, fill_color=col,
                                   fill_opacity=0.10, stroke_color=col, stroke_width=3).move_to([x, 0.0, 0])
            h = Text(head, color=col, font_size=30, weight="BOLD").move_to([x, 1.15, 0])
            n = Text(stat, color=INK, font_size=46, weight="BOLD").move_to([x, 0.25, 0])
            body = VGroup(*[Text(l, color=MUTE, font_size=22) for l in lines]).arrange(DOWN, buff=0.22).move_to([x, -0.9, 0])
            return VGroup(box, h, n, body)
        left = panel(-3.1, "FACTS TABLE", "20,253", ["all orgs", "exact lookups"], INK)
        right = panel(3.1, "SEARCH INDEX", "19,466", ["usable mission", "search over these"], ACCENT)
        self.play(FadeIn(left, shift=RIGHT * 0.1), run_time=0.7); self.wait(1.6)
        self.play(FadeIn(right, shift=LEFT * 0.1), run_time=0.7); self.wait(1.8)
        foot = Text("0 rows quarantined", color=GOOD, font_size=28, weight="BOLD").to_edge(DOWN, buff=0.6)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B08_Split")
