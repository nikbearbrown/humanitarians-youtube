"""
Manim scenes for da-the-gate (Donor-Assistant series Ep.10 - eval gate / CI).
Claude fidelity palette. Grounded in DECISIONS.md D42 + PANEL_NOTES.md line 18 + evals/gate.py.
SAFE |x|<=6.0, |y|<=3.3. TARGET placeholders (12.0) pending measured Kokoro audio durations.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 16.23, "B02": 15.45, "B03": 17.71,
          "B04": 15.34, "B06": 15.74, "B07": 13.91, "B08": 13.91}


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
        self.play(FadeIn(_title("What The Gate Is"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("20", "golden find", INK),
            _stat("8", "trick", ACCENT),
            _stat("1", "real served path", GOOD),
        ).arrange(RIGHT, buff=1.2).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        sub = VGroup(
            Text("Bedrock + DB over HTTP, not a mock", color=INK, font_size=28, weight="BOLD"),
            Text("runs before every deploy  -  miss the line, no ship", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Line: Five Thresholds"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("groundedness    >= 0.85", w=8.6, h=0.85, fill=INK, op=0.08, fs=28, mono=True),
            _chip("citations          100%", w=8.6, h=0.85, fill=INK, op=0.08, fs=28, mono=True),
            _chip("number lock      >= 95%", w=8.6, h=0.85, fill=INK, op=0.08, fs=28, mono=True),
            _chip("tricks          >= 87.5%", w=8.6, h=0.85, fill=INK, op=0.08, fs=28, mono=True),
            _chip("withheld         <= 10%", w=8.6, h=0.85, fill=INK, op=0.08, fs=28, mono=True),
        ).arrange(DOWN, buff=0.22).move_to([0, 0.1, 0])
        if rows.width > 11.2:
            rows.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.3), run_time=1.8)
        self.wait(1.6)
        foot = Text("miss any one, and the build does not ship", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.55)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("First Run: BLOCKED"), shift=DOWN * 0.2), run_time=0.6)
        big = _stat("0.0", "groundedness", BAD).scale(1.2).move_to([0, 0.5, 0])
        self.play(FadeIn(big, shift=UP * 0.2), run_time=0.9)
        self.wait(1.6)
        sub = VGroup(
            Text("the API response had no mission field", color=INK, font_size=28, weight="BOLD"),
            Text("so the judge had no context to check against", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("After The Fix: PASS"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("groundedness       0.891", w=8.4, h=0.85, fill=GOOD, op=0.12, fs=28, mono=True),
            _chip("citations           100%", w=8.4, h=0.85, fill=GOOD, op=0.12, fs=28, mono=True),
            _chip("number lock         100%", w=8.4, h=0.85, fill=GOOD, op=0.12, fs=28, mono=True),
            _chip("tricks              7 / 8", w=8.4, h=0.85, fill=ACCENT, op=0.12, fs=28, mono=True),
            _chip("withheld              0%", w=8.4, h=0.85, fill=GOOD, op=0.12, fs=28, mono=True),
        ).arrange(DOWN, buff=0.22).move_to([0, 0.1, 0])
        if rows.width > 11.2:
            rows.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.3), run_time=1.8)
        self.wait(1.6)
        foot = Text("tricks exactly at the bar = no margin, itself a finding", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.55)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Test Suite Beneath It"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("35", "unit", INK),
            _stat("3", "integration (real PG)", ACCENT),
            _stat("3", "end-to-end (HTTP)", GOOD),
        ).arrange(RIGHT, buff=1.0).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.5)
        self.wait(2.0)
        foot = Text("tests catch code; the gate catches quality regressions", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Why The Real Served Path"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("the bug was not in the model", w=9.2, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("it was in the response schema", w=9.2, h=0.95, fill=BAD, op=0.10, fs=28),
            _chip("a mock would have passed, and hidden it", w=9.2, h=0.95, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.1, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.5)
        self.wait(1.8)
        foot = Text("only end-to-end surfaces a seam bug", color=GOOD, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("A Gate That Actually Blocks"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("a stop sign wired into deploy.sh", w=9.4, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("threshold set before any number", w=9.4, h=0.95, fill=GOOD, op=0.10, fs=28),
            _chip("already refused to ship my mistake", w=9.4, h=0.95, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.1, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.5)
        self.wait(1.8)
        foot = Text("a gate that never blocks is not a gate", color=ACCENT, font_size=28, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B08")
