"""
Manim scenes for da-plus-point-046 (Donor-Assistant series Ep.6 - reranking).
Claude fidelity palette. Grounded in DECISIONS.md D33/D31 + D41 + app/settings.py.
SAFE |x|<=6.0, |y|<=3.3. TARGET filled from measured Kokoro audio durations at build time.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 13.95, "B02": 21.78, "B03": 15.57, "B04": 17.11,
          "B06": 14.02, "B07": 12.69, "B08": 12.74}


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
        self.play(FadeIn(_title("An Optional Second Stage"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("exact search\ntop 20", w=3.0, h=1.1, fill=INK, op=0.10, fs=24),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("Cohere Rerank 3.5", w=3.6, h=1.1, fill=ACCENT, op=0.12, fs=24),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("top 10 / 5", w=2.8, h=1.1, fill=GOOD, op=0.12, fs=26),
        ).arrange(RIGHT, buff=0.35).move_to([0, 0.5, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.6)
        self.wait(1.8)
        sub = Text("it reorders results, it never changes which charities are found", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Win Is Real"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("0.721", "nDCG@5 before", MUTE),
            _stat("0.767", "nDCG@5 after", GOOD),
            _stat("+0.046", "CI [+0.009, +0.087]", ACCENT),
        ).arrange(RIGHT, buff=1.1).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        foot = Text("the whole 95% interval sits above zero: a real gain, not noise", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Price Tag"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("2,009 ms", "added p50", BAD),
            _stat("4,654 ms", "added p95", BAD),
            _stat("$0.002", "per query", ACCENT),
        ).arrange(RIGHT, buff=1.1).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        foot = Text("the donor waits ~2 s more before the generator even starts", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Measure It On A Sound Baseline"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("re-run on the complete served search", w=9.0, h=0.95, fill=GOOD, op=0.12, fs=28),
            _chip("earlier run used a broken input", w=9.0, h=0.95, fill=BAD, op=0.10, fs=28),
            _chip("33 queries got short lists then", w=9.0, h=0.95, fill=MUTE, op=0.10, fs=28),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.5)
        self.wait(2.2)
        foot = Text("trust +0.046 only when the baseline underneath is sound", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Product Call"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("+0.046 nDCG@5 is a genuine gain", w=8.8, h=0.95, fill=GOOD, op=0.12, fs=28),
            _chip("but +2 s per query, before a word is written", w=8.8, h=0.95, fill=BAD, op=0.10, fs=26),
            _chip("not worth defaulting on for a live assistant", w=8.8, h=0.95, fill=ACCENT, op=0.12, fs=26),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Switchable, Not Deleted"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("RERANK_ENABLED = 0", w=4.2, h=1.1, fill=INK, op=0.10, fs=26, mono=True),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("exact search answers", w=4.4, h=1.1, fill=GOOD, op=0.12, fs=24),
        ).arrange(RIGHT, buff=0.4).move_to([0, 0.5, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.4)
        self.wait(1.8)
        sub = VGroup(
            Text("one variable flips it on, no redeploy", color=INK, font_size=28, weight="BOLD"),
            Text("the gain is known; the decision is reversible on purpose", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("A Revisit, Not A Verdict"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("today: reranker OFF", w=8.6, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("reweigh once generator latency is known", w=8.6, h=0.95, fill=ACCENT, op=0.12, fs=26),
            _chip("one measurement away from ON", w=8.6, h=0.95, fill=GOOD, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        _fill(self, "B08")
