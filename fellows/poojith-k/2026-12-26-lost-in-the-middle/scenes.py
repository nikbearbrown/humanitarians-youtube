"""Native layouts for Lost in the middle."""

import json
from math import inf, nextafter
from pathlib import Path

from manim import (
    BOLD, DOWN, RIGHT, UP, Dot, Line, RoundedRectangle, Scene, Text, VGroup, config,
)


CREAM = "#FAF9F5"
PANEL = "#EEEAE0"
INK = "#3D3929"
ACCENT = "#98442C"
MUTED = "#A29A87"
TINT = "#F3E2D8"
WEEK = "Dec 21–27"
FPS = 24
GATE = "Gate reopens at 11:50"
PACKED = "Parcel packed"
SIGNED = "Paperwork signed"
QUESTION = "Can it arrive on time?"
POSITIONS = ("First", "Middle", "Last")


def label(words, size, color=INK, font="Lato"):
    lines = [
        Text(line, font=font, font_size=size, color=color, weight=BOLD, disable_ligatures=True)
        for line in words.splitlines()
    ]
    return VGroup(*lines).arrange(DOWN, buff=0.08)


def panel(width, height, fill=PANEL):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.10, stroke_width=0,
        fill_color=fill, fill_opacity=1,
    )


def rule(width, y, color=ACCENT, weight=4):
    return Line([-width / 2, y, 0], [width / 2, y, 0], color=color, stroke_width=weight)


def log_row(phrase, width, height, size, highlighted=False):
    """Keep the log's line spacing fixed, including before the text appears."""
    row = panel(width, height, TINT if highlighted else PANEL)
    if not phrase:
        return VGroup(row, rule(width * 0.68, 0, MUTED, 2))
    text = label(phrase, size, ACCENT if highlighted else INK)
    if text.width > width - 0.12 or text.height > height - 0.13:
        raise ValueError(f"Text exceeds log row: {phrase}")
    if highlighted:
        text.shift(0.035 * UP)
        return VGroup(row, text, rule(text.width, text.get_bottom()[1] - 0.038))
    return VGroup(row, text)


class TopicScene(Scene):
    beat_id = ""
    title = "Invented example"
    cues = (0,)

    def configure_layout(self, portrait):
        self.portrait = portrait
        self.content_width = 3.86 if portrait else 12.22

    def heading(self):
        week = label(WEEK, 27 if self.portrait else 30, ACCENT)
        size = 32 if self.portrait else 51
        title = label(self.title, size, font="EB Garamond")
        return VGroup(week, title).arrange(DOWN, buff=0.15).move_to(
            [0, 3.36, 0], aligned_edge=UP,
        )

    def layout(self, phase):
        divider = rule(self.content_width, -2.73 if self.portrait else -3.31)
        view = VGroup(self.heading(), self.body(phase), divider)
        half = 1.98 if self.portrait else 6.25
        low = -2.8 if self.portrait else -3.4
        if view.get_left()[0] < -half or view.get_right()[0] > half:
            raise ValueError(f"{self.beat_id}: content crosses a side margin")
        if view.get_top()[1] > 3.4 or view.get_bottom()[1] < low:
            raise ValueError(f"{self.beat_id}: content crosses a vertical margin")
        return view

    def construct(self):
        self.configure_layout(config.pixel_height > config.pixel_width)
        config.frame_width = self.camera.frame_width = 4.5 if self.portrait else 128 / 9
        config.frame_height = self.camera.frame_height = 8
        self.camera.background_color = CREAM
        sheet = json.loads(Path(__file__).with_name("beat_sheet.json").read_text(encoding="utf-8"))
        beat = next(item for item in sheet["beats"] if item["beat_id"] == self.beat_id)
        seconds = beat.get("render_duration_s") or beat["actual_duration_s"]
        frames = round(seconds * FPS)
        if frames < 1 or abs(seconds * FPS - frames) > 0.001:
            raise ValueError(f"{self.beat_id}: expected a positive frame-aligned duration")
        # Each phase holds until the next cue. Round the boundaries once, in frames.
        starts = [round(frames * at) for at in self.cues] + [frames]
        for phase, (start, stop) in enumerate(zip(starts, starts[1:])):
            view = self.layout(phase)
            self.add(view)
            self.wait(nextafter((stop - start) / FPS, inf), frozen_frame=True)
            self.remove(view)


