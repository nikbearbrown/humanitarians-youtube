# -*- coding: utf-8 -*-
from manim import *
import numpy as np

# 16:9 Landscape 4K Canvas
config.pixel_width = 3840
config.pixel_height = 2160
config.frame_rate = 24
config.frame_width = 16
config.frame_height = 9

BG = "#111111"
FG = "#F2EEE8"
ACCENT = "#C46F4B"
MUTED = "#777777"
GOOD = "#78A083"
BAD = "#B65C5C"
BLUE = "#5C8BB6"
BORDER = "#5D584F"


class BrutalistScene(Scene):

    def setup(self):
        self.camera.background_color = BG

    def heading(self, text):
        words = text.split()
        lines = []
        current = []
        for word in words:
            candidate = " ".join(current + [word])
            if len(candidate) > 36 and current:
                lines.append(" ".join(current))
                current = [word]
            else:
                current.append(word)
        if current:
            lines.append(" ".join(current))

        title = VGroup(*[
            Text(line, font="Georgia", font_size=34, color=FG, weight=BOLD)
            for line in lines
        ]).arrange(DOWN, buff=0.10)

        if title.width > 12.4:
            title.scale_to_fit_width(12.4)

        title.move_to(UP * 3.55)

        rule = Line(
            LEFT * 6.2,
            RIGHT * 6.2,
            color=ACCENT,
            stroke_width=5
        ).next_to(title, DOWN, buff=0.16)

        return VGroup(title, rule)

    def caption(self, text, color=MUTED):
        t = Text(text, font="Georgia", font_size=30, color=color, weight=BOLD)
        if t.width > 12.4:
            t.scale_to_fit_width(12.4)
        t.move_to(DOWN * 3.45)
        return t

    def box(self, label, width=2.8, height=1.1, color=FG, border_color=BORDER, font_size=26, fill_color=BG, fill_opacity=0.9):
        rect = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.08,
            stroke_color=border_color,
            stroke_width=3,
            fill_color=fill_color,
            fill_opacity=fill_opacity
        )
        text = Text(label, font="Georgia", font_size=font_size, color=color, weight=BOLD)
        max_text_width = width - 0.35
        if text.width > max_text_width:
            text.scale_to_fit_width(max_text_width)
        text.move_to(rect)
        return VGroup(rect, text)

    def badge(self, label, color=GOOD, border_color=BORDER, font_size=26, width=3.4, height=0.68, fill_color=BG, fill_opacity=0.9):
        rect = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.06,
            stroke_color=border_color,
            stroke_width=2,
            fill_color=fill_color,
            fill_opacity=fill_opacity
        )
        text = Text(label, font="Georgia", font_size=font_size, color=color, weight=BOLD)
        if text.width > width - 0.25:
            text.scale_to_fit_width(width - 0.25)
        text.move_to(rect)
        return VGroup(rect, text)


