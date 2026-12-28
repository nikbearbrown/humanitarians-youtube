"""
Manim scenes for da-the-url-rule (Donor-Assistant series Ep.2 - cleaning + validation).
Claude fidelity palette. Grounded in PANEL_NOTES.md (84%/98%), DECISIONS.md D7/D8/D9 + reports/step0_profile.md.
SAFE |x|<=6.0, |y|<=3.3. TARGET placeholders (12.0); the render step overwrites from measured Kokoro audio.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 16.43, "B02": 14.23, "B03": 17.26,
          "B04": 18.37, "B06": 15.53, "B07": 17.94, "B08": 15.15}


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
        self.play(FadeIn(_title("One Rule, Eighty-Four Percent Gone"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("84%", "dropped by the naive rule", BAD),
            Text("->", color=MUTE, font_size=56, weight="BOLD"),
            _stat("98%", "kept by the fixed rule", GOOD),
        ).arrange(RIGHT, buff=1.0).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(FadeIn(row[0], shift=UP * 0.2), run_time=0.7); self.wait(1.8)
        self.play(FadeIn(row[1]), FadeIn(row[2], shift=UP * 0.2), run_time=0.8); self.wait(1.8)
        foot = Text("profile the data first, then write the rule", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Every Row Through a Contract"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("validate + type every field", w=8.6, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("bad rows quarantined, with a reason", w=8.6, h=0.95, fill=ACCENT, op=0.12, fs=28),
            _chip("never silently dropped", w=8.6, h=0.95, fill=INK, op=0.08, fs=28),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        big = _stat("0", "rows quarantined on this slice", GOOD).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(big, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("One Clean Layer, Two Tables"), shift=DOWN * 0.2), run_time=0.6)

        def panel(x, head, stat, lines, col):
            box = RoundedRectangle(width=5.4, height=3.2, corner_radius=0.16, fill_color=col,
                                   fill_opacity=0.10, stroke_color=col, stroke_width=3).move_to([x, 0.0, 0])
            h = Text(head, color=col, font_size=30, weight="BOLD").move_to([x, 1.15, 0])
            n = Text(stat, color=INK, font_size=46, weight="BOLD").move_to([x, 0.25, 0])
            body = VGroup(*[Text(l, color=MUTE, font_size=22) for l in lines]).arrange(DOWN, buff=0.22).move_to([x, -0.9, 0])
            return VGroup(box, h, n, body)
        left = panel(-3.1, "FACTS TABLE", "20,253", ["all orgs", "exact lookups"], INK)
        right = panel(3.1, "SEARCH INDEX", "19,466", ["usable mission", "search over these"], ACCENT)
        self.play(FadeIn(left, shift=RIGHT * 0.1), run_time=0.7); self.wait(1.4)
        self.play(FadeIn(right, shift=LEFT * 0.1), run_time=0.7); self.wait(1.6)
        foot = Text("mission present 97.5%  -  usable 93.4%", color=GOOD, font_size=28, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("What Makes a Mission Usable"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("empty                        508", w=8.6, h=0.9, fill=INK, op=0.08, fs=30, mono=True),
            _chip("no content (SEE SCHEDULE O)   148", w=8.6, h=0.9, fill=INK, op=0.08, fs=28, mono=True),
            _chip("under 3 words                131", w=8.6, h=0.9, fill=INK, op=0.08, fs=30, mono=True),
            _chip("excluded total               787", w=8.6, h=0.9, fill=ACCENT, op=0.14, fs=30, mono=True),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.1, 0])
        if rows.width > 11.2:
            rows.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.4), run_time=1.6)
        self.wait(2.0)
        foot = Text("boilerplate like 'LOW INCOME HOUSING' dropped too", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.55)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Clean What Matters, Leave the Rest"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("68.5%", "of missions are ALL CAPS", ACCENT),
            _stat("kept", "exactly as written", GOOD),
        ).arrange(RIGHT, buff=1.4).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.3)
        self.wait(2.0)
        foot = Text("embeddings + keyword search are mostly case-insensitive", color=MUTE, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Clean Does Not Mean Unique"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("19.3%", "neighbor >= 0.8 cosine", INK),
            _stat("13.1%", "near copies >= 0.95", ACCENT),
        ).arrange(RIGHT, buff=1.4).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.3)
        self.wait(2.0)
        foot = Text("not errors to merge - realistic retrieval distractors", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Nothing Thrown Away Blindly"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("every exclusion logged with a reason", w=8.8, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("excluded orgs still live in the facts table", w=8.8, h=0.95, fill=INK, op=0.08, fs=28),
            _chip("raw layer never edited", w=8.8, h=0.95, fill=GOOD, op=0.12, fs=28),
            _chip("a wrong choice is one decision from reversed", w=8.8, h=0.95, fill=ACCENT, op=0.12, fs=28),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.0, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(2.2)
        _fill(self, "B08")