class B01GATE(TopicScene):
    beat_id = "B01GATE"
    cues = (0, 0.44, 0.58, 0.76)

    def body(self, phase):
        if self.portrait:
            specs = VGroup(
                log_row("Deadline · noon", 3.86, 0.64, 30),
                log_row("Trip · 10 minutes", 3.86, 0.64, 30),
            ).arrange(DOWN, buff=0.10).move_to([0, 1.48, 0])
            log_width, log_height, log_size = 3.86, 0.64, 26
            log_center = [0, -0.54, 0]
        else:
            specs = VGroup(
                log_row("Deadline · noon", 5.14, 1.36, 38),
                log_row("Trip · 10 minutes", 5.14, 1.36, 38),
            ).arrange(DOWN, buff=0.20).move_to([-3.54, 0, 0])
            log_width, log_height, log_size = 6.70, 0.88, 35
            log_center = [2.76, 0, 0]
        log = VGroup(*[
            log_row(phrase if i < phase else "", log_width, log_height, log_size)
            for i, phrase in enumerate((PACKED, GATE, SIGNED))
        ]).arrange(DOWN, buff=0.10 if self.portrait else 0.14).move_to(log_center)
        question = label(QUESTION, 28 if self.portrait else 43, ACCENT)
        question.move_to([0, -2.21 if self.portrait else -2.45, 0])
        return VGroup(specs, log, question)


class B02ANSWER(TopicScene):
    beat_id = "B02ANSWER"
    cues = (0, 0.17, 0.48)

    def body(self, phase):
        if self.portrait:
            log = log_row(GATE, 3.86, 1.07, 26, True).move_to([0, 1.45, 0])
            equation = label("11:50 + 10 min\n= noon", 37).move_to([0, 0, 0])
            decision = label("On time · keep open", 28, ACCENT).move_to([0, -1.67, 0])
        else:
            log = VGroup(*[
                log_row(phrase, 5.92, 0.98, 33, phrase == GATE)
                for phrase in (PACKED, GATE, SIGNED)
            ]).arrange(DOWN, buff=0.14).move_to([-3.08, 0, 0])
            equation = label("11:50 + 10 min\n= noon", 50).move_to([3.14, 0, 0])
            decision = label("On time · keep open", 44, ACCENT).move_to([0, -2.44, 0])
        return VGroup(*(log, equation, decision)[:phase + 1])


class PositionScene(TopicScene):
    """Use the same order and positions for the log and the document task."""

    def compare(self, active, rows):
        if self.portrait:
            tabs = VGroup(*[
                label(name, 27, ACCENT if index == active else INK)
                for index, name in enumerate(POSITIONS)
            ]).arrange(RIGHT, buff=0.26).move_to([0, 1.43, 0])
            group = VGroup(*rows(active, 3.86, 0.68)).arrange(DOWN, buff=0.08)
            return VGroup(tabs, group.move_to([0, 0.02, 0]))
        columns = VGroup()
        for index, name in enumerate(POSITIONS):
            x = (index - 1) * 4.14
            heading = label(name, 33, ACCENT if index == active else INK)
            stack = VGroup(*rows(index, 3.94, 0.78)).arrange(DOWN, buff=0.10)
            columns.add(heading.move_to([x, 1.12, 0]), stack.move_to([x, -0.49, 0]))
        return columns