class B00_ThunderingHerd(BrutalistScene):
    def construct(self):
        head = self.heading("Traffic Spikes & Retry Storms")
        self.play(FadeIn(head), run_time=0.6)

        spike = self.box("10,000 REQ/S SPIKE", width=3.4, height=1.25, color=ACCENT).move_to(LEFT * 4.8 + UP * 0.7)
        api = self.box("API WORKER POOL", width=3.6, height=1.25, color=FG).move_to(UP * 0.7)
        db = self.box("DATABASE", width=3.0, height=1.25, color=BLUE).move_to(RIGHT * 4.8 + UP * 0.7)

        a1 = Arrow(spike.get_right(), api.get_left(), buff=0.18, color=ACCENT, stroke_width=5)
        a2 = Arrow(api.get_right(), db.get_left(), buff=0.18, color=BAD, stroke_width=5)

        b_workers = self.badge("THREADS: 100% FULL", color=BAD, width=3.6, height=0.68).next_to(api, DOWN, buff=0.45)
        b_db = self.badge("CONN POOL EXHAUSTED", color=BAD, width=3.8, height=0.68).next_to(db, DOWN, buff=0.45)
        b_users = self.badge("LEGIT USERS -> 504 TIMEOUT", color=BAD, width=4.8, height=0.72).next_to(b_workers, DOWN, buff=0.38)

        cap = self.caption("Unbounded spikes cascade into total service collapse", color=BAD)

        self.play(FadeIn(spike), FadeIn(api), FadeIn(db), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.play(FadeIn(b_workers), FadeIn(b_db), run_time=0.7)
        self.play(FadeIn(b_users), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B01_RateLimitingConcept(BrutalistScene):
    def construct(self):
        head = self.heading("Edge Rate Limiting & HTTP 429")
        self.play(FadeIn(head), run_time=0.6)

        clients = self.box("CLIENT TRAFFIC", width=3.0, height=1.2, color=FG).move_to(LEFT * 5.0 + UP * 0.4)
        limiter = self.box("RATE LIMITER", width=3.2, height=1.35, color=ACCENT).move_to(LEFT * 0.6 + UP * 0.4)
        backend = self.box("CORE API", width=3.0, height=1.2, color=GOOD).move_to(RIGHT * 4.4 + UP * 1.15)
        reject = self.box("HTTP 429", width=3.0, height=1.2, color=BAD).move_to(RIGHT * 4.4 + DOWN * 0.95)

        a_in = Arrow(clients.get_right(), limiter.get_left(), buff=0.18, color=FG, stroke_width=4)
        a_ok = Arrow(limiter.get_right() + UP * 0.25, backend.get_left(), buff=0.18, color=GOOD, stroke_width=4)
        a_no = Arrow(limiter.get_right() + DOWN * 0.25, reject.get_left(), buff=0.18, color=BAD, stroke_width=4)

        b_ok = self.badge("WITHIN QUOTA", color=GOOD, width=2.8, height=0.65).next_to(backend, DOWN, buff=0.28)
        b_no = self.badge("FAST REJECT + RETRY-AFTER", color=BAD, width=4.4, height=0.68).next_to(reject, DOWN, buff=0.28)

        cap = self.caption("Reject excess load at the edge before it hits your backend", color=GOOD)

        self.play(FadeIn(clients), FadeIn(limiter), run_time=0.7)
        self.play(GrowArrow(a_in), run_time=0.5)
        self.play(FadeIn(backend), FadeIn(reject), GrowArrow(a_ok), GrowArrow(a_no), run_time=0.8)
        self.play(FadeIn(b_ok), FadeIn(b_no), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B02_FixedWindowCounter(BrutalistScene):
    def construct(self):
        head = self.heading("Fixed Window Counter & Boundary Bursts")
        self.play(FadeIn(head), run_time=0.6)

        w1 = self.box("00:00 - 01:00\n100 / 100 REQ", width=4.8, height=1.4, color=BLUE).move_to(LEFT * 2.8 + UP * 0.8)
        w2 = self.box("01:00 - 02:00\n100 / 100 REQ", width=4.8, height=1.4, color=BLUE).move_to(RIGHT * 2.8 + UP * 0.8)

        boundary = DashedLine(UP * 1.9, DOWN * 1.1, color=ACCENT, stroke_width=4).move_to(ORIGIN + UP * 0.4)
        burst = self.badge("BOUNDARY BURST: 200 REQ IN 10s!", color=BAD, width=6.4, height=0.8).move_to(DOWN * 1.45)

        t1 = self.badge("100 REQ AT 00:55", color=ACCENT, width=3.4, height=0.68).next_to(w1, DOWN, buff=0.35)
        t2 = self.badge("100 REQ AT 01:05", color=ACCENT, width=3.4, height=0.68).next_to(w2, DOWN, buff=0.35)

        cap = self.caption("Requests straddling window edges can double the intended limit", color=ACCENT)

        self.play(FadeIn(w1), FadeIn(w2), run_time=0.8)
        self.play(Create(boundary), run_time=0.5)
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.7)
        self.play(FadeIn(burst), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B03_SlidingWindowCounter(BrutalistScene):
    def construct(self):
        head = self.heading("Sliding Window Counter")
        self.play(FadeIn(head), run_time=0.6)

        prev_box = self.box("PREV WINDOW\n80 REQ (x 0.25)", width=3.8, height=1.35, color=BLUE).move_to(LEFT * 4.2 + UP * 0.85)
        curr_box = self.box("CURR WINDOW\n45 REQ (x 1.00)", width=3.8, height=1.35, color=ACCENT).move_to(UP * 0.85)
        result_box = self.box("ROLLING ESTIMATE\n20 + 45 = 65 / 100", width=4.0, height=1.35, color=GOOD).move_to(RIGHT * 4.4 + UP * 0.85)

        a1 = Arrow(prev_box.get_right(), curr_box.get_left(), buff=0.15, color=FG, stroke_width=4)
        a2 = Arrow(curr_box.get_right(), result_box.get_left(), buff=0.15, color=GOOD, stroke_width=4)

        b_roll = self.badge("WEIGHTED OVERLAP ELIMINATES 2X SPIKES", color=GOOD, width=7.2, height=0.75).move_to(DOWN * 1.1)
        cap = self.caption("Every rolling 60-second interval enforces the exact quota", color=GOOD)

        self.play(FadeIn(prev_box), FadeIn(curr_box), FadeIn(result_box), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.play(FadeIn(b_roll), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B04_TokenBucketAlgorithm(BrutalistScene):
    def construct(self):
        head = self.heading("Token Bucket Algorithm")
        self.play(FadeIn(head), run_time=0.6)

        refill = self.box("REFILL: +10 / SEC", width=3.4, height=1.2, color=BLUE).move_to(LEFT * 4.8 + UP * 0.65)
        bucket = self.box("TOKEN BUCKET\nCAPACITY: 50 TOKENS", width=4.0, height=1.55, color=ACCENT).move_to(UP * 0.65)
        allow = self.box("ALLOW (-1 TOKEN)", width=3.5, height=1.05, color=GOOD).move_to(RIGHT * 4.7 + UP * 1.3)
        deny = self.box("EMPTY -> HTTP 429", width=3.5, height=1.05, color=BAD).move_to(RIGHT * 4.7 + DOWN * 0.45)

        a_refill = Arrow(refill.get_right(), bucket.get_left(), buff=0.18, color=BLUE, stroke_width=4)
        a_allow = Arrow(bucket.get_right() + UP * 0.25, allow.get_left(), buff=0.18, color=GOOD, stroke_width=4)
        a_deny = Arrow(bucket.get_right() + DOWN * 0.25, deny.get_left(), buff=0.18, color=BAD, stroke_width=4)

        b_burst = self.badge("ABSORBS SHORT BURSTS UP TO CAP", color=ACCENT, width=5.8, height=0.72).move_to(DOWN * 1.6)
        cap = self.caption("Token Bucket balances burst tolerance with steady-state rate limits", color=GOOD)

        self.play(FadeIn(refill), FadeIn(bucket), run_time=0.8)
        self.play(GrowArrow(a_refill), run_time=0.5)
        self.play(FadeIn(allow), FadeIn(deny), GrowArrow(a_allow), GrowArrow(a_deny), run_time=0.8)
        self.play(FadeIn(b_burst), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B05_LeakyBucketShaping(BrutalistScene):
    def construct(self):
        head = self.heading("Leaky Bucket Traffic Shaping")
        self.play(FadeIn(head), run_time=0.6)

        bursts = self.box("BURSTY ARRIVALS", width=3.4, height=1.2, color=ACCENT).move_to(LEFT * 4.9 + UP * 0.7)
        fifo = self.box("FIXED FIFO QUEUE", width=3.8, height=1.35, color=BLUE).move_to(UP * 0.7)
        smooth = self.box("CONSTANT OUTFLOW", width=3.5, height=1.2, color=GOOD).move_to(RIGHT * 4.9 + UP * 0.7)

        a1 = Arrow(bursts.get_right(), fifo.get_left(), buff=0.18, color=ACCENT, stroke_width=4)
        a2 = Arrow(fifo.get_right(), smooth.get_left(), buff=0.18, color=GOOD, stroke_width=4)

        b_drop = self.badge("QUEUE FULL -> DROP (429)", color=BAD, width=4.4, height=0.7).next_to(fifo, DOWN, buff=0.45)
        b_rate = self.badge("FIXED DRAIN: 100 REQ/S", color=GOOD, width=4.0, height=0.7).next_to(smooth, DOWN, buff=0.45)

        cap = self.caption("Leaky Bucket smooths spiky traffic into a steady stream", color=BLUE)

        self.play(FadeIn(bursts), FadeIn(fifo), FadeIn(smooth), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.play(FadeIn(b_drop), FadeIn(b_rate), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B06_DistributedRedisLimiter(BrutalistScene):
    def construct(self):
        head = self.heading("Distributed Rate Limiting with Redis")
        self.play(FadeIn(head), run_time=0.6)

        gw1 = self.box("GATEWAY NODE A", width=3.3, height=1.05, color=FG).move_to(LEFT * 4.6 + UP * 1.45)
        gw2 = self.box("GATEWAY NODE B", width=3.3, height=1.05, color=FG).move_to(LEFT * 4.6 + DOWN * 0.35)
        redis = self.box("REDIS CLUSTER\nATOMIC LUA SCRIPT", width=4.4, height=1.7, color=ACCENT).move_to(RIGHT * 1.4 + UP * 0.55)

        a1 = Arrow(gw1.get_right(), redis.get_left() + UP * 0.35, buff=0.18, color=BLUE, stroke_width=4)
        a2 = Arrow(gw2.get_right(), redis.get_left() + DOWN * 0.35, buff=0.18, color=BLUE, stroke_width=4)

        b_atomic = self.badge("NO RACE CONDITIONS ON CHECK + DECR", color=GOOD, width=6.8, height=0.72).move_to(DOWN * 1.65)
        cap = self.caption("Centralized Redis + Lua keeps all gateway nodes synchronized", color=GOOD)

        self.play(FadeIn(gw1), FadeIn(gw2), FadeIn(redis), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.play(FadeIn(b_atomic), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B07_ProductionRateLimiting(BrutalistScene):
    def construct(self):
        head = self.heading("Production Headers & Jittered Backoff")
        self.play(FadeIn(head), run_time=0.6)

        h1 = self.box("X-RateLimit-Limit: 1000", width=4.8, height=0.9, color=FG).move_to(LEFT * 3.4 + UP * 1.35)
        h2 = self.box("X-RateLimit-Remaining: 0", width=4.8, height=0.9, color=ACCENT).move_to(LEFT * 3.4 + UP * 0.2)
        h3 = self.box("HTTP 429 | Retry-After: 12", width=4.8, height=0.9, color=BAD).move_to(LEFT * 3.4 + DOWN * 0.95)

        client = self.box("SMART CLIENT\nEXP BACKOFF + JITTER", width=4.8, height=1.55, color=GOOD).move_to(RIGHT * 3.4 + UP * 0.2)
        a1 = Arrow(h3.get_right(), client.get_left() + DOWN * 0.25, buff=0.22, color=GOOD, stroke_width=4)

        b_note = self.badge("PREVENTS SYNCHRONIZED RETRY STORMS", color=GOOD, width=6.6, height=0.72).move_to(DOWN * 2.15)
        cap = self.caption("Clear 429 headers + jittered backoff keep distributed systems stable", color=GOOD)

        self.play(FadeIn(h1), FadeIn(h2), FadeIn(h3), run_time=0.8)
        self.play(FadeIn(client), GrowArrow(a1), run_time=0.7)
        self.play(FadeIn(b_note), FadeIn(cap), run_time=0.8)
        self.wait(1.0)
