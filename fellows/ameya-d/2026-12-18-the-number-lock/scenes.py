"""
Manim scenes for da-number-lock (Donor-Assistant series Ep.8 - guardrails).
Claude fidelity palette. Grounded in DECISIONS.md D37/D39/D41 + app/guard.py.
SAFE |x|<=6.0, |y|<=3.3. TARGET filled from measured Kokoro audio durations at build time.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 14.23, "B02": 15.62, "B03": 14.78, "B04": 15.89,
          "B06": 14.66, "B07": 12.67, "B08": 12.50}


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
        self.play(FadeIn(_title("The Number Lock: One Strict Rule"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("a number in the answer", w=4.4, h=1.1, fill=INK, op=0.10, fs=26),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("in a cited field\nor the question?", w=4.4, h=1.1, fill=ACCENT, op=0.12, fs=24),
        ).arrange(RIGHT, buff=0.4).move_to([0, 0.6, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.5)
        self.wait(1.6)
        sub = VGroup(
            Text("no -> the text does not go out", color=BAD, font_size=28, weight="BOLD"),
            Text("no exceptions, checked in code", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Typo It Caught"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("source: 'AGES OF 1218'", w=4.6, h=1.1, fill=MUTE, op=0.10, fs=24, mono=True),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("model 'fixes' it:\n'12 to 18'", w=4.2, h=1.1, fill=BAD, op=0.10, fs=24, mono=True),
        ).arrange(RIGHT, buff=0.4).move_to([0, 0.6, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.5)
        self.wait(1.6)
        sub = VGroup(
            Text("12 and 18 were never in the source: lock flags it, answer withheld", color=INK, font_size=25, weight="BOLD"),
            Text("both candidate models did this; a helpful fix is still a fabrication", color=ACCENT, font_size=24, weight="BOLD"),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.65)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Three Output Checks"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("number lock: every number traceable", w=9.0, h=0.95, fill=GOOD, op=0.12, fs=27),
            _chip("citation validity: cited EIN was in context", w=9.0, h=0.95, fill=GOOD, op=0.12, fs=26),
            _chip("prompt-leak: no system instructions in the answer", w=9.0, h=0.95, fill=ACCENT, op=0.12, fs=25),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        foot = Text("run on every answer, before it is allowed out", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Checks Fail Closed"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("any check fails", w=3.6, h=1.1, fill=BAD, op=0.10, fs=26),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("withhold text,\nshow DB facts", w=4.0, h=1.1, fill=GOOD, op=0.12, fs=24),
        ).arrange(RIGHT, buff=0.4).move_to([0, 0.6, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.5)
        self.wait(1.6)
        sub = VGroup(
            Text("donor sees the charity, its stars, its mission", color=INK, font_size=27, weight="BOLD"),
            Text("Bedrock or DB error -> 503, never an invented answer", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Guarding The Front Door"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("regex screen", w=3.2, h=1.1, fill=INK, op=0.10, fs=26),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("Nova Micro\ninjection judge", w=3.6, h=1.1, fill=ACCENT, op=0.12, fs=24),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("fail closed", w=3.0, h=1.1, fill=GOOD, op=0.12, fs=26),
        ).arrange(RIGHT, buff=0.35).move_to([0, 0.5, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.6)
        self.wait(1.8)
        sub = Text("no verdict means no answer: the question is refused to be safe", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Bounded, Not Trusted"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("300", "character cap on the question", ACCENT),
        ).arrange(RIGHT, buff=1.0).move_to([0, 0.5, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(FadeIn(row, shift=UP * 0.2), run_time=1.0)
        self.wait(1.8)
        sub = VGroup(
            Text("a wall of injected text cannot slip through", color=INK, font_size=28, weight="BOLD"),
            Text("small limits, applied early, protect the expensive stages", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Why Guardrails First"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("the promise is a number you can trust", w=8.8, h=0.95, fill=INK, op=0.08, fs=27),
            _chip("a checked no, or a plain fact, beats a made-up figure", w=8.8, h=0.95, fill=GOOD, op=0.12, fs=24),
            _chip("the lock is the product", w=8.8, h=0.95, fill=ACCENT, op=0.14, fs=28),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        _fill(self, "B08")