class B03MOVE(PositionScene):
    beat_id = "B03MOVE"
    cues = (0, 0.26, 0.37, 0.43, 0.54)

    def body(self, phase):
        def rows(index, width, height):
            log = [PACKED, SIGNED]
            log.insert(index, GATE)
            return [log_row(item, width, height, 26, item == GATE) for item in log]

        active = (1, 0, 1, 2, 2)[phase]
        deadline = label("Deadline · noon", 27 if self.portrait else 33)
        question = label(QUESTION, 28 if self.portrait else 36)
        group = VGroup(
            deadline.move_to([0, 1.99 if self.portrait else 1.75, 0]),
            self.compare(active, rows),
            question.move_to([0, -1.59 if self.portrait else -2.22, 0]),
        )
        if phase == 4:
            answer = label("Correct answer · yes", 28 if self.portrait else 34, ACCENT)
            group.add(answer.move_to([0, -2.23 if self.portrait else -2.89, 0]))
        return group


class B04STUDY(PositionScene):
    beat_id = "B04STUDY"
    title = "Document questions"
    cues = (0, 0.39, 0.49, 0.59)

    def body(self, phase):
        def rows(index, width, height):
            pages = []
            for position in range(3):
                if position == index:
                    answer = label("Answer", 29, CREAM)
                    page = VGroup(panel(width, height, ACCENT), answer)
                else:
                    line_width = 1.75 if position < index else 2.14
                    lines = VGroup(rule(2.70, 0.07, INK), rule(line_width, -0.07, INK))
                    lines[1].align_to(lines[0], -RIGHT)
                    page = VGroup(panel(width, height), lines)
                pages.append(page)
            return pages

        source = label("Liu et al. · TACL", 27 if self.portrait else 32)
        group = VGroup(
            source.move_to([0, 1.99 if self.portrait else 1.75, 0]),
            self.compare(min(phase, 2), rows),
        )
        if phase == 3:
            finding = label(
                "Accuracy was often\nhigher at the ends" if self.portrait
                else "Accuracy was often higher at the ends",
                28 if self.portrait else 39, ACCENT,
            )
            group.add(finding.move_to([0, -1.95 if self.portrait else -2.56, 0]))
        return group


def calendar():
    outline = RoundedRectangle(
        width=0.54, height=0.48, corner_radius=0.055,
        stroke_color=ACCENT, stroke_width=3.5, fill_color=CREAM, fill_opacity=1,
    )
    ticks = VGroup(*[
        Line([x, 0.18, 0], [x, 0.31, 0], color=ACCENT, stroke_width=4)
        for x in (-0.14, 0.14)
    ])
    return VGroup(outline, rule(0.52, 0.09), ticks, Dot([0, -0.07, 0], radius=0.073, color=ACCENT))


def message(repeat, portrait):
    """Two matching messages; the repeated calendar represents the same known date."""
    width, height = (3.86, 1.06) if portrait else (5.96, 2.22)
    group = VGroup(panel(width, height))
    left = 0.14 - width / 2
    for i, fraction in enumerate((0.81, 1.0, 0.62)):
        length = (width - 1.95) * fraction
        y = (1 - i) * height * 0.18
        group.add(rule(length, y, MUTED).shift((left + length / 2) * RIGHT))
    for i in range(2 if repeat else 1):
        icon = calendar().scale(1.00 if portrait else 1.33)
        x = width / 2 - (1.35 if portrait else 1.45) + i * (0.79 if portrait else 0.91)
        group.add(icon.move_to([x, 0, 0]))
    return group


class B05TAKEAWAY(TopicScene):
    beat_id = "B05TAKEAWAY"
    title = "Relief Dispatch"
    cues = (0, 0.39, 0.54)

    def body(self, phase):
        p = self.portrait
        subtitle = label("A test to run", 28 if p else 34)
        instruction = label("Repeat a known date", 27 if p else 39)
        original = message(False, p)
        reminder = message(phase >= 1, p)
        pair = VGroup(original, reminder).arrange(DOWN if p else RIGHT, buff=0.13 if p else 0.28)
        group = VGroup(
            subtitle.move_to([0, 1.95 if p else 1.63, 0]),
            pair.move_to([0, 0.48 if p else 0, 0]),
            instruction.move_to([0, -1.06 if p else -1.77, 0]),
        )
        if phase == 2:
            question = label("Does the decision\nchange?" if p else "Does the decision change?",
                             31 if p else 42, ACCENT)
            group.add(question.move_to([0, -2.02 if p else -2.65, 0]))
        return group
