"""
Manim scenes for da-not-the-index (Donor-Assistant series Ep.5 - retrieval).
Claude fidelity palette. Grounded in DECISIONS.md D32/D30/D26/D18 + ARCHITECTURE.md.
SAFE |x|<=6.0, |y|<=3.3. TARGET filled from measured Kokoro audio durations at build time.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 16.62, "B02": 16.62, "B03": 17.43, "B04": 16.85,
          "B06": 15.04, "B07": 15.85, "B08": 15.36}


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
        self.play(FadeIn(_title("The Served Retriever"), shift=DOWN * 0.2), run_time=0.6)
        chosen = VGroup(
            Text("CHOSEN", color=GOOD, font_size=28, weight="BOLD"),
            _chip("exact cosine, filter first", w=6.4, h=1.1, fill=GOOD, op=0.12, fs=30),
            Text("Titan 512 - mission - rewrite v1", color=INK, font_size=24),
        ).arrange(DOWN, buff=0.28).move_to([-3.2, 0.1, 0])
        rejected = VGroup(
            Text("REJECTED", color=BAD, font_size=28, weight="BOLD"),
            _chip("HNSW index-first", w=4.4, h=0.9, fill=BAD, op=0.08, fs=26),
            _chip("filters after the scan", w=4.4, h=0.9, fill=BAD, op=0.08, fs=24),
        ).arrange(DOWN, buff=0.24).move_to([3.3, 0.0, 0])
        self.play(FadeIn(chosen, shift=RIGHT * 0.1), run_time=0.7); self.wait(2.2)
        self.play(FadeIn(rejected, shift=LEFT * 0.1), run_time=0.7); self.wait(2.0)
        foot = Text("filter in SQL first, then rank every match by exact cosine", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("What Exact Cosine Buys"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("0.721", "nDCG@5 (served)", INK),
            _stat("54 ms", "p50 latency", GOOD),
            _stat("111 ms", "p95 latency", ACCENT),
        ).arrange(RIGHT, buff=1.2).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        sub = VGroup(
            Text("at 19k rows an exact scan is fast enough", color=INK, font_size=28, weight="BOLD"),
            Text("always complete, nothing approximate to explain", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Index That Dropped Answers"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("HNSW: short lists on   33 / 104", w=8.8, h=0.95, fill=BAD, op=0.10, fs=30, mono=True),
            _chip("HNSW: some queries        0 hits", w=8.8, h=0.95, fill=BAD, op=0.10, fs=30, mono=True),
            _chip("exact filter-first   0 short", w=8.8, h=0.95, fill=GOOD, op=0.12, fs=30, mono=True),
            _chip("nDCG@5                tie", w=8.8, h=0.95, fill=INK, op=0.08, fs=30, mono=True),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.1, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.6)
        self.wait(2.0)
        foot = Text("same ranking quality, but one hands the donor an empty page", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.55)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Keyword Search Was Worse"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("Postgres full-text: AND matching", w=9.0, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("< 5 results on 100 of 104 questions", w=9.0, h=0.95, fill=BAD, op=0.10, fs=28),
            _chip("true BM25 beats it by 0.49 nDCG@5", w=9.0, h=0.95, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.5)
        self.wait(2.2)
        foot = Text("keyword search alone was never going to carry this", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Why Exact, Not Approximate"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("no speed problem to solve at 19k rows", w=8.8, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("complete by construction: no truncation", w=8.8, h=0.95, fill=GOOD, op=0.12, fs=28),
            _chip("no approximation to defend in review", w=8.8, h=0.95, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        foot = Text("the simple path is the honest path here", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("HNSW Is Parked, Not Deleted"), shift=DOWN * 0.2), run_time=0.6)
        flow = VGroup(
            _chip("19k orgs\n(now)", w=3.0, h=1.1, fill=GOOD, op=0.12, fs=26),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("exact scan", w=3.0, h=1.1, fill=INK, op=0.10, fs=26),
        ).arrange(RIGHT, buff=0.4).move_to([0, 0.9, 0])
        if flow.width > 11.2:
            flow.scale_to_fit_width(11.2)
        flow2 = VGroup(
            _chip("~2.4M orgs\n(CN full catalog)", w=3.4, h=1.1, fill=ACCENT, op=0.12, fs=24),
            Text("->", color=MUTE, font_size=40, weight="BOLD"),
            _chip("HNSW scaling path", w=3.6, h=1.1, fill=ACCENT, op=0.10, fs=24),
        ).arrange(RIGHT, buff=0.4).move_to([0, -0.7, 0])
        if flow2.width > 11.2:
            flow2.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow], lag_ratio=0.3), run_time=1.2)
        self.wait(1.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in flow2], lag_ratio=0.3), run_time=1.2)
        self.wait(1.4)
        foot = Text("the decision is sized to the data, not to fashion", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Tie That Decided It"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("tie", "nDCG@5: HNSW = exact", INK),
            _stat("0", "exact short queries", GOOD),
            _stat("33", "HNSW short queries", BAD),
        ).arrange(RIGHT, buff=1.1).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.5)
        self.wait(2.0)
        foot = Text("a tie goes to the arm that is complete and simpler to defend", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B08")
