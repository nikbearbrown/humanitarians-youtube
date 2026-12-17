"""Episode-owned native silent credit. No toolkit source is modified."""
from manim import *

INK = "#3D3929"
CREAM = "#F2F0E9"
ACCENT = "#D97757"
FONT = "EB Garamond"
UNIT = 1.0

def text(value, size=36, color=INK):
    return Text(value, font=FONT, font_size=size * UNIT, color=color)

def fit(mobject, width):
    if mobject.width > width * UNIT:
        mobject.scale_to_fit_width(width * UNIT)
    return mobject

class B99CREDIT_Diagram(Scene):
    def construct(self):
        global UNIT
        portrait = config.pixel_height > config.pixel_width
        UNIT = .5625 if portrait else 1.0
        config.frame_width = 4.5 if portrait else 14.222222
        config.frame_height = 8
        self.camera.frame_width = config.frame_width
        self.camera.frame_height = config.frame_height
        self.camera.background_color = CREAM
        # A native framed poster: full presenter and channel credit, no sparse exemption.
        panel = RoundedRectangle(
            width=3.78 if portrait else 12.30,
            height=6.45 if portrait else 5.80,
            corner_radius=.24,
            stroke_color=INK,
            stroke_width=4,
            fill_color="#E6E3D9",
            fill_opacity=1,
        )
        width = 5.9 if portrait else 10.7
        lines = ["Poojith K.", "Humanitarians AI", "@HumanitariansAI"]
        offsets = [1.88, 0, -1.88] if portrait else [1.75, 0, -1.75]
        labels = [
            fit(text(line, 152 if portrait else 140), width).move_to(
                panel.get_center() + UP * offset)
            for line, offset in zip(lines, offsets)
        ]
        half_rule = 1.35 if portrait else 4.9
        rule_offsets = [.94, -.94] if portrait else [.875, -.875]
        rules = [
            Line(panel.get_center() + UP * offset + LEFT * half_rule,
                 panel.get_center() + UP * offset + RIGHT * half_rule,
                 color=ACCENT, stroke_width=2)
            for offset in rule_offsets
        ]
        self.add(panel, *labels, *rules)
        self.wait(3)
