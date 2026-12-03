"""
Manim scenes for da-zero-at-rest (Donor-Assistant series Ep.11 - deployment).
Claude fidelity palette. Grounded in DECISIONS.md D40 + D43 + PANEL_NOTES.md line 17.
SAFE |x|<=6.0, |y|<=3.3. TARGET placeholders (12.0) pending measured Kokoro audio durations.
"""
from manim import *

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
GOOD = "#4A7C59"; BAD = "#C0392B"; LINE = "#B8B0A0"

TARGET = {"B01": 16.87, "B02": 16.13, "B03": 16.00,
          "B04": 16.83, "B06": 19.97, "B07": 14.40, "B08": 16.73}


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
        self.play(FadeIn(_title("Two Pieces, Both Scale To Zero"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            VGroup(_chip("Neon", w=4.4, h=1.0, fill=GOOD, op=0.12, fs=30),
                   Text("Postgres + pgvector", color=MUTE, font_size=24, weight="BOLD")).arrange(DOWN, buff=0.22),
            VGroup(_chip("AWS Lambda", w=4.4, h=1.0, fill=ACCENT, op=0.12, fs=30),
                   Text("ECR image + Web Adapter + URL", color=MUTE, font_size=22, weight="BOLD")).arrange(DOWN, buff=0.22),
        ).arrange(RIGHT, buff=0.7).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in row], lag_ratio=0.4), run_time=1.5)
        self.wait(2.0)
        foot = Text("when no one asks, both idle to nothing = $0 at rest", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B01")


class B02(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Does It Fit The Free Tier?"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("89 MB", "used", GOOD),
            _stat("512 MB", "free-tier limit", MUTE),
        ).arrange(RIGHT, buff=1.6).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.4)
        self.wait(2.0)
        sub = VGroup(
            Text("20,253 orgs + 19,466 vectors", color=INK, font_size=28, weight="BOLD"),
            Text("under a fifth of the free limit, room to spare", color=MUTE, font_size=24),
        ).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.7)
        if sub.width > 11.2:
            sub.scale_to_fit_width(11.2)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        _fill(self, "B02")


class B03(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("The Measured Path"), shift=DOWN * 0.2), run_time=0.6)
        row = VGroup(
            _stat("18.9 s", "cold start", MUTE),
            _stat("1.9 s", "warm answer", GOOD),
            _stat("$0.0003", "per question", ACCENT),
        ).arrange(RIGHT, buff=0.9).move_to([0, 0.4, 0])
        if row.width > 11.2:
            row.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in row], lag_ratio=0.4), run_time=1.5)
        self.wait(2.0)
        foot = Text("gate on Neon PASS 0.890  -  end-to-end 3 / 3", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B03")


class B04(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("What Zero-At-Rest Cost Me"), shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup(
            _chip("RDS                 ~$14 / mo", w=8.6, h=0.85, fill=BAD, op=0.08, fs=28, mono=True),
            _chip("Aurora Serverless   ~$44 / mo", w=8.6, h=0.85, fill=BAD, op=0.08, fs=28, mono=True),
            _chip("App Runner       ~$5+ / mo idle", w=8.6, h=0.85, fill=BAD, op=0.08, fs=28, mono=True),
        ).arrange(DOWN, buff=0.26).move_to([0, 0.25, 0])
        if rows.width > 11.2:
            rows.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.35), run_time=1.6)
        self.wait(1.6)
        foot = Text("all need VPC plumbing to reach Bedrock; Neon + Lambda don't", color=ACCENT, font_size=25, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B04")


class B06(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Three Script Bugs, First Run"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("Git Bash rewrote a log path to Windows", w=9.6, h=0.9, fill=INK, op=0.08, fs=26),
            _chip("Windows CLI couldn't read a /tmp file", w=9.6, h=0.9, fill=INK, op=0.08, fs=26),
            _chip("AWS CLI 2.30 missed a Function URL flag", w=9.6, h=0.9, fill=BAD, op=0.10, fs=26),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.1, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.6)
        self.wait(1.8)
        foot = Text("URL returned 403 until added with boto3", color=ACCENT, font_size=26, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B06")


class B07(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("Why Fight For Zero At Rest"), shift=DOWN * 0.2), run_time=0.6)
        chips = VGroup(
            _chip("a demo that costs money asleep gets killed", w=9.8, h=0.95, fill=BAD, op=0.08, fs=26),
            _chip("this one sits live for the panel", w=9.8, h=0.95, fill=GOOD, op=0.10, fs=28),
            _chip("~2 s when asked, $0 the rest of the time", w=9.8, h=0.95, fill=ACCENT, op=0.12, fs=26),
        ).arrange(DOWN, buff=0.3).move_to([0, 0.1, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.4), run_time=1.5)
        self.wait(1.8)
        foot = Text("cheap at rest is what lets it stay up", color=GOOD, font_size=28, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B07")


class B08(Scene):
    def construct(self):
        _bg(self)
        self.play(FadeIn(_title("A Real Deploy, Not A Notebook"), shift=DOWN * 0.2), run_time=0.6)
        names = ["IaC scripts", "Secrets Manager", "versioned tags", "gate before build", "rollback script"]
        chips = VGroup(*[_chip(n, w=3.5, h=0.8, fill=INK, op=0.08, fs=24) for n in names])
        chips.arrange_in_grid(rows=2, cols=3, buff=0.3).move_to([0, 0.2, 0])
        if chips.width > 11.2:
            chips.scale_to_fit_width(11.2)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in chips], lag_ratio=0.25), run_time=1.6)
        self.wait(1.8)
        foot = Text("zero at rest meant picking services that idle to nothing", color=ACCENT, font_size=25, weight="BOLD").to_edge(DOWN, buff=0.6)
        if foot.width > 11.2:
            foot.scale_to_fit_width(11.2)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        _fill(self, "B08")
