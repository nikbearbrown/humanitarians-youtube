"""Relief Dispatch body scenes with separate native landscape and portrait layouts."""

import json
from math import inf, nextafter
from pathlib import Path

from manim import BOLD, DOWN, RIGHT, UP, Line, RoundedRectangle, Scene, Text, VGroup, config

CREAM = "#FAF9F5"
PANEL = "#EEEAE0"
INK = "#3D3929"
ACCENT = "#98442C"
BODY_FONT = "Lato"
TITLE_FONT = "EB Garamond"
FPS = 24


class ProjectScene(Scene):
    beat_id = ""
    title = ""

    def configure_layout(self, portrait):
        self.portrait = portrait
        self.frame_width = 4.5 if portrait else 128 / 9
        self.content_width = 3.82 if portrait else 12.25

    def construct(self):
        self.configure_layout(config.pixel_height > config.pixel_width)
        config.frame_width = self.frame_width
        config.frame_height = 8
        self.camera.frame_width = self.frame_width
        self.camera.frame_height = 8
        self.camera.background_color = CREAM
        beat = self.read_beat()
        self.play_frames(beat, self.duration_frames(beat))

    def read_beat(self):
        path = Path(__file__).with_name("beat_sheet.json")
        sheet = json.loads(path.read_text(encoding="utf-8"))
        return next(beat for beat in sheet["beats"] if beat["beat_id"] == self.beat_id)

    def duration_frames(self, beat):
        seconds = beat.get("render_duration_s") or beat["actual_duration_s"]
        frames = round(seconds * FPS)
        if frames < 1 or abs(seconds * FPS - frames) > 0.001:
            raise ValueError(f"{self.beat_id}: expected a positive frame-aligned duration")
        return frames

    def hold_frames(self, count):
        # Cairo truncates frozen waits to an integer number of frames.
        # Round upward one float step so exact frame multiples survive that truncation.
        self.wait(nextafter(count / FPS, inf), frozen_frame=True)

    def play_frames(self, beat, frames):
        self.add(self.heading(), self.body())
        self.hold_frames(frames)

    def line(self, words, size, bold=False, color=INK, font=BODY_FONT):
        return Text(
            words, font=font, font_size=size, color=color,
            weight=BOLD if bold else "NORMAL", disable_ligatures=True,
        )

    def wrapped(self, phrase, width, size, bold=False, color=INK, font=BODY_FONT):
        lines = []
        current = ""
        for word in phrase.split():
            candidate = f"{current} {word}".strip()
            if self.line(candidate, size, bold, color, font).width > width and current:
                lines.append(self.line(current, size, bold, color, font))
                current = word
            else:
                current = candidate
        lines.append(self.line(current, size, bold, color, font))
        if any(label.width > width + 0.001 for label in lines):
            raise ValueError(f"{self.beat_id}: unbreakable text exceeds card width")
        return VGroup(*lines).arrange(DOWN, buff=0.105)

    def heading(self, title=None):
        kicker = self.wrapped("RELIEF DISPATCH", self.content_width, 27, True, ACCENT)
        headline = self.wrapped(
            title or self.title, self.content_width, 40 if self.portrait else 51,
            True, font=TITLE_FONT,
        )
        return VGroup(kicker, headline).arrange(DOWN, buff=0.17).move_to(
            [0, 3.44, 0], aligned_edge=UP
        )

    def card(self, width, height, phrase, detail=None, size=None):
        panel = RoundedRectangle(
            width=width, height=height, corner_radius=0.12,
            stroke_width=0, fill_color=PANEL, fill_opacity=1,
        )
        labels = [self.wrapped(phrase, width - 0.30, size or (30 if self.portrait else 34), True)]
        if detail:
            labels.append(self.wrapped(detail, width - 0.30, 28 if self.portrait else 30))
        text = VGroup(*labels).arrange(DOWN, buff=0.10 if self.portrait else 0.16)
        if text.height > height - 0.12:
            raise ValueError(f"{self.beat_id}: card text exceeds available height")
        return VGroup(panel, text)

    def stack_cards(self, phrases):
        if self.portrait:
            cards = [self.card(self.content_width, 1.42, phrase) for phrase in phrases]
            return VGroup(*cards).arrange(DOWN, buff=0.14).move_to([0, -0.37, 0])
        gap = 0.27
        width = (self.content_width - gap * (len(phrases) - 1)) / len(phrases)
        cards = [self.card(width, 3.98, phrase) for phrase in phrases]
        return VGroup(*cards).arrange(RIGHT, buff=gap).move_to([0, -0.20, 0])

    def finish(self, content):
        y = -2.74 if self.portrait else -3.34
        half = self.content_width / 2
        rule = Line([-half, y, 0], [half, y, 0], color=ACCENT, stroke_width=4)
        return VGroup(content, rule)


