"""
Manim scenes for da-it-flipped (Donor-Assistant series Ep.4 - query parsing + rewrite).
Claude fidelity palette. Grounded in DECISIONS.md D27/D34/D47.
SAFE |x|<=6.0, |y|<=3.3. TARGET placeholders (12.0); the render step overwrites from measured Kokoro audio.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 18.39, "B02": 13.59, "B03": 17.05,
          "B04": 13.99, "B06": 18.05, "B07": 16.32, "B08": 17.17}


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
        self.play(FadeIn(_title("Strip the Words Already Filtered"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("'highly rated food banks\nin Massachusetts'", w=5.0, h=1.4, fill=INK, op=0.08, fs=24),
            Text("->", color=MUTE, font_size=44, weight="BOLD"),
            _chip("search text:\n'food banks'", w=4.2, h=1.4, fill=GOOD, op=0.12, fs=26),
        ).arrange(RIGHT, buff=0.5).move_to([0, 0.4, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.35), run_time=1.5)
        self.wait(2.0)
        foot = Text("state + stars are filters, not search words", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The First Measurement: A Loss"), shift=DOWN * 0.2), run_time=0.6)
        big = _stat("rewrite lost", "by the book, the score dropped", BAD).move_to([0, 0.6, 0])
        self.play(FadeIn(big, shift=UP * 0.2), run_time=0.9)
        self.wait(1.8)
        chips = VGroup(
            _chip("don't ship on a feeling", w=8.6, h=0.9, fill=INK, op=0.08, fs=28),
            _chip("don't kill it on one number", w=8.6, h=0.9, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.28).to_edge(DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in chips], lag_ratio=0.4), run_time=1.0)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Real Bug: Pooling Bias"), shift=DOWN * 0.2), run_time=0.6)
        big = _stat("28.7%", "of the rewrite's top 5 was unjudged", BAD).move_to([0, 0.6, 0])
        self.play(FadeIn(big, shift=UP * 0.2), run_time=0.9)
        self.wait(2.0)
        foot = Text("the key came from the old system - new finds scored as wrong", color=ACCENT, font_size=25, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Extend the Key, Re-Score"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("judge the rewrite's new top results", w=9.0, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("same judge, same rubric", w=9.0, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("re-score both arms on the fuller key", w=9.0, h=0.95, fill=GOOD, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.3, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.4)
        self.wait(1.8)
        foot = Text("the conclusion flipped: loss -> win", color=ACCENT, font_size=28, weight="BOLD").to_edge(DOWN, buff=0.55)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Real Gains, Honestly Measured"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("+0.029", "Titan mission\nCI [0.003, 0.056]", GOOD),
            _stat("+0.065", "Cohere mission\nCI [0.034, 0.097]", GOOD),
        ).arrange(RIGHT, buff=1.4).move_to([0, 0.45, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.3)
        self.wait(2.0)
        foot = Text("filtered questions: up to +0.10 nDCG@5", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Parser: Nova Micro"), shift=DOWN * 0.2), run_time=0.6)
        chip = _chip("{ state, city, min_stars, quality_words,\n  search_text, in_scope }", w=9.6, h=1.5, fill=INK, op=0.08, fs=26, mono=True).move_to([0, 0.6, 0])
        if chip.width > 11.2:
            chip.scale_to_fit_width(11.2)
        self.play(FadeIn(chip, shift=UP * 0.2), run_time=0.9)
        self.wait(1.8)
        big = _stat("95.2%", "exact match to the true filters", GOOD).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(big, shift=UP * 0.1), run_time=0.8)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Nearly Free, Retrieval Unchanged"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("$0.000037", "per question", INK),
            _stat("~460 ms", "p50 latency", INK),
            _stat("-0.002", "vs perfect filters (tie)", GOOD),
        ).arrange(RIGHT, buff=0.9).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.35), run_time=1.5)
        self.wait(2.0)
        foot = Text("the parser costs retrieval essentially nothing", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B08")
