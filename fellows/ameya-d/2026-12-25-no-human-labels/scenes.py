"""
Manim scenes for da-no-human-labels (Donor-Assistant series Ep.9 - eval methodology).
Claude fidelity palette. Grounded in DECISIONS.md D22b/D24/D25/D29 + golden/GOLDEN_SPEC.md + reports/step3_agreement.md.
SAFE |x|<=6.0, |y|<=3.3. TARGET placeholders (12.0) pending measured Kokoro audio durations.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 17.28, "B02": 18.39, "B03": 20.29,
          "B04": 15.27, "B06": 17.54, "B07": 15.77, "B08": 15.08}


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
        self.play(FadeIn(_title("No Human Labels"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("golden sets are synthetic", w=9.0, h=0.95, fill=INK, op=0.08, fs=30),
            _chip("one model writes, another grades 2/1/0", w=9.0, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("no human hand-labeled anything", w=9.0, h=0.95, fill=BAD, op=0.10, fs=30),
            _chip("so name the limitation, don't hide it", w=9.0, h=0.95, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.0, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Three Families, On Purpose"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            VGroup(_chip("gpt-oss-120b", w=3.5, h=0.95, fill=ACCENT, op=0.12, fs=26, mono=True),
                   Text("writer", color=MUTE, font_size=24, weight="BOLD")).arrange(DOWN, buff=0.22),
            VGroup(_chip("Llama 3.3 70B", w=3.5, h=0.95, fill=GOOD, op=0.12, fs=26, mono=True),
                   Text("judge", color=MUTE, font_size=24, weight="BOLD")).arrange(DOWN, buff=0.22),
            VGroup(_chip("Mistral", w=3.5, h=0.95, fill=INK, op=0.10, fs=26, mono=True),
                   Text("fallback", color=MUTE, font_size=24, weight="BOLD")).arrange(DOWN, buff=0.22),
        ).arrange(RIGHT, buff=0.6).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in row], lag_ratio=0.4), run_time=1.5)
        self.wait(2.0)
        foot = Text("different families = no self-preference, no embedding-vendor bias", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Does The Judge Agree?"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("Llama vs Claude        kappa 0.70", w=8.8, h=0.95, fill=GOOD, op=0.10, fs=30, mono=True),
            _chip("Llama vs Mistral       kappa 0.80", w=8.8, h=0.95, fill=GOOD, op=0.12, fs=30, mono=True),
            _chip("Claude vs Mistral      kappa 0.75", w=8.8, h=0.95, fill=GOOD, op=0.10, fs=30, mono=True),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.35, 0])
        if rows.width > 11.2:
            rows.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.6)
        self.wait(1.8)
        foot = Text("all clear the 0.6 bar - Llama's 8,369 labels stand", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Seven Question Types"), shift=DOWN * 0.2), run_time=0.6)
        names = ["find by meaning", "find + filters", "name lookup", "fact",
                 "compare", "explain", "trick / refusal"]
        chips = VGroup(*[_chip(n, w=3.4, h=0.8, fill=INK, op=0.08, fs=24) for n in names])
        chips.arrange_in_grid(rows=2, cols=4, buff=0.3).move_to([0, 0.2, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in chips], lag_ratio=0.25), run_time=1.8)
        self.wait(1.8)
        foot = Text("each type: its own ground truth + its own metric", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("One Decision Rule, Fixed First"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("nDCG@5 primary, one fixed depth", w=9.0, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("B wins only if bootstrap CI clears 0", w=9.0, h=0.95, fill=GOOD, op=0.10, fs=28),
            _chip("and no guardrail gets worse", w=9.0, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("CI includes 0 = tie, cheaper arm wins", w=9.0, h=0.95, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.0, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.0)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Line I Won't Soften"), shift=DOWN * 0.2), run_time=0.6)
        head = _chip("model agreement, not human validation", w=10.2, h=1.3, fill=ACCENT, op=0.14, fs=34)
        head.move_to([0, 0.6, 0])
        if head.width > 11.2:
            head.scale_to_fit_width(11.2)
        self.play(FadeIn(head, shift=UP * 0.1), run_time=0.8)
        self.wait(1.6)
        sub = VGroup(
            Text("re-grading checks consistency", color=INK, font_size=28, weight="BOLD"),
            Text("it does not prove the judge is right", color=MUTE, font_size=26, weight="BOLD"),
        ).arrange(DOWN, buff=0.28).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("What Would Make It Stronger"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("next: human labels on the same 100 pairs", w=9.4, h=0.95, fill=ACCENT, op=0.12, fs=28),
            _chip("today: reproducible in code", w=9.4, h=0.95, fill=GOOD, op=0.10, fs=28),
            _chip("agreement reported, limitation stated", w=9.4, h=0.95, fill=INK, op=0.08, fs=28),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.2, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.5)
        self.wait(1.8)
        foot = Text("an eval you can rerun beats a score you must trust", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B08")
