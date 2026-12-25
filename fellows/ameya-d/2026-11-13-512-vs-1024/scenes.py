"""
Manim scenes for da-512-vs-1024 (Donor-Assistant series Ep.3 - embedding).
Claude fidelity palette. Grounded in DECISIONS.md D17/D24/D26/D30.
SAFE |x|<=6.0, |y|<=3.3. TARGET placeholders (12.0); the render step overwrites from measured Kokoro audio.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 17.73, "B02": 16.06, "B03": 14.70,
          "B04": 14.70, "B06": 17.86, "B07": 14.27, "B08": 14.12}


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


class B01(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Eight Arms, Same Questions"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("Titan V2  -  256 / 512 / 1024 dims", w=8.8, h=0.95, fill=INK, op=0.08, fs=28, mono=True),
            _chip("Cohere Embed v4  -  1024 dims", w=8.8, h=0.95, fill=INK, op=0.08, fs=28, mono=True),
            _chip("x2 text recipes: mission vs composed", w=8.8, h=0.95, fill=ACCENT, op=0.12, fs=28, mono=True),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.35, 0])
        if rows.width > 11.2:
            rows.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.5)
        self.wait(2.0)
        big = _stat("$0.25", "to build all eight arms", GOOD).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(big, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("512 vs 1024: A Statistical Tie"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("512", "nDCG@5 0.797", GOOD),
            Text("=", color=MUTE, font_size=64, weight="BOLD"),
            _stat("1024", "nDCG@5 0.793", INK),
        ).arrange(RIGHT, buff=1.1).move_to([0, 0.5, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.35), run_time=1.4)
        self.wait(2.0)
        foot = Text("+0.004 nDCG@5, 95% CI [-0.011, 0.019]  -  no measurable difference", color=ACCENT, font_size=25, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("A Tie Goes to the Cheaper Setup"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("47 MB", "index at 512 dims", GOOD),
            Text("vs", color=MUTE, font_size=44, weight="BOLD"),
            _stat("141 MB", "index at 1024 dims", BAD),
        ).arrange(RIGHT, buff=1.0).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.35), run_time=1.4)
        self.wait(2.0)
        foot = Text("same quality, one third the size  ->  512 wins", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Titan vs Cohere: Also a Tie"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("mission text: +0.006, CI [-0.027, 0.039]", w=9.0, h=0.95, fill=INK, op=0.08, fs=27, mono=True),
            _chip("Cohere costs ~6x the embedding price", w=9.0, h=0.95, fill=BAD, op=0.10, fs=28),
            _chip("tie on quality -> buy the cheaper one", w=9.0, h=0.95, fill=GOOD, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.1, 0])
        if rows.width > 11.2:
            rows.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.5)
        self.wait(2.0)
        foot = Text("when quality ties, say the cost reason out loud", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("An Honest Loss: Composed Text"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("-0.09", "name + tags HURT Titan", BAD),
            _stat("name", "only helps exact-name lookups", INK),
        ).arrange(RIGHT, buff=1.3).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.3)
        self.wait(2.0)
        foot = Text("CI [-0.128, -0.054]  ->  mission-only text ships", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("What Ships"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("Amazon Titan Text Embeddings V2", w=9.0, h=0.95, fill=ACCENT, op=0.12, fs=28),
            _chip("512 dimensions", w=9.0, h=0.95, fill=GOOD, op=0.12, fs=28),
            _chip("mission text only", w=9.0, h=0.95, fill=GOOD, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.34).move_to([0, 0.2, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        foot = Text("tied the best on quality, cheapest to run and store", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Number It Earned"), shift=DOWN * 0.2), run_time=0.6)
        big = _stat("0.797", "nDCG@5, Titan mission 512 (test)", GOOD).move_to([0, 0.5, 0])
        self.play(FadeIn(big, shift=UP * 0.2), run_time=0.9)
        self.wait(2.0)
        foot = Text("matches every bigger, pricier arm  -  measure before you upgrade", color=ACCENT, font_size=25, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B08")
