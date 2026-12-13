"""Original body scenes for native 4K landscape and portrait.

Each scene uses the final frame-aligned duration from its adjacent beat sheet.
The two aspect ratios use separate layout geometry.
"""

import json
from pathlib import Path

from manim import (
    Axes, Create, DashedLine, Dot, FadeIn, FadeOut, Transform, BOLD, DOWN, LEFT, RIGHT, UP, Line, RoundedRectangle, Scene, Text, VGroup, config,
)

CREAM = "#FAF9F5"
PANEL = "#EEEAE0"
INK = "#3D3929"
ACCENT = "#98442C"
PASS_FILL = "#E0EDDF"
MISS_FILL = "#F5E1DB"
PASS_INK = "#354831"
MISS_INK = "#713325"
BODY_FONT = "Lato"
TITLE_FONT = "EB Garamond"
FPS = 24


class EpisodeScene(Scene):
    beat_id = ""
    title = ""
    kicker = ""
    portrait_title = None

    def construct(self):
        self.portrait = config.pixel_height > config.pixel_width
        self.frame_width = 4.5 if self.portrait else 128 / 9
        self.content_width = 3.82 if self.portrait else 12.25
        config.frame_width = self.frame_width
        config.frame_height = 8
        self.camera.frame_width = self.frame_width
        self.camera.frame_height = 8
        self.camera.background_color = CREAM
        self.add(self.heading(), self.body())
        self.wait(self.duration_frames() / FPS)

    def duration_frames(self):
        sheet = json.loads(Path(__file__).with_name("beat_sheet.json").read_text(encoding="utf-8"))
        beat = next(beat for beat in sheet["beats"] if beat["beat_id"] == self.beat_id)
        seconds = beat.get("render_duration_s") or beat["actual_duration_s"]
        frames = round(seconds * FPS)
        if frames <= 0 or abs(seconds * FPS - frames) > 0.001:
            raise ValueError(f"{self.beat_id}: set a positive frame-aligned render duration")
        return frames

    def line(self, words, size=35, bold=False, color=INK, font=BODY_FONT):
        return Text(
            words, font=font, font_size=size, color=color,
            weight=BOLD if bold else "NORMAL", disable_ligatures=True,
        )

    def wrapped(self, phrase, width, size=35, bold=False, color=INK, font=BODY_FONT):
        lines = []
        current = ""
        for word in phrase.split():
            candidate = f"{current} {word}".strip()
            measure = self.line(candidate, size, bold, color, font)
            if measure.width > width and current:
                lines.append(self.line(current, size, bold, color, font))
                current = word
            else:
                current = candidate
        lines.append(self.line(current, size, bold, color, font))
        if any(label.width > width + 0.001 for label in lines):
            raise ValueError(f"{self.beat_id}: unbreakable text exceeds card width")
        return VGroup(*lines).arrange(DOWN, buff=0.105)

    def heading(self):
        kicker = self.wrapped(self.kicker, self.content_width, 27, True, ACCENT)
        title = self.wrapped(
            self.portrait_title if self.portrait and self.portrait_title else self.title,
            self.content_width, 40 if self.portrait else 51,
            True, font=TITLE_FONT,
        )
        return VGroup(kicker, title).arrange(DOWN, buff=0.17).move_to(
            [0, 3.44, 0], aligned_edge=UP
        )

    def panel(self, width, height, color=PANEL):
        return RoundedRectangle(
            width=width, height=height, corner_radius=0.12,
            stroke_width=0, fill_color=color, fill_opacity=1,
        )

    def rule(self, y):
        half = self.content_width / 2
        return Line([-half, y, 0], [half, y, 0], color=ACCENT, stroke_width=4)

    def card(self, width, height, label, value, detail=None, color=PANEL):
        panel = self.panel(width, height, color)
        text = [
            self.wrapped(label, width - 0.30, 29 if self.portrait else 32, True),
            self.wrapped(value, width - 0.30, 30 if self.portrait else 34, True),
        ]
        if detail:
            text.append(self.wrapped(detail, width - 0.30, 30))
        labels = VGroup(*text).arrange(DOWN, buff=0.09 if self.portrait else 0.16)
        if labels.height > height - 0.12:
            raise ValueError(f"{self.beat_id}: card text exceeds available height")
        return VGroup(panel, labels)

    def stack_cards(self, cards):
        if self.portrait:
            gap = 0.14
            height = 1.42 if len(cards) == 3 else 2.03
            objects = [self.card(self.content_width, height, *args) for args in cards]
            return VGroup(*objects).arrange(DOWN, buff=gap).move_to([0, -0.39, 0])
        gap = 0.27
        width = (self.content_width - gap * (len(cards) - 1)) / len(cards)
        objects = [self.card(width, 3.98, *args) for args in cards]
        return VGroup(*objects).arrange(RIGHT, buff=gap).move_to([0, -0.20, 0])

    def finish(self, content):
        return VGroup(content, self.rule(-2.74 if self.portrait else -3.34))


class ProjectScene(EpisodeScene):
    kicker = "RELIEF DISPATCH"


class B01HARNESS(ProjectScene):
    beat_id = "B01HARNESS"
    title = "Keep the failure reason"

    def body(self):
        return self.finish(self.stack_cards([
            ("Rejected action", "Simulator gives a reason"),
            ("Later skipped actions", "Record the same reason"),
            ("Coverage score", "Requests covered"),
        ]))


class B02REPLAY(ProjectScene):
    beat_id = "B02REPLAY"
    title = "Repeat the same shift"

    def body(self):
        return self.finish(self.stack_cards([
            ("Same setup", "Repeat the simulated shift"),
            ("Different runs", "Different outcomes"),
            ("Weaker runs", "Closed deliverable requests"),
        ]))


class B03NEXT(ProjectScene):
    beat_id = "B03NEXT"
    title = "A proposed comparison"
    portrait_title = "Test the status check"

    def body(self):
        return self.finish(self.stack_cards([
            ("Without the rule", "Current close decision"),
            ("With the rule", "Check status before close"),
            ("Compare repeats", "How consistent are the runs?"),
        ]))


class B04TAKEAWAY(ProjectScene):
    beat_id = "B04TAKEAWAY"
    title = "Make the result easier to check"

    def body(self):
        return self.finish(self.stack_cards([
            ("Failure labels", "Help investigate a run"),
            ("Repeated runs", "Help judge a change"),
        ]))
