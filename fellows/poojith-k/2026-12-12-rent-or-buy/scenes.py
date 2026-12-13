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


RENT_COLOR = "#365B79"
BUY_COLOR = "#625D50"
RULE_COLOR = ACCENT
OPT_COLOR = "#3D683D"


class SkiScene(EpisodeScene):
    kicker = "SKI RENTAL"
    stage = 1

    def construct(self):
        self.portrait = config.pixel_height > config.pixel_width
        self.frame_width = 4.5 if self.portrait else 128 / 9
        self.content_width = 3.82 if self.portrait else 12.25
        config.frame_width = self.frame_width
        config.frame_height = 8
        self.camera.frame_width = self.frame_width
        self.camera.frame_height = 8
        self.camera.background_color = CREAM
        self.frame_count = self.duration_frames()
        self.duration = self.frame_count / FPS
        self.elapsed_frames = 0
        self.setup_chart()
        self.add(self.heading(), self.axes, self.axis_labels(), self.tick_labels())
        self.add(self.rent_path, self.buy_path)
        self.add(self.legend(include_rule=self.stage >= 2))
        self.animate_stage()
        self.hold_frames(self.frame_count - self.elapsed_frames)

    def setup_chart(self):
        width = 3.00 if self.portrait else 7.6
        height = 2.05 if self.portrait else 3.35
        self.axes = Axes(
            x_range=[0, 20, 5], y_range=[0, 220, 50],
            x_length=width, y_length=height,
            axis_config={"color": INK, "stroke_width": 2, "include_tip": False},
            x_axis_config={"include_ticks": False},
            y_axis_config={"include_ticks": False},
        ).move_to([0.25 if self.portrait else -1.25, -0.12 if self.portrait else -0.05, 0])
        self.rent_path = self.axes.plot_line_graph(
            [1, 20], [10, 200], add_vertex_dots=False,
            line_color=RENT_COLOR, stroke_width=5,
        )
        self.buy_path = self.axes.plot_line_graph(
            [1, 20], [100, 100], add_vertex_dots=False,
            line_color=BUY_COLOR, stroke_width=5,
        )
        self.rule_path = self.axes.plot_line_graph(
            [1, 9, 10, 10, 20], [10, 90, 90, 190, 190],
            add_vertex_dots=False, line_color=RULE_COLOR, stroke_width=7,
        )

    def axis_labels(self):
        cost = self.line("Total cost ($)", 25 if self.portrait else 31)
        cost.next_to(self.axes, UP, buff=0.08 if self.portrait else 0.14).align_to(self.axes, LEFT)
        days = self.line("Days skied", 26 if self.portrait else 32)
        days.next_to(self.axes, DOWN, buff=0.42)
        return VGroup(cost, days)

    def tick_labels(self):
        size = 24 if self.portrait else 29
        labels = VGroup()
        for x in (1, 5, 10, 15, 20):
            marker = Line(self.axes.c2p(x, 0), self.axes.c2p(x, 0) + DOWN * 0.06, color=INK)
            label = self.line(str(x), size).next_to(marker, DOWN, buff=0.06)
            labels.add(marker, label)
        for y in (0, 100, 190):
            marker = Line(self.axes.c2p(0, y), self.axes.c2p(0, y) + LEFT * 0.06, color=INK)
            label = self.line(str(y), size).next_to(marker, LEFT, buff=0.05)
            labels.add(marker, label)
        return labels

    def legend(self, include_rule):
        if self.portrait:
            items = [
                self.line("Rent", 24, True, RENT_COLOR),
                self.line("Buy", 24, True, BUY_COLOR),
            ]
            if include_rule:
                items.append(self.line("Day-10 rule", 24, True, RULE_COLOR))
            legend = VGroup(*items).arrange(RIGHT, buff=0.20)
            return legend.move_to([0, 1.58, 0])

        items = [
            self.line("Rent $10 / day", 31, True, RENT_COLOR),
            self.line("Buy $100", 31, True, BUY_COLOR),
        ]
        if include_rule:
            items.append(self.line("Day-10 rule", 31, True, RULE_COLOR))
        legend = VGroup(*items).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        return legend.move_to([4.5, 0.50, 0])

    def caption(self, message, color=INK):
        caption = self.wrapped(message, self.content_width, 29 if self.portrait else 36, True, color)
        caption.move_to([0, -2.36 if self.portrait else -3.17, 0])
        return caption

    def show(self, *objects, portion=0.09):
        count = round(max(0.125, min(2.0, self.duration * portion)) * FPS)
        self.animate_frames(count, *[Create(obj) for obj in objects])

    def animate_frames(self, count, *animations):
        # Cairo animation samples stop just before the end time.
        self.play(*animations, run_time=(count - 0.0001) / FPS)
        self.elapsed_frames += count

    def hold_frames(self, count):
        if count < 1:
            raise ValueError("Chart animation exceeds the beat clock")
        # Cairo static holds use an integer truncation of the frame count.
        self.wait((count + 0.0001) / FPS, frozen_frame=True)
        self.elapsed_frames += count

    def pause(self, portion):
        self.hold_frames(round(self.frame_count * portion))

    def marker(self, x, y, color=RULE_COLOR):
        return Dot(self.axes.c2p(x, y), color=color, radius=0.06 if self.portrait else 0.085)

    def animate_stage(self):
        if self.stage == 1:
            self.add(self.caption("Day 10: $100 either way"))
            self.pause(0.25)
            self.show(self.marker(10, 100, OPT_COLOR))
        elif self.stage == 2:
            self.add(self.caption("9 rentals + $100 = $190"))
            first = self.axes.plot_line_graph([1, 9], [10, 90], add_vertex_dots=False, line_color=RULE_COLOR, stroke_width=7)
            jump = self.axes.plot_line_graph([9, 10, 10, 20], [90, 90, 190, 190], add_vertex_dots=False, line_color=RULE_COLOR, stroke_width=7)
            self.show(first)
            self.show(self.marker(9, 90))
            self.pause(0.20)
            self.show(jump)
            self.show(self.marker(10, 190))
        elif self.stage == 3:
            self.add(self.rule_path, self.caption("$190 / $100 = 1.9"))
            comparison = DashedLine(self.axes.c2p(10, 100), self.axes.c2p(10, 190), color=RULE_COLOR, stroke_width=4)
            self.show(comparison, self.marker(10, 190), self.marker(10, 100, BUY_COLOR))
        elif self.stage == 4:
            self.add(self.rule_path)
            caption = self.caption("Buy day 9: $180 / $90 = 2")
            self.add(caption)
            self.show(self.marker(9, 180, "#78603F"))
            self.pause(0.15)
            note = self.caption("Buy day 11: $200 / $100 = 2")
            self.animate_frames(12, FadeOut(caption), FadeIn(note))
            self.show(self.marker(11, 200, "#6C4B75"))
        else:
            self.add(self.rule_path)
            self.add(self.caption("Largest ratio: rule cost / hindsight cost"))
            self.show(self.marker(10, 190), self.marker(10, 100, OPT_COLOR))


class B01HINDSIGHT(SkiScene):
    beat_id = "B01HINDSIGHT"
    title = "The cheapest choice in hindsight"
    portrait_title = "The hindsight cost"
    stage = 1


class B02RULE(SkiScene):
    beat_id = "B02RULE"
    title = "Rent nine days, buy on day ten"
    portrait_title = "Buy on day ten"
    stage = 2


class B03WORST(SkiScene):
    beat_id = "B03WORST"
    title = "The worst case is 1.9"
    stage = 3


class B04OPTIMAL(SkiScene):
    beat_id = "B04OPTIMAL"
    title = "Earlier or later can be worse"
    stage = 4


class B05TAKEAWAY(SkiScene):
    beat_id = "B05TAKEAWAY"
    title = "Compare across possible futures"
    portrait_title = "Judge the worst case"
    stage = 5
