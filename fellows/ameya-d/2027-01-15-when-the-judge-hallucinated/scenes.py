"""
Manim scenes for da-judge-hallucinated (Donor-Assistant series Ep.12 - observability / online evals, SEASON FINALE).
Claude fidelity palette. Grounded in DECISIONS.md D45 + D46 + PANEL_NOTES.md.
SAFE |x|<=6.0, |y|<=3.3. TARGET placeholders (12.0) pending measured Kokoro audio durations.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 18.13, "B02": 15.59, "B03": 17.51,
          "B04": 16.60, "B06": 20.25, "B07": 17.39, "B08": 17.60}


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
        self.play(FadeIn(_title("One Trace Per Live Request"), shift=DOWN * 0.2), run_time=0.6)
        stages = ["guard", "parse", "embed", "search", "fetch", "generate"]
        chips = VGroup(*[_chip(s, w=2.9, h=0.8, fill=INK, op=0.08, fs=24) for s in stages])
        chips.arrange_in_grid(rows=2, cols=3, buff=0.3).move_to([0, 0.3, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in chips], lag_ratio=0.25), run_time=1.8)
        self.wait(1.6)
        sub = VGroup(
            Text("JSON log line to CloudWatch + a Langfuse span per stage", color=INK, font_size=26, weight="BOLD"),
            Text("live checks attach as scores: which stage failed, on which question", color=MUTE, font_size=22),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Same Judge, Online And Offline"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _chip("deploy gate", w=4.2, h=1.0, fill=GOOD, op=0.12, fs=28),
            Text("=", color=MUTE, font_size=48, weight="BOLD"),
            _chip("online review", w=4.2, h=1.0, fill=ACCENT, op=0.12, fs=28),
        ).arrange(RIGHT, buff=0.5).move_to([0, 0.5, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in row], lag_ratio=0.3), run_time=1.3)
        self.wait(1.6)
        sub = VGroup(
            Text("same Llama judge, same prompt", color=INK, font_size=28, weight="BOLD"),
            Text("so an online number means what an offline number means", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Twist"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("4", "low answers flagged", MUTE),
            _stat("3 of 4", "were JUDGE errors", BAD),
        ).arrange(RIGHT, buff=1.4).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.4)
        self.wait(1.8)
        sub = VGroup(
            Text("the judge invented 'there is an alert for this org'", color=INK, font_size=26, weight="BOLD"),
            Text("the context said 'alert: none'  -  it marked its own claim ungrounded", color=MUTE, font_size=22),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Fix The Judge, Not The Model"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("prompt v2: claims only from the answer", w=9.6, h=0.95, fill=GOOD, op=0.10, fs=27),
            _chip("drop 'alert: none' from the judge's context", w=9.6, h=0.95, fill=GOOD, op=0.10, fs=27),
            _chip("generator left untouched", w=9.6, h=0.95, fill=INK, op=0.08, fs=27),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.1, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(1.8)
        foot = Text("a new judge model would make the same mistake on the same input", color=ACCENT, font_size=24, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Only The Judge Changed"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("19 gate answers    0.879 -> 0.903", w=9.0, h=0.9, fill=GOOD, op=0.12, fs=28, mono=True),
            _chip("invented alerts        4 -> 0", w=9.0, h=0.9, fill=GOOD, op=0.12, fs=28, mono=True),
            _chip("production mean   0.920 -> 0.959", w=9.0, h=0.9, fill=ACCENT, op=0.12, fs=28, mono=True),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.2, 0])
        if rows.width > 11.2:
            rows.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.6)
        self.wait(1.6)
        foot = Text("nothing about the model moved", color=ACCENT, font_size=28, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("What Survived Is Real"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("\"can reach rural areas\"", w=9.2, h=0.9, fill=BAD, op=0.08, fs=28),
            _chip("\"likely uses mobile distribution\"", w=9.2, h=0.9, fill=BAD, op=0.08, fs=28),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.4, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.4)
        self.wait(1.6)
        sub = VGroup(
            Text("real generator stretching, words the mission lacks", color=INK, font_size=26, weight="BOLD"),
            Text("the fixed judge now points at the real problem", color=ACCENT, font_size=24, weight="BOLD"),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("One Judge, Both Sides"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("Langfuse Cloud: per-stage traces Lambda can reach", w=9.8, h=0.9, fill=GOOD, op=0.10, fs=25),
            _chip("over LangSmith / MLflow tracing / DeepEval", w=9.8, h=0.9, fill=INK, op=0.08, fs=25),
            _chip("same judge runs the gate and the review", w=9.8, h=0.9, fill=ACCENT, op=0.12, fs=25),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.1, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(1.6)
        foot = Text("when a score looks wrong, check the ruler first", color=ACCENT, font_size=27, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B08")
