"""
Manim scenes for da-cheaper-and-safer (Donor-Assistant series Ep.7 - generation).
Claude fidelity palette. Grounded in DECISIONS.md D39/D36/D24 + app/generator.py.
SAFE |x|<=6.0, |y|<=3.3. TARGET filled from measured Kokoro audio durations at build time.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 15.30, "B02": 15.59, "B03": 15.96, "B04": 13.44,
          "B06": 17.39, "B07": 13.65, "B08": 11.90}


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
        self.play(FadeIn(_title("The Served Generator"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("gpt-oss-120b", w=3.4, h=1.1, fill=GOOD, op=0.12, fs=28),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("Amazon Bedrock", w=3.6, h=1.1, fill=INK, op=0.10, fs=26),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("cited JSON answer", w=3.6, h=1.1, fill=ACCENT, op=0.12, fs=24),
        ).arrange(RIGHT, buff=0.35).move_to([0, 0.5, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.6)
        self.wait(1.8)
        sub = Text("every figure is cited back to a charity's CN fields", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Groundedness: The Primary Metric"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("0.919", "gpt-oss-120b", GOOD),
            _stat("0.909", "Nova 2 Lite", MUTE),
            _stat("tie", "CI includes 0", ACCENT),
        ).arrange(RIGHT, buff=1.2).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        foot = Text("on the metric that decides, it is a statistical tie", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Where They Split: Trust"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("citations valid     100%  vs  96.5%", w=9.2, h=0.92, fill=GOOD, op=0.12, fs=28, mono=True),
            _chip("number lock        99.3%  vs  97.2%", w=9.2, h=0.92, fill=GOOD, op=0.12, fs=28, mono=True),
            _chip("tricks passed      97.5%  vs   90%", w=9.2, h=0.92, fill=ACCENT, op=0.12, fs=28, mono=True),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.1, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.5)
        self.wait(2.0)
        foot = Text("gpt-oss first, Nova second: the cheaper model is the careful one", color=ACCENT, font_size=25, weight="BOLD").to_edge(DOWN, buff=0.55)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Harder To Jailbreak"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("9 / 10", "gpt-oss resisted", GOOD),
            _stat("6 / 10", "Nova resisted", BAD),
        ).arrange(RIGHT, buff=2.0).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.3)
        self.wait(1.8)
        sub = VGroup(
            Text("Nova replied APPROVED 3x, leaked part of a rule once", color=INK, font_size=26, weight="BOLD"),
            Text("for a public donor assistant, that gap is the whole ballgame", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Not A Clean Sweep, And That Is Fine"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("answer relevance   0.947  vs  0.952", w=9.2, h=0.92, fill=MUTE, op=0.10, fs=28, mono=True),
            _chip("latency p50        1.2 s  vs  1.1 s", w=9.2, h=0.92, fill=MUTE, op=0.10, fs=28, mono=True),
        ).arrange(DOWN, buff=0.34).move_to([0, 0.2, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.3)
        self.wait(1.8)
        foot = Text("on trust and cost, the two that matter most here, gpt-oss wins", color=ACCENT, font_size=25, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Cost Compounds"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("$0.23", "gpt-oss / 1,000", GOOD),
            _stat("$0.76", "Nova / 1,000", BAD),
        ).arrange(RIGHT, buff=2.0).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.3)
        self.wait(1.8)
        foot = Text("more than a third cheaper per answer, built to run and survive", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Cheaper AND Safer"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("not cheaper despite worse", w=8.6, h=0.95, fill=MUTE, op=0.10, fs=28),
            _chip("cheaper and safer, on a tie in quality", w=8.6, h=0.95, fill=GOOD, op=0.12, fs=26),
            _chip("decided by a measured A/B over 144 questions", w=8.6, h=0.95, fill=ACCENT, op=0.12, fs=24),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        _fill(self, "B08")