class B01WEEK(ProjectScene):
    beat_id = "B01WEEK"
    title = "This week"

    def body(self):
        return self.finish(self.stack_cards([
            "Presented Dec 17",
            "Evaluated 12 new worlds",
            "One research question",
        ]))


class B02QUESTION(ProjectScene):
    beat_id = "B02QUESTION"
    title = "Earlier replays"

    def body(self):
        finding = self.card(self.content_width, 1.38 if self.portrait else 1.24, "Some closed requests were still deliverable")
        width = self.content_width if self.portrait else (self.content_width - 1.12) / 2
        options = [
            self.card(width, 1.00 if self.portrait else 1.82, "Can’t serve now"),
            self.line("↓" if self.portrait else "→", 42, True, ACCENT),
            self.card(width, 1.00 if self.portrait else 1.82, "Can serve by the deadline"),
        ]
        timeline = VGroup(*options).arrange(
            DOWN if self.portrait else RIGHT, buff=0.12 if self.portrait else 0.18,
        )
        content = VGroup(finding, timeline).arrange(DOWN, buff=0.20).move_to([0, -0.34, 0])
        return self.finish(content)


class B03TEST(ProjectScene):
    beat_id = "B03TEST"
    title = "What to test"

    def body(self):
        gap = 0.15 if self.portrait else 0.27
        width = self.content_width if self.portrait else (self.content_width - gap) / 2
        height = 1.36 if self.portrait else 2.25
        cards = VGroup(
            self.card(width, height, "Fresh status check", "Get the latest status"),
            self.card(width, height, "Date reminder", "Bring existing dates back into view"),
        ).arrange(DOWN if self.portrait else RIGHT, buff=gap)
        question = self.card(self.content_width, 1.38 if self.portrait else 1.17, "Does either prevent an early close?")
        content = VGroup(cards, question).arrange(DOWN, buff=0.18).move_to([0, -0.35, 0])
        return self.finish(content)


class B04REPLAY(ProjectScene):
    beat_id = "B04REPLAY"
    title = "Replay study"

    def body(self):
        return self.finish(self.stack_cards([
            "Replay study built and tested",
            "Not yet run with the model",
            "Evaluation results internal, shared with my PM",
        ]))

    def takeaway(self):
        card = self.card(
            self.content_width, 3.00,
            "Test the close decision while delivery is still possible",
            size=37 if self.portrait else 44,
        )
        return self.finish(card.move_to([0, -0.28, 0]))

    def play_frames(self, beat, frames):
        switch = beat.get("takeaway_start_frame", round(frames * 0.68))
        if type(switch) is not int or not 0 < switch < frames:
            raise ValueError(f"{self.beat_id}: takeaway switch must fall inside the beat")
        heading, body = self.heading(), self.body()
        self.add(heading, body)
        self.hold_frames(switch)
        self.remove(heading, body)
        self.add(self.heading("Takeaway"), self.takeaway())
        self.hold_frames(frames - switch)
