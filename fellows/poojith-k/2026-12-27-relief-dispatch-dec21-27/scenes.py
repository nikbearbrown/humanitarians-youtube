"""Relief Dispatch. Landscape and portrait share the copy and the production clock."""

import json
from math import inf, nextafter
from pathlib import Path

from manim import (
    BOLD, DOWN, RIGHT, UP, Circle, Dot, Line, RoundedRectangle, Scene, Text,
    VGroup, VMobject, config,
)

FPS = 24
CREAM = "#FAF9F5"
PANEL = "#EEEAE0"
INK = "#3D3929"
ACCENT = "#98442C"


def outline(*points):
    stroke = VMobject(stroke_color=ACCENT, stroke_width=5, fill_opacity=0)
    return stroke.set_points_as_corners([[x, y, 0] for x, y in points])


def ring(x=0, y=0, radius=0.47):
    return Circle(radius=radius, color=ACCENT, stroke_width=5).move_to([x, y, 0])


def box(width, height, x=0, y=0):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.06,
        stroke_color=ACCENT, stroke_width=5, fill_opacity=0,
    ).move_to([x, y, 0])


def road():
    return VGroup(
        outline((-0.60, -0.42), (-0.18, 0.42)),
        outline((0.60, -0.42), (0.18, 0.42)),
        outline((0, -0.42), (0, -0.16)),
        outline((0, 0.04), (0, 0.20)),
        outline((0, 0.30), (0, 0.42)),
    )


def truck():
    return VGroup(
        box(0.78, 0.56, -0.25, 0.09),
        outline((0.14, 0.21), (0.45, 0.21), (0.64, 0), (0.64, -0.19), (0.14, -0.19)),
        ring(-0.39, -0.30, 0.11), ring(0.39, -0.30, 0.11),
    )


def depot():
    return VGroup(
        outline((-0.60, 0.12), (0, 0.47), (0.60, 0.12)),
        outline((-0.50, 0.15), (-0.50, -0.44), (0.50, -0.44), (0.50, 0.15)),
        box(0.60, 0.46, 0, -0.21),
        outline((-0.30, -0.16), (0.30, -0.16)),
    )


def stop():
    return VGroup(ring(), box(0.36, 0.36))


def hourglass():
    return VGroup(
        outline((-0.36, 0.44), (0.36, 0.44)),
        outline((-0.36, -0.44), (0.36, -0.44)),
        outline((-0.28, 0.44), (-0.28, 0.26), (0.28, -0.26), (0.28, -0.44)),
        outline((0.28, 0.44), (0.28, 0.26), (-0.28, -0.26), (-0.28, -0.44)),
    )


def history():
    lines = [outline((-0.20, y), (0.20, y)) for y in (0.18, 0, -0.18)]
    return VGroup(box(0.75, 0.94), *lines)


def status():
    return VGroup(ring(), outline((-0.23, 0), (-0.07, -0.16), (0.24, 0.18)))


def calendar():
    return VGroup(
        box(1.0, 0.80, 0, -0.05),
        outline((-0.50, 0.12), (0.50, 0.12)),
        outline((-0.25, 0.46), (-0.25, 0.24)),
        outline((0.25, 0.46), (0.25, 0.24)),
        *[Dot([x, -0.15, 0], radius=0.05, color=ACCENT) for x in (-0.25, 0, 0.25)],
    )


