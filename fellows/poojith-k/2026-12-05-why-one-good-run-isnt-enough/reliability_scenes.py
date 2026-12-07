"""Original body scenes for native 4K landscape and portrait.

Each scene uses the final frame-aligned duration from its adjacent beat sheet.
The two aspect ratios use separate layout geometry.
"""

import json
from itertools import combinations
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


RUN_SCORES = (100, 100, 100, 100, 0)
SECOND_AGENT_SCORES = (80, 80, 80, 80, 80)
RUN_PAIRS = tuple(combinations(range(1, len(RUN_SCORES) + 1), 2))


def both_pass(pair):
    return all(RUN_SCORES[index - 1] == 100 for index in pair)


class TopicScene(EpisodeScene):
    kicker = "INVENTED EXAMPLE"


class B01TRIES_Diagram(TopicScene):
    beat_id = "B01TRIES"
    title = "Five tries at one task"

    def body(self):
        cards = []
        for number, score in enumerate(RUN_SCORES, start=1):
            passed = score == 100
            fill = "#E8F2E6" if passed else "#F8ECE8"
            verdict = "Pass" if passed else "Miss"
            color = PASS_INK if passed else MISS_INK
            if self.portrait:
                panel = self.panel(self.content_width, 0.66, fill)
                label = self.line(f"TRY {number}", 29, True)
                label.move_to(panel.get_left() + RIGHT * 0.18, aligned_edge=LEFT)
                count = self.line(str(score), 38, True)
                status = self.line(verdict, 30, True, color)
                status.move_to(panel.get_right() + LEFT * 0.18, aligned_edge=RIGHT)
                cards.append(VGroup(panel, label, count, status))
            else:
                width = (self.content_width - 0.8) / 5
                cards.append(self.card(width, 3.55, f"TRY {number}", str(score), verdict, fill))
        if self.portrait:
            rows = VGroup(*cards).arrange(DOWN, buff=0.13).move_to([0, 0.04, 0])
            summary_y = -2.29
        else:
            rows = VGroup(*cards).arrange(RIGHT, buff=0.2).move_to([0, -0.15, 0])
            summary_y = -2.77
        summary = self.wrapped("4 of 5 runs pass", self.content_width, 36, True)
        summary.move_to([0, summary_y, 0])
        return self.finish(VGroup(rows, summary))


class B02SCORES_Diagram(TopicScene):
    beat_id = "B02SCORES"
    title = "Same average, different runs"

    def score_card(self, width, height, agent, scores):
        panel = self.panel(width, height)
        points = "   ".join(str(score) for score in scores)
        if self.portrait:
            points = "4 x 100, 0" if scores == RUN_SCORES else "5 x 80"
        mean = sum(scores) // len(scores)
        labels = VGroup(
            self.line(agent, 34, True, ACCENT),
            self.wrapped(points, width - 0.28, 34, True),
            self.wrapped(f"Mean {mean}  Min {min(scores)}" if self.portrait else f"Mean {mean}   |   Min {min(scores)}", width - 0.28, 29 if self.portrait else 30, True),
        ).arrange(DOWN, buff=0.13)
        if labels.height > height - 0.13:
            raise ValueError("Score card overflow")
        return VGroup(panel, labels)

    def body(self):
        gap = 0.22
        width = self.content_width if self.portrait else (self.content_width - gap) / 2
        height = 1.66 if self.portrait else 3.66
        score_cards = VGroup(
            self.score_card(width, height, "Agent A", RUN_SCORES),
            self.score_card(width, height, "Agent B", SECOND_AGENT_SCORES),
        ).arrange(DOWN if self.portrait else RIGHT, buff=gap)
        score_cards.move_to([0, 0.02 if self.portrait else -0.13, 0])
        condition = self.wrapped("A pass requires a score of 100", self.content_width, 31)
        condition.move_to([0, -2.25 if self.portrait else -2.86, 0])
        return self.finish(VGroup(score_cards, condition))


class B03PASSK_Diagram(EpisodeScene):
    beat_id = "B03PASSK"
    title = "Two questions about repeat trials"
    portrait_title = "Every try or any try?"
    kicker = "TAU BENCH 2024"

    def body(self):
        cards = self.stack_cards([
            ("pass^k", "Every try passes", "Pass-hat-k", PASS_FILL),
            ("pass@k", "At least one passes", "Pass-at-k", PANEL),
        ])
        return self.finish(cards)


class B04PAIRS_Diagram(TopicScene):
    beat_id = "B04PAIRS"
    title = "Count the successful pairs"

    def body(self):
        columns = 2 if self.portrait else 5
        gap = 0.12 if self.portrait else 0.20
        width = (self.content_width - (columns - 1) * gap) / columns
        height = 0.57 if self.portrait else 1.10
        cards = []
        for pair in RUN_PAIRS:
            passed = both_pass(pair)
            fill = PASS_FILL if passed else MISS_FILL
            color = PASS_INK if passed else MISS_INK
            panel = self.panel(width, height, fill)
            pair_text = self.line(f"{pair[0]}+{pair[1]}", 30, True)
            status = self.line("PASS" if passed else "MISS", 25, True, color)
            if self.portrait:
                group = VGroup(pair_text, status).arrange(RIGHT, buff=0.12)
            else:
                group = VGroup(pair_text, status).arrange(DOWN, buff=0.1)
            if group.width > width - 0.12 or group.height > height - 0.08:
                raise ValueError("Pair label exceeds allocated card")
            cards.append(VGroup(panel, group))
        rows = [
            VGroup(*cards[start:start + columns]).arrange(RIGHT, buff=gap)
            for start in range(0, len(cards), columns)
        ]
        table = VGroup(*rows).arrange(DOWN, buff=gap).move_to([0, 0.10 if self.portrait else 0.14, 0])
        passing = sum(both_pass(pair) for pair in RUN_PAIRS)
        if self.portrait:
            summary = VGroup(
                self.line(f"{passing} of {len(RUN_PAIRS)} pairs: 60%", 32, True),
                self.line("Single tries: 80%", 29),
            ).arrange(DOWN, buff=0.10).move_to([0, -2.24, 0])
        else:
            summary = self.line(
                f"{passing} of {len(RUN_PAIRS)} pairs: 60%     |     Single tries: 80%",
                40, True,
            ).move_to([0, -2.25, 0])
        return self.finish(VGroup(table, summary))


class B05TAKEAWAY_Diagram(EpisodeScene):
    beat_id = "B05TAKEAWAY"
    title = "Measure what repeats"
    kicker = "TAKEAWAY"

    def body(self):
        if self.portrait:
            return self.finish(self.stack_cards([
                ("Define a pass", "Repeat trials"),
                ("Report scores", "Mean and minimum"),
                ("Test reliability", "Count all-pass groups"),
            ]))
        return self.finish(self.stack_cards([
            ("Define a pass", "Repeat the same task"),
            ("Report the scores", "Average and observed minimum"),
            ("Test consistency", "Count groups where all pass"),
        ]))
