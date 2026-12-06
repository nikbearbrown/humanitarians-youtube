"""Original body scenes for native 4K landscape and portrait.

Each scene uses the final frame-aligned duration from its adjacent beat sheet.
The two aspect ratios use separate layout geometry.
"""

import json
from pathlib import Path

from manim import (
    BOLD, DOWN, LEFT, RIGHT, UP, Line, RoundedRectangle, Scene, Text, VGroup, config,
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


class B01REVIEW_Diagram(ProjectScene):
    beat_id = "B01REVIEW"
    title = "Recheck every saved score"
    portrait_title = "Verify saved scores"

    def body(self):
        if self.portrait:
            return self.finish(self.stack_cards([
                ("Saved run", "Recorded actions"),
                ("Simulator", "Replay actions"),
                ("Reviewer kit", "Reproduce score"),
            ]))
        return self.finish(self.stack_cards([
            ("Saved run", "Recorded actions"),
            ("Simulator", "Replay each action"),
            ("Reviewer package", "Reproduce the score"),
        ]))


class B02HARNESS_Diagram(ProjectScene):
    beat_id = "B02HARNESS"
    title = "One harness, shared rules"

    def body(self):
        return self.finish(self.stack_cards([
            ("Model input", "Swap in a model"),
            ("Test harness", "Keep the same rules"),
        ]))


class B03WALKTHROUGH_Diagram(ProjectScene):
    beat_id = "B03WALKTHROUGH"
    title = "Recorded walkthrough"
    portrait_title = "Walkthrough"

    def body(self):
        if self.portrait:
            return self.finish(self.stack_cards([
                ("Verifier", "How it checks"),
                ("Results so far", "What we saw"),
                ("Next test", "What comes next"),
            ]))
        return self.finish(self.stack_cards([
            ("Verifier", "Presentation and demo"),
            ("Results so far", "Covered in the recording"),
            ("Next test", "Shared with the team"),
        ]))


class B04PILOT_Diagram(ProjectScene):
    beat_id = "B04PILOT"
    title = "Require a status check"

    def body(self):
        if self.portrait:
            prior_width = pilot_width = self.content_width
            prior_height, pilot_height = 2.37, 1.84
        else:
            prior_width = 6.04
            pilot_width = 5.94
            prior_height = pilot_height = 4.09

        prior_panel = self.panel(prior_width, prior_height)
        prior = VGroup(
            self.line("LAST WEEK", 29, True, ACCENT),
            self.wrapped("Same setup, two runs", prior_width - 0.34, 31, True),
            self.wrapped("83 and 137 requests covered", prior_width - 0.34, 32, True),
            self.wrapped("56 still deliverable at close in the weaker run", prior_width - 0.34, 29),
        ).arrange(DOWN, buff=0.10)
        if self.portrait:
            prior = VGroup(
                self.line("LAST WEEK", 27, True, ACCENT),
                self.line("Same setup, two runs", 27, True),
                self.line("83 and 137 covered", 30, True),
                self.line("56 closed early", 29),
                self.line("Still deliverable", 29),
            ).arrange(DOWN, buff=0.07)
        if prior.height > prior_height - 0.13:
            raise ValueError("Prior runs card overflow")

        pilot_panel = self.panel(pilot_width, pilot_height, PASS_FILL)
        pilot = VGroup(
            self.line("PLANNED PILOT", 29, True, ACCENT),
            self.wrapped("Check request status", pilot_width - 0.34, 34, True),
            self.wrapped("before closing", pilot_width - 0.34, 33),
        ).arrange(DOWN, buff=0.16)
        if self.portrait:
            pilot = VGroup(
                self.line("PLANNED PILOT", 27, True, ACCENT),
                self.line("Check status", 32, True),
                self.line("Before closing", 31),
            ).arrange(DOWN, buff=0.10)
        if pilot.height > pilot_height - 0.13:
            raise ValueError("Pilot card overflow")
        comparison = VGroup(
            VGroup(prior_panel, prior), VGroup(pilot_panel, pilot),
        ).arrange(DOWN if self.portrait else RIGHT, buff=0.23)
        comparison.move_to([0, -0.37 if self.portrait else -0.17, 0])
        return self.finish(comparison)


class B05TAKEAWAY_Diagram(EpisodeScene):
    beat_id = "B05TAKEAWAY"
    title = "Make the evaluation checkable"
    portrait_title = "Make it checkable"
    kicker = "TAKEAWAY"

    def body(self):
        if self.portrait:
            return self.finish(self.stack_cards([
                ("Saved scores", "Recheck them"),
                ("Shared rules", "Same test setup"),
                ("Required check", "Pilot it"),
            ]))
        return self.finish(self.stack_cards([
            ("Saved scores", "Make them easy to check"),
            ("Shared rules", "Compare on the same test"),
            ("Required check", "Test it in the pilot"),
        ]))
