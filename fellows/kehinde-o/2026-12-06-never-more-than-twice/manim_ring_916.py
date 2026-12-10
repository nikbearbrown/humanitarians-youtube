"""RingDance laid out natively for a 2160x3840 portrait frame.

Same animation and same chunk schedule as assets/manim_ring.py in
github.com/Kenny0bi/gradmesh (reduce-scatter: worker i sends chunk (i - step)
to worker i+1, which adds it; then the finished chunks circulate). Only the
layout changes: the ring sits at the top, the captions stack underneath, and
everything stays in the top three quarters of the frame, clear of the Shorts UI.

    manim -qk --format=mp4 manim_ring_916.py RingDance916
"""

import numpy as np
from manim import (
    config, Scene, VGroup, Circle, Square, Text, MathTex, ArcBetweenPoints,
    FadeIn, FadeOut, Create, MoveAlongPath, UP, DOWN, PI,
)

BG = "#0d1420"
INK = "#e7edf5"
FAINT = "#77839a"
GRID = "#243044"
COPPER = "#fb923c"
CYAN = "#22d3ee"
CHUNK_COLORS = ["#fb923c", "#22d3ee", "#a78bfa", "#4ade80"]

config.background_color = BG
config.pixel_width = 2160
config.pixel_height = 3840
config.frame_width = 8.0
config.frame_height = 8.0 * 3840 / 2160   # 14.22 units tall
MONO = "Menlo"

R_RING = 1.85
R_CHUNK = 0.55
CENTER = UP * 2.0


def worker_pos(i, n=4):
    ang = PI / 2 - 2 * PI * i / n
    return np.array([R_RING * np.cos(ang), R_RING * np.sin(ang), 0]) + CENTER


class RingDance916(Scene):
    def construct(self):
        title = Text("ring all-reduce:\nthe dance every GPU cluster does",
                     font=MONO, font_size=24, color=INK, line_spacing=0.9).move_to(UP * 5.95)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.8)

        names = ["Taiwo", "Kehinde", "Ayo", "Sade"]
        workers = VGroup()
        chunk_mobs = {}
        for i in range(4):
            c = Circle(radius=0.46, color=GRID, stroke_width=2.5,
                       fill_color=BG, fill_opacity=1).move_to(worker_pos(i))
            out_dir = c.get_center() - CENTER
            out_dir = out_dir / np.linalg.norm(out_dir)
            label = Text(names[i], font=MONO, font_size=14, color=FAINT)
            label.move_to(c.get_center() + out_dir * 1.15)
            workers.add(VGroup(c, label))
            for k in range(4):
                sq = Square(0.2, color=CHUNK_COLORS[k], fill_color=CHUNK_COLORS[k],
                            fill_opacity=0.35, stroke_width=1.8)
                ang = PI / 2 - 2 * PI * k / 4
                sq.move_to(c.get_center() + R_CHUNK * np.array([np.cos(ang), np.sin(ang), 0]))
                chunk_mobs[(i, k)] = sq
        note = Text("4 workers, each holding its\nown gradient cut into 4 chunks",
                    font=MONO, font_size=17, color=FAINT, line_spacing=0.9).move_to(DOWN * 1.9)
        self.play(FadeIn(workers), FadeIn(VGroup(*chunk_mobs.values())), FadeIn(note), run_time=1.4)

        # phase 1: reduce-scatter
        p1 = Text("phase 1: reduce-scatter:\nsend a chunk, ADD the arrival",
                  font=MONO, font_size=18, color=COPPER, line_spacing=0.9).move_to(DOWN * 1.9)
        self.play(FadeIn(p1), FadeOut(note), run_time=0.7)
        for step in range(3):
            moves = []
            for i in range(4):
                k = (i - step) % 4
                sq = chunk_mobs[(i, k)]
                target = worker_pos((i + 1) % 4)
                ang = PI / 2 - 2 * PI * k / 4
                dest = target + R_CHUNK * np.array([np.cos(ang), np.sin(ang), 0])
                arc = ArcBetweenPoints(sq.get_center(), dest, angle=-PI / 3)
                moves.append(MoveAlongPath(sq, arc))
            self.play(*moves, run_time=1.0)
            brightens = []
            for i in range(4):
                k = (i - step) % 4
                sq_moved = chunk_mobs[(i, k)]
                resident = chunk_mobs[((i + 1) % 4, k)]
                brightens.append(FadeOut(sq_moved, scale=0.4))
                brightens.append(resident.animate.set_fill(opacity=min(1.0, 0.35 + 0.22 * (step + 1))))
                chunk_mobs[(i, k)] = None
            self.play(*brightens, run_time=0.5)
        own = Text("each worker now owns\nONE fully-summed chunk",
                   font=MONO, font_size=17, color=INK, line_spacing=0.9).move_to(DOWN * 3.0)
        self.play(FadeIn(own), run_time=0.8)
        self.wait(0.5)

        # phase 2: all-gather (schematic: bright chunks circulate)
        self.play(FadeOut(p1), FadeOut(own), run_time=0.4)
        p2 = Text("phase 2: all-gather:\nthe finished chunks circulate", font=MONO,
                  font_size=17, color=CYAN, line_spacing=0.9).move_to(DOWN * 1.9)
        self.play(FadeIn(p2), run_time=0.6)
        ring_glow = Circle(radius=R_RING, color=CYAN, stroke_width=3,
                           stroke_opacity=0.7).move_to(CENTER)
        self.play(Create(ring_glow), run_time=1.4)
        done = Text("3 more hops: everyone\nholds the full sum", font=MONO,
                    font_size=17, color=INK, line_spacing=0.9).move_to(DOWN * 3.0)
        self.play(FadeIn(done), run_time=0.7)
        self.wait(0.5)

        # the arithmetic and the measurement, pulled up into the caption column
        self.play(FadeOut(p2), FadeOut(done), run_time=0.4)
        formula = MathTex(r"\text{bytes per worker} = 2D\,\frac{N-1}{N}",
                          font_size=40, color=INK).move_to(DOWN * 1.9)
        measured = Text("measured here: 6.0MB vs\n12.0MB naive, to the byte",
                        font=MONO, font_size=18, color=COPPER, line_spacing=0.9).move_to(DOWN * 3.2)
        self.play(FadeIn(formula), run_time=0.8)
        self.play(FadeIn(measured), run_time=0.7)
        self.wait(2.0)
