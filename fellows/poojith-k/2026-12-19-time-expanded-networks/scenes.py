"""Time-expanded network diagrams with native portrait and landscape layouts.

A and B hold three units each at time zero. N is North and S is South.
Three independent scheduled trips are the only depot-to-shelter edges.
"""

import json
from pathlib import Path

import numpy as np
from manim import (
    Arrow, BOLD, DOWN, LEFT, RIGHT, UP, RoundedRectangle,
    Scene, Text, VGroup, Line, config,
)

CREAM = "#FAF9F5"
INK = "#3D3929"
SOFT = "#625D50"
PANEL = "#EEEAE0"
ACCENT = "#98442C"
TRIP = "#98442C"
FLOW = "#365B79"
DEPOT = "#F8ECE8"
SHELTER = "#E8F2E6"
MUTED = "#A6A092"
FPS = 24
PLACES = ("A", "B", "N", "S")
TRIPS = (("A0", "N1", 2), ("A0", "S1", 1), ("B1", "S2", 2))
PLAN = {("A0", "N1"): 2, ("A0", "S1"): 1, ("B1", "S2"): 2}
WAIT_FLOW = {("B0", "B1"): 2, ("S1", "S2"): 1}


class NetworkScene(Scene):
    beat_id = ""
    title = ""
    portrait_title = ""
    stage = 1

    def label(self, text, size=28, color=INK, bold=False):
        return Text(
            text, font="Lato", font_size=size, color=color,
            weight=BOLD if bold else "NORMAL", disable_ligatures=True,
        )

    def wrapped(self, phrase, width, size=29, color=INK, bold=False):
        lines = []
        words = ""
        for word in phrase.split():
            candidate = (words + " " + word).strip()
            if words and self.label(candidate, size, color, bold).width > width:
                lines.append(self.label(words, size, color, bold))
                words = word
            else:
                words = candidate
        if words:
            lines.append(self.label(words, size, color, bold))
        result = VGroup(*lines).arrange(DOWN, buff=0.08)
        if result.width > width + 0.001:
            raise ValueError("Text exceeds the native layout width")
        return result

    def box(self, name, point, fill=PANEL, small=False):
        width = 0.57 if self.portrait else 0.90
        height = 0.45 if self.portrait else 0.57
        text = self.label(name, 26 if self.portrait else 32, bold=True)
        if text.width > width - 0.08:
            raise ValueError("Node label exceeds its box")
        rectangle = RoundedRectangle(
            width=width, height=height, corner_radius=0.06,
            fill_color=fill, fill_opacity=1, stroke_width=0,
        )
        result = VGroup(rectangle, text).move_to(point)
        self.text_objects.append(text)
        return result

    def arrow(self, start, end, color=MUTED, width=2.5, bend=None):
        a, b = self.positions[start], self.positions[end]
        vector = b - a
        distance = np.linalg.norm(vector)
        # Leave a visible gap between the arrow geometry and every node box.
        half_width = 0.285 if self.portrait else 0.45
        half_height = 0.225 if self.portrait else 0.285
        unit = vector / distance
        bounds = [
            half_width / abs(unit[0]) if abs(unit[0]) > 1e-8 else float("inf"),
            half_height / abs(unit[1]) if abs(unit[1]) > 1e-8 else float("inf"),
        ]
        inset = min(bounds) + 0.09
        return Arrow(
            a + unit * inset, b - unit * inset, buff=0,
            color=color, stroke_width=width,
            max_tip_length_to_length_ratio=0.12,
            max_stroke_width_to_length_ratio=4,
        )

    def pill(self, value, point, color=ACCENT):
        text = self.label(str(value), 25 if self.portrait else 31, color, True)
        backing = RoundedRectangle(
            width=text.width + 0.16, height=text.height + 0.12,
            corner_radius=0.05, stroke_width=0, fill_color=CREAM,
            fill_opacity=1,
        )
        self.text_objects.append(text)
        return VGroup(backing, text).move_to(point)

    def build_visuals(self, portrait, plan_steps=3):
        self.portrait = portrait
        self.text_objects = []
        width = 4.5 if portrait else 128 / 9
        content_width = 3.82 if portrait else 12.25

        title = self.wrapped(
            self.portrait_title if portrait and self.portrait_title else self.title,
            content_width, 37 if portrait else 48, INK, True,
        ).move_to([0, 3.02 if portrait else 3.24, 0])
        kicker = self.label("TIME + PLACE" if portrait else "TIME-EXPANDED NETWORK", 24 if portrait else 27, ACCENT, True)
        kicker.move_to([0, 3.72, 0])
        self.text_objects.extend(list(title))
        self.text_objects.append(kicker)
        self.positions = {}
        time_labels = VGroup()
        if portrait:
            time_y = (1.65, 0.05, -1.55)
            place_x = (-1.47, -0.49, 0.49, 1.47)
            for t, y in enumerate(time_y):
                time_text = self.label(f"Time {t}", 25, bold=True).move_to([-1.28 if t else 0, y + 0.58, 0])
                time_labels.add(time_text)
                self.text_objects.append(time_text)
                for place, x in zip(PLACES, place_x):
                    self.positions[f"{place}{t}"] = np.array([x, y, 0.0])
            self.positions["s"] = np.array([-1.75, 2.38, 0.0])
            self.positions["t"] = np.array([1.47, -2.28, 0.0])
        else:
            time_x = (-3.45, 0.0, 3.45)
            place_y = (1.65, 0.55, -0.55, -1.65)
            for t, x in enumerate(time_x):
                time_text = self.label(f"Time {t}", 32, bold=True).move_to([x, 2.30, 0])
                time_labels.add(time_text)
                self.text_objects.append(time_text)
                for place, y in zip(PLACES, place_y):
                    self.positions[f"{place}{t}"] = np.array([x, y, 0.0])
            self.positions["s"] = np.array([-5.45, 1.10, 0.0])
            self.positions["t"] = np.array([5.45, -1.10, 0.0])

        nodes = VGroup()
        for t in range(3):
            for place in PLACES:
                fill = DEPOT if self.stage >= 4 and place in ("A", "B") else SHELTER if self.stage >= 4 else PANEL
                nodes.add(self.box(f"{place}{t}", self.positions[f"{place}{t}"], fill))
        if self.stage >= 2:
            nodes.add(self.box("s", self.positions["s"], DEPOT))
            nodes.add(self.box("t", self.positions["t"], SHELTER))

        waits = VGroup()
        active_waits = VGroup()
        for place in PLACES:
            for time in (0, 1):
                a, b = f"{place}{time}", f"{place}{time + 1}"
                wait_order = {"S1": 2, "B0": 3}
                if (a, b) in WAIT_FLOW and (
                    (self.stage == 1 and a == "B0") or
                    (self.stage == 3 and plan_steps >= wait_order[a])
                ):
                    active_waits.add(self.arrow(a, b, FLOW, 5))
                else:
                    waits.add(self.arrow(a, b))
        trips = VGroup()
        annotations = VGroup()
        if self.stage == 1:
            trips.add(self.arrow("A0", "N1", TRIP, 4))
        if self.stage >= 2:
            for step, (a, b, capacity) in enumerate(TRIPS, 1):
                color = TRIP if self.stage != 3 else (FLOW if step <= plan_steps else MUTED)
                trips.add(self.arrow(a, b, color, 5))
                middle = (self.positions[a] + self.positions[b]) / 2
                if portrait:
                    offset = np.array([0.17 if b == "N1" else -0.05, 0.18 if b == "N1" else -0.05, 0.0])
                else:
                    offset = np.array([0, 0.18 if b != "S1" else -0.18, 0.0])
                annotations.add(self.pill(capacity, middle + offset, color))

            support_edges = (("s", "A0", 3), ("s", "B0", 3), ("N1", "t", 3), ("S2", "t", 3))
            for a, b, capacity in support_edges:
                if portrait and a == "N1":
                    # Route the deadline edge around South's copies without a join.
                    start = self.positions["N1"] + np.array([0.30, 0.30, 0.0])
                    corner = np.array([1.98, 0.45, 0.0])
                    lower = np.array([1.98, -2.28, 0.0])
                    finish = self.positions["t"] + np.array([0.38, 0.0, 0.0])
                    support = VGroup(
                        Line(start, corner, color=MUTED, stroke_width=2.0),
                        Line(corner, lower, color=MUTED, stroke_width=2.0),
                        Arrow(lower, finish, buff=0, color=MUTED,
                              stroke_width=2.0, max_tip_length_to_length_ratio=0.25),
                    )
                else:
                    support = self.arrow(a, b, MUTED, 2.0)
                trips.add(support)
                # Supply and deadline limits are stated in the separate key below.
            if self.stage == 3:
                for (a, b), flow in WAIT_FLOW.items():
                    if plan_steps < {"S1": 2, "B0": 3}[a]:
                        continue
                    middle = (self.positions[a] + self.positions[b]) / 2
                    offset = (np.array([-0.17, 0.38, 0.0]) if a == "B0" else np.array([-0.30, 0.37, 0.0])) if portrait else (np.array([-0.50, -0.40, 0.0]) if a == "B0" else np.array([0, 0.20, 0.0]))
                    annotations.add(self.pill(flow, middle + offset, FLOW))

        key = self.wrapped(
            "1 unit left at Depot B." if self.stage == 3 and plan_steps == 3
            else "A, B: depots. N: North. S: South.",
            content_width, 20 if portrait else 30, SOFT,
        ).move_to([0, -2.70 if portrait else -2.49, 0])
        self.text_objects.extend(list(key))
        if self.stage == 1:
            summary = "Wait arrows keep units in place."
        elif self.stage == 2:
            summary = "Supply: 3 each. Limits: N1 = 3; S2 = 3."
        elif self.stage == 3:
            summary = (
                "A sends 2 to North.",
                "A sends 1 to South.",
                "North 2 + South 3 = 5 delivered.",
            )[plan_steps - 1]
        elif self.stage == 4:
            summary = "Across the cut: 2 + 1 + 2 = 5."
        else:
            summary = "Plan = 5. Cut limit = 5. Best = 5."
        caption = self.wrapped(summary, content_width, 24 if portrait else 37, INK, True)
        caption.move_to([0, -3.50 if portrait else -3.20, 0])
        self.text_objects.extend(list(caption))
        objects = VGroup(kicker, title, time_labels, waits, active_waits, trips, nodes, annotations, key, caption)
        # Fit each independently authored layout to its native review safe area.
        if portrait:
            scale = min(6.20 / objects.height, 3.85 / objects.width)
            objects.scale(scale).move_to([0, 0.30, 0])
        else:
            scale = min(6.90 / objects.height, 12.50 / objects.width)
            objects.scale(scale).move_to([0, 0, 0])
        return objects

    def duration_frames(self):
        sheet = json.loads(Path(__file__).with_name("beat_sheet.json").read_text(encoding="utf-8"))
        beat = next(b for b in sheet["beats"] if b["beat_id"] == self.beat_id)
        seconds = beat.get("render_duration_s") or beat.get("actual_duration_s")
        if not isinstance(seconds, (int, float)) or seconds <= 0:
            raise ValueError(f"{self.beat_id}: a positive measured duration is required")
        frames = round(seconds * FPS)
        if abs(seconds * FPS - frames) > 0.001:
            raise ValueError(f"{self.beat_id}: duration must align to the 24 fps clock")
        return frames

    def construct(self):
        portrait = config.pixel_height > config.pixel_width
        width = 4.5 if portrait else 128 / 9
        config.frame_width, config.frame_height = width, 8
        self.camera.frame_width, self.camera.frame_height = width, 8
        self.camera.background_color = CREAM
        frames = self.duration_frames()
        if self.stage != 3:
            self.add(self.build_visuals(portrait))
            self.wait((frames + 0.0001) / FPS, frozen_frame=True)
            return
        transitions = (0, round(frames * 0.15), round(frames * 0.37), frames)
        for phase, (start, end) in enumerate(zip(transitions, transitions[1:]), 1):
            view = self.build_visuals(portrait, phase)
            self.add(view)
            self.wait((end - start + 0.0001) / FPS, frozen_frame=True)
            self.remove(view)


class B01LAYERS(NetworkScene):
    beat_id = "B01LAYERS"
    title = "Copy each place at each time"
    portrait_title = "Places through time"
    stage = 1


class B02CAPS(NetworkScene):
    beat_id = "B02CAPS"
    title = "Give each trip a capacity"
    portrait_title = "Three scheduled trips"
    stage = 2


class B03PLAN(NetworkScene):
    beat_id = "B03PLAN"
    title = "A feasible plan delivers five"
    portrait_title = "Deliver five units"
    stage = 3


class B04CUT(NetworkScene):
    beat_id = "B04CUT"
    title = "The three trips cross this cut"
    portrait_title = "A cut limits delivery"
    stage = 4


class B05TAKEAWAY(NetworkScene):
    beat_id = "B05TAKEAWAY"
    title = "A matching plan and limit prove the best"
    portrait_title = "Five is best possible"
    stage = 5