class ProjectScene(Scene):
    """The only timing input is the measured, frame-aligned beat in the sheet."""

    def construct(self):
        self.portrait = config.pixel_height > config.pixel_width
        config.frame_width = self.camera.frame_width = 4.5 if self.portrait else 128 / 9
        config.frame_height = self.camera.frame_height = 8
        self.camera.background_color = CREAM
        source = Path(__file__).with_name("beat_sheet.json")
        sheet = json.loads(source.read_text(encoding="utf-8"))
        if sheet["metadata"]["week_label"] != "Dec 21–27":
            raise ValueError("Unexpected episode week")
        beat = next(b for b in sheet["beats"] if b["beat_id"] == self.beat_id)
        duration = beat.get("render_duration_s") or beat["actual_duration_s"]
        frames = round(duration * FPS)
        if frames < 1 or abs(duration * FPS - frames) > 0.001:
            raise ValueError("Expected a positive 24 fps frame clock")
        captions = beat["shot"]["on_screen_text"]
        for index, start in enumerate(self.cues):
            end = self.cues[index + 1] if index + 1 < len(self.cues) else 1
            count = round(end * frames) - round(start * frames)
            view = self.layout(captions, index)
            self.add(view)
            self.wait(nextafter(count / FPS, inf), frozen_frame=True)
            self.remove(view)

    @property
    def width_limit(self):
        return 3.84 if self.portrait else 12.24

    def text(self, phrase, size, width, color=INK):
        def label(line):
            return Text(
                line, font="Lato", font_size=size, color=color, weight=BOLD,
                disable_ligatures=True,
            )

        natural_breaks = {
            "Can everything line up?": ("Can everything", "line up?"),
            "Can waiting still work?": ("Can waiting", "still work?"),
            "The road will reopen": ("The road", "will reopen"),
            "When should an agent stop?": ("When should an", "agent stop?"),
            "Results are internal for now": ("Results are", "internal for now"),
        }
        lines = [label(phrase)]
        if lines[0].width > width:
            if phrase in natural_breaks:
                lines = [label(line) for line in natural_breaks[phrase]]
            else:
                lines = []
                current = ""
                for word in phrase.split():
                    candidate = (current + " " + word).strip()
                    if current and label(candidate).width > width:
                        lines.append(label(current))
                        current = word
                    else:
                        current = candidate
                lines.append(label(current))
        result = VGroup(*lines).arrange(DOWN, buff=0.09)
        if result.width > width + 0.001:
            raise ValueError("Caption exceeds the available line width")
        return result

    def header(self, title):
        date = self.text("Dec 21–27", 28 if self.portrait else 32, self.width_limit, ACCENT)
        headline = self.text(title, 35 if self.portrait else 52, self.width_limit)
        heading = VGroup(date, headline).arrange(DOWN, buff=0.19)
        heading.move_to([0, 3.34, 0], aligned_edge=UP)
        y = -2.74 if self.portrait else -3.27
        half = self.width_limit / 2
        rule = Line([-half, y, 0], [half, y, 0], color=ACCENT, stroke_width=4)
        return VGroup(heading, rule)

    def panel(self, width, height):
        return RoundedRectangle(
            width=width, height=height, corner_radius=0.13,
            stroke_width=0, fill_color=PANEL, fill_opacity=1,
        )

    def question(self, caption):
        words = self.text(caption, 30 if self.portrait else 43, self.width_limit, ACCENT)
        return words.move_to([0, -2.08 if self.portrait else -2.53, 0])

    def illustrated_cards(self, labels, icons, visible):
        pair = len(labels) == 2
        gap = 0.115 if self.portrait else 0.25
        if self.portrait:
            width = self.width_limit
            height = 2.12 if pair else 1.02
        else:
            width = (self.width_limit - gap * (len(labels) - 1)) / len(labels)
            height = 4.40 if pair else 3.12
        cards = VGroup()
        for i, (caption, symbol) in enumerate(zip(labels, icons, strict=True)):
            icon = symbol()
            if self.portrait and not pair:
                icon.scale_to_fit_width(0.54)
                icon.move_to([-1.44, 0, 0])
                label = self.text(caption, 27, 2.73)
                label.move_to([0.38, 0, 0])
                if label.height > height - 0.09:
                    raise ValueError("Portrait label exceeds its panel")
            else:
                icon.scale_to_fit_height(0.57 if self.portrait else 0.94)
                size = 31 if self.portrait else (40 if pair else 35)
                label = self.text(caption, size, width - 0.27)
                content = VGroup(icon, label).arrange(DOWN, buff=0.19 if self.portrait else 0.32)
                content.move_to([0, 0, 0])
                if content.height > height - 0.12:
                    raise ValueError("Icon and caption exceed the panel")
            if i >= visible:
                icon.move_to([0, 0, 0])
            card = VGroup(self.panel(width, height), icon)
            if i < visible:
                card.add(label)
            cards.add(card)
        center = -0.22 if pair else 0.15
        return cards.arrange(DOWN if self.portrait else RIGHT, buff=gap).move_to([0, center, 0])


class B01CHECK(ProjectScene):
    beat_id = "B01CHECK"
    cues = (0, 0.40, 0.50, 0.66)

    def layout(self, captions, phase):
        title, usual, modified, question = captions
        view = self.header(title)
        gap = 0.15 if self.portrait else 0.27
        width = self.width_limit if self.portrait else (self.width_limit - gap) / 2
        height = 1.49 if self.portrait else 3.16
        cards = VGroup()
        for index, phrase in enumerate((usual, modified)):
            tool, detail = phrase.split(" · ")
            label = self.text(tool, 30 if self.portrait else 42, width - 0.24)
            card = VGroup(self.panel(width, height), label)
            if phase > index:
                note = self.text(detail, 29 if self.portrait else 37, width - 0.24, ACCENT)
                separator = Dot(radius=0.035 if self.portrait else 0.055, color=ACCENT)
                group = VGroup(label, separator, note).arrange(
                    DOWN, buff=0.10 if self.portrait else 0.21,
                )
                group.move_to([0, 0, 0])
                card.add(separator, note)
            cards.add(card)
        view.add(cards.arrange(DOWN if self.portrait else RIGHT, buff=gap).move_to([0, 0.12, 0]))
        if phase == 3:
            view.add(self.question(question))
        return view


class B02SCREEN(ProjectScene):
    beat_id = "B02SCREEN"
    cues = (0, 0.29, 0.42, 0.56)

    def layout(self, captions, phase):
        view = self.header("Relief Dispatch")
        view.add(self.illustrated_cards(captions[:3], (road, truck, depot), phase + 1))
        if phase == 3:
            view.add(self.question(captions[3]))
        return view


class B03RESEARCH(ProjectScene):
    beat_id = "B03RESEARCH"
    cues = (0, 0.48)

    def layout(self, captions, phase):
        view = self.header("Relief Dispatch")
        view.add(self.illustrated_cards(captions, (stop, hourglass), phase + 1))
        return view


class B04REPLAY(ProjectScene):
    beat_id = "B04REPLAY"
    cues = (0, 0.17, 0.49, 0.56, 0.61, 0.72)

    def layout(self, captions, phase):
        notice, title, original, fresh, reminder, question = captions
        if phase == 0:
            view = self.header("Relief Dispatch")
            label = self.text(notice, 34 if self.portrait else 48, self.width_limit - 0.40)
            panel = self.panel(self.width_limit, 2.45 if self.portrait else 3.16)
            view.add(VGroup(panel, label).move_to([0, -0.14, 0]))
            return view
        view = self.header(title)
        view.add(self.illustrated_cards(
            [original, fresh, reminder], (history, status, calendar), phase - 1,
        ))
        if phase == 5:
            view.add(self.question(question))
        return view
