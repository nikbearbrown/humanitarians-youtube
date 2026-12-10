"""The ring all-reduce dance: reduce-scatter, then all-gather.

Four workers, each holding a gradient split into four chunks. Chunks rotate
clockwise; each hop adds. After N-1 hops every worker owns one fully-summed
chunk; N-1 more hops of circulation and everyone owns everything. Total
traffic per worker: 2 D (N-1)/N, the bandwidth-optimal bound, and the number
this repo measures to the byte.

    manim -qh --format=mp4 assets/manim_ring.py RingDance
"""

import numpy as np
from manim import (
    config, Scene, VGroup, Circle, Square, Text, MathTex, Arrow, ArcBetweenPoints,
    FadeIn, FadeOut, Create, Transform, MoveAlongPath, LaggedStart,
    RIGHT, LEFT, UP, DOWN, PI,
)

BG = "#0d1420"
INK = "#e7edf5"
FAINT = "#77839a"
GRID = "#243044"
COPPER = "#fb923c"
CYAN = "#22d3ee"
CHUNK_COLORS = ["#fb923c", "#22d3ee", "#a78bfa", "#4ade80"]

config.background_color = BG
MONO = "Menlo"

R_RING = 2.15      # worker circle radius
R_CHUNK = 0.55     # chunk squares offset around each worker


def worker_pos(i, n=4):
    ang = PI / 2 - 2 * PI * i / n
    return np.array([R_RING * np.cos(ang), R_RING * np.sin(ang), 0]) + LEFT * 2.7 + DOWN * 0.3


class RingDance(Scene):
    def construct(self):
        title = Text("ring all-reduce: the dance every GPU cluster does",
                     font=MONO, font_size=24, color=INK).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.8)

        # four workers, named for four hands sharing one job
        names = ["Taiwo", "Kehinde", "Ayo", "Sade"]
        workers = VGroup()
        chunk_mobs = {}  # (worker, chunk) -> square
        for i in range(4):
            c = Circle(radius=0.46, color=GRID, stroke_width=2.5,
                       fill_color=BG, fill_opacity=1).move_to(worker_pos(i))
            out_dir = (c.get_center() - (LEFT * 2.7 + DOWN * 0.3))
            out_dir = out_dir / np.linalg.norm(out_dir)
            label = Text(names[i], font=MONO, font_size=13, color=FAINT)
            label.move_to(c.get_center() + out_dir * 1.05)
            workers.add(VGroup(c, label))
            for k in range(4):
                sq = Square(0.2, color=CHUNK_COLORS[k], fill_color=CHUNK_COLORS[k],
                            fill_opacity=0.35, stroke_width=1.8)
                ang = PI / 2 - 2 * PI * k / 4
                sq.move_to(c.get_center() +
                           R_CHUNK * np.array([np.cos(ang), np.sin(ang), 0]))
                chunk_mobs[(i, k)] = sq
        note = Text("4 workers, each holding its own\ngradient cut into 4 chunks",
                    font=MONO, font_size=15, color=FAINT).shift(RIGHT * 3.55 + UP * 2.4)
        self.play(FadeIn(workers), FadeIn(VGroup(*chunk_mobs.values())),
                  FadeIn(note), run_time=1.4)

        # phase 1: reduce-scatter
        p1 = Text("phase 1: reduce-scatter:\nsend a chunk, ADD the arrival",
                  font=MONO, font_size=16, color=COPPER).shift(RIGHT * 3.55 + UP * 2.4)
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
            # the arriving chunk merges into the resident one: brighten it
            brightens = []
            for i in range(4):
                k = (i - step) % 4
                sq_moved = chunk_mobs[(i, k)]
                resident = chunk_mobs[((i + 1) % 4, k)]
                brightens.append(FadeOut(sq_moved, scale=0.4))
                brightens.append(resident.animate.set_fill(opacity=min(1.0, 0.35 + 0.22 * (step + 1))))
                chunk_mobs[(i, k)] = None
            self.play(*[b for b in brightens if b], run_time=0.5)
        own = Text("each worker now owns\nONE fully-summed chunk",
                   font=MONO, font_size=15, color=INK).shift(RIGHT * 3.55 + UP * 1.45)
        self.play(FadeIn(own), run_time=0.8)
        self.wait(0.5)

        # phase 2: all-gather (schematic: bright chunks circulate)
        p2 = Text("phase 2: all-gather:\nthe finished chunks circulate", font=MONO,
                  font_size=15, color=CYAN).shift(RIGHT * 3.55 + UP * 0.65)
        self.play(FadeIn(p2), run_time=0.6)
        ring_glow = Circle(radius=R_RING, color=CYAN, stroke_width=3,
                           stroke_opacity=0.7).move_to(LEFT * 2.7 + DOWN * 0.3)
        self.play(Create(ring_glow), run_time=1.4)
        done = Text("3 more hops: everyone\nholds the full sum", font=MONO,
                    font_size=15, color=INK).shift(RIGHT * 3.55 + DOWN * 0.35)
        self.play(FadeIn(done), run_time=0.7)
        self.wait(0.5)

        # the arithmetic and the measurement
        formula = MathTex(
            r"\text{bytes per worker} = 2D\,\frac{N-1}{N}",
            font_size=32, color=INK).shift(RIGHT * 3.55 + DOWN * 1.45)
        measured = Text("measured here: 6.0MB vs\n12.0MB naive, to the byte",
                        font=MONO, font_size=13.5, color=COPPER).shift(RIGHT * 3.55 + DOWN * 2.25)
        self.play(FadeIn(formula), run_time=0.8)
        self.play(FadeIn(measured), run_time=0.7)
        self.wait(2.0)
