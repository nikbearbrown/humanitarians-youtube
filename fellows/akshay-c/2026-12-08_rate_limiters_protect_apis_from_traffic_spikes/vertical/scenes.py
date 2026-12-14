# -*- coding: utf-8 -*-
from manim import *
import numpy as np

# 9:16 Portrait 4K Canvas
config.pixel_width = 2160
config.pixel_height = 3840
config.frame_rate = 24
config.frame_width = 9
config.frame_height = 16

BG = "#111111"
FG = "#F2EEE8"
ACCENT = "#C46F4B"
MUTED = "#777777"
GOOD = "#78A083"
BAD = "#B65C5C"
BLUE = "#5C8BB6"
BORDER = "#5D584F"


class BrutalistPortraitScene(Scene):

    def setup(self):
        self.camera.background_color = BG

    def heading(self, text):
        words = text.split()
        lines = []
        current = []
        for word in words:
            candidate = " ".join(current + [word])
            if len(candidate) > 20 and current:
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

        if title.width > 6.2:
            title.scale_to_fit_width(6.2)

        title.move_to(UP * 6.2)

        rule = Line(
            LEFT * 3.1,
            RIGHT * 3.1,
            color=ACCENT,
            stroke_width=4
        ).next_to(title, DOWN, buff=0.16)

        return VGroup(title, rule)

    def caption(self, text, color=MUTED):
        words = text.split()
        lines = []
        current = []
        for word in words:
            candidate = " ".join(current + [word])
            if len(candidate) > 28 and current:
                lines.append(" ".join(current))
                current = [word]
            else:
                current.append(word)
        if current:
            lines.append(" ".join(current))

        t = VGroup(*[
            Text(line, font="Georgia", font_size=30, color=color, weight=BOLD)
            for line in lines
        ]).arrange(DOWN, buff=0.08)

        if t.width > 6.2:
            t.scale_to_fit_width(6.2)
        t.move_to(DOWN * 4.6)
        return t

    def box(self, label, width=5.6, height=0.95, color=FG, border_color=BORDER, font_size=26, fill_color=BG, fill_opacity=0.9):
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

    def badge(self, label, color=GOOD, border_color=BORDER, font_size=26, width=5.8, height=0.72, fill_color=BG, fill_opacity=0.9):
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


class B00_ThunderingHerd(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Traffic Spikes & Retry Storms")
        self.play(FadeIn(head), run_time=0.6)

        spike = self.box("10,000 REQ/S SPIKE", width=5.4, height=1.0, color=ACCENT).move_to(UP * 3.4)
        api = self.box("API WORKER POOL", width=5.4, height=1.0, color=FG).move_to(UP * 1.4)
        db = self.box("DATABASE", width=5.4, height=1.0, color=BLUE).move_to(DOWN * 0.6)

        a1 = Arrow(spike.get_bottom(), api.get_top(), buff=0.14, color=ACCENT, stroke_width=5)
        a2 = Arrow(api.get_bottom(), db.get_top(), buff=0.14, color=BAD, stroke_width=5)

        b1 = self.badge("THREADS: 100% SATURATED", color=BAD, width=5.6, height=0.72).move_to(DOWN * 2.15)
        b2 = self.badge("LEGIT USERS -> 504 TIMEOUT", color=BAD, width=5.8, height=0.72).move_to(DOWN * 3.15)

        cap = self.caption("Unbounded spikes cascade into total service collapse", color=BAD)

        self.play(FadeIn(spike), FadeIn(api), FadeIn(db), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.play(FadeIn(b1), FadeIn(b2), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B01_RateLimitingConcept(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Edge Rate Limiting & HTTP 429")
        self.play(FadeIn(head), run_time=0.6)

        clients = self.box("CLIENT TRAFFIC", width=5.2, height=0.95, color=FG).move_to(UP * 3.4)
        limiter = self.box("EDGE RATE LIMITER", width=5.4, height=1.05, color=ACCENT).move_to(UP * 1.35)
        backend = self.box("CORE API (ALLOWED)", width=3.1, height=1.05, color=GOOD).move_to(LEFT * 1.7 + DOWN * 1.0)
        reject = self.box("HTTP 429 (EXCESS)", width=3.1, height=1.05, color=BAD).move_to(RIGHT * 1.7 + DOWN * 1.0)

        a_in = Arrow(clients.get_bottom(), limiter.get_top(), buff=0.14, color=FG, stroke_width=4)
        a_ok = Arrow(limiter.get_bottom() + LEFT * 1.0, backend.get_top(), buff=0.14, color=GOOD, stroke_width=4)
        a_no = Arrow(limiter.get_bottom() + RIGHT * 1.0, reject.get_top(), buff=0.14, color=BAD, stroke_width=4)

        b_note = self.badge("FAST REJECT + RETRY-AFTER", color=BAD, width=5.8, height=0.72).move_to(DOWN * 2.65)
        cap = self.caption("Reject excess load at the edge before it hits your backend", color=GOOD)

        self.play(FadeIn(clients), FadeIn(limiter), run_time=0.7)
        self.play(GrowArrow(a_in), run_time=0.5)
        self.play(FadeIn(backend), FadeIn(reject), GrowArrow(a_ok), GrowArrow(a_no), run_time=0.8)
        self.play(FadeIn(b_note), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B02_FixedWindowCounter(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Fixed Window Counter")
        self.play(FadeIn(head), run_time=0.6)

        w1 = self.box("00:00 - 01:00 | 100 REQ", width=5.6, height=1.0, color=BLUE).move_to(UP * 3.1)
        t1 = self.badge("100 REQ AT 00:55", color=ACCENT, width=4.8, height=0.7).move_to(UP * 1.8)
        boundary = DashedLine(LEFT * 3.0, RIGHT * 3.0, color=ACCENT, stroke_width=4).move_to(UP * 0.9)
        w2 = self.box("01:00 - 02:00 | 100 REQ", width=5.6, height=1.0, color=BLUE).move_to(DOWN * 0.1)
        t2 = self.badge("100 REQ AT 01:05", color=ACCENT, width=4.8, height=0.7).move_to(DOWN * 1.4)

        burst = self.badge("BOUNDARY BURST: 200 IN 10s!", color=BAD, width=6.0, height=0.76).move_to(DOWN * 2.75)
        cap = self.caption("Requests straddling window edges double the limit", color=ACCENT)

        self.play(FadeIn(w1), FadeIn(w2), run_time=0.8)
        self.play(Create(boundary), FadeIn(t1), FadeIn(t2), run_time=0.8)
        self.play(FadeIn(burst), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B03_SlidingWindowCounter(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Sliding Window Counter")
        self.play(FadeIn(head), run_time=0.6)

        prev_box = self.box("PREV WINDOW: 80 x 0.25", width=5.6, height=1.0, color=BLUE).move_to(UP * 3.2)
        curr_box = self.box("CURR WINDOW: 45 x 1.00", width=5.6, height=1.0, color=ACCENT).move_to(UP * 1.3)
        res_box = self.box("ROLLING: 20 + 45 = 65 / 100", width=5.8, height=1.05, color=GOOD).move_to(DOWN * 0.6)

        a1 = Arrow(prev_box.get_bottom(), curr_box.get_top(), buff=0.14, color=FG, stroke_width=4)
        a2 = Arrow(curr_box.get_bottom(), res_box.get_top(), buff=0.14, color=GOOD, stroke_width=4)

        b_roll = self.badge("NO 2X BOUNDARY SPIKES", color=GOOD, width=5.6, height=0.74).move_to(DOWN * 2.4)
        cap = self.caption("Every rolling 60-second interval enforces the exact quota", color=GOOD)

        self.play(FadeIn(prev_box), FadeIn(curr_box), FadeIn(res_box), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.play(FadeIn(b_roll), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B04_TokenBucketAlgorithm(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Token Bucket Algorithm")
        self.play(FadeIn(head), run_time=0.6)

        refill = self.box("REFILL: +10 TOKENS / SEC", width=5.4, height=0.95, color=BLUE).move_to(UP * 3.4)
        bucket = self.box("TOKEN BUCKET (CAP: 50)", width=5.6, height=1.1, color=ACCENT).move_to(UP * 1.35)
        allow = self.box("ALLOW (-1 TOKEN)", width=3.1, height=1.0, color=GOOD).move_to(LEFT * 1.7 + DOWN * 0.9)
        deny = self.box("EMPTY -> 429", width=3.1, height=1.0, color=BAD).move_to(RIGHT * 1.7 + DOWN * 0.9)

        a_refill = Arrow(refill.get_bottom(), bucket.get_top(), buff=0.14, color=BLUE, stroke_width=4)
        a_allow = Arrow(bucket.get_bottom() + LEFT * 1.0, allow.get_top(), buff=0.14, color=GOOD, stroke_width=4)
        a_deny = Arrow(bucket.get_bottom() + RIGHT * 1.0, deny.get_top(), buff=0.14, color=BAD, stroke_width=4)

        b_burst = self.badge("ABSORBS SHORT BURSTS", color=ACCENT, width=5.6, height=0.74).move_to(DOWN * 2.6)
        cap = self.caption("Balances burst tolerance with steady-state rate limits", color=GOOD)

        self.play(FadeIn(refill), FadeIn(bucket), run_time=0.8)
        self.play(GrowArrow(a_refill), run_time=0.5)
        self.play(FadeIn(allow), FadeIn(deny), GrowArrow(a_allow), GrowArrow(a_deny), run_time=0.8)
        self.play(FadeIn(b_burst), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B05_LeakyBucketShaping(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Leaky Bucket Traffic Shaping")
        self.play(FadeIn(head), run_time=0.6)

        bursts = self.box("BURSTY ARRIVALS", width=5.4, height=0.95, color=ACCENT).move_to(UP * 3.4)
        fifo = self.box("FIXED FIFO QUEUE", width=5.4, height=1.05, color=BLUE).move_to(UP * 1.4)
        smooth = self.box("CONSTANT OUTFLOW", width=5.4, height=0.95, color=GOOD).move_to(DOWN * 0.6)

        a1 = Arrow(bursts.get_bottom(), fifo.get_top(), buff=0.14, color=ACCENT, stroke_width=4)
        a2 = Arrow(fifo.get_bottom(), smooth.get_top(), buff=0.14, color=GOOD, stroke_width=4)

        b_drop = self.badge("QUEUE FULL -> DROP (429)", color=BAD, width=5.6, height=0.72).move_to(DOWN * 2.15)
        b_rate = self.badge("FIXED DRAIN: 100 REQ/S", color=GOOD, width=5.6, height=0.72).move_to(DOWN * 3.1)

        cap = self.caption("Leaky Bucket smooths spiky traffic into a steady stream", color=BLUE)

        self.play(FadeIn(bursts), FadeIn(fifo), FadeIn(smooth), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.play(FadeIn(b_drop), FadeIn(b_rate), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B06_DistributedRedisLimiter(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Distributed Redis Rate Limiter")
        self.play(FadeIn(head), run_time=0.6)

        gw1 = self.box("GATEWAY NODE A", width=3.1, height=1.0, color=FG).move_to(LEFT * 1.7 + UP * 3.1)
        gw2 = self.box("GATEWAY NODE B", width=3.1, height=1.0, color=FG).move_to(RIGHT * 1.7 + UP * 3.1)
        redis = self.box("REDIS + ATOMIC LUA", width=5.6, height=1.25, color=ACCENT).move_to(UP * 0.65)

        a1 = Arrow(gw1.get_bottom(), redis.get_top() + LEFT * 1.1, buff=0.14, color=BLUE, stroke_width=4)
        a2 = Arrow(gw2.get_bottom(), redis.get_top() + RIGHT * 1.1, buff=0.14, color=BLUE, stroke_width=4)

        b_atomic = self.badge("ZERO RACE CONDITIONS", color=GOOD, width=5.6, height=0.74).move_to(DOWN * 1.4)
        b_sync = self.badge("SHARED GLOBAL QUOTA", color=BLUE, width=5.6, height=0.74).move_to(DOWN * 2.5)

        cap = self.caption("Centralized Redis + Lua keeps all gateway nodes synchronized", color=GOOD)

        self.play(FadeIn(gw1), FadeIn(gw2), FadeIn(redis), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.play(FadeIn(b_atomic), FadeIn(b_sync), FadeIn(cap), run_time=0.8)
        self.wait(1.0)


class B07_ProductionRateLimiting(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Production Headers & Backoff")
        self.play(FadeIn(head), run_time=0.6)

        h1 = self.box("X-RateLimit-Limit: 1000", width=5.6, height=0.85, color=FG).move_to(UP * 3.55)
        h2 = self.box("X-RateLimit-Remaining: 0", width=5.6, height=0.85, color=ACCENT).move_to(UP * 2.4)
        h3 = self.box("HTTP 429 | Retry-After: 12", width=5.6, height=0.85, color=BAD).move_to(UP * 1.25)

        client = self.box("EXP BACKOFF + JITTER", width=5.6, height=1.05, color=GOOD).move_to(DOWN * 0.75)
        a1 = Arrow(h3.get_bottom(), client.get_top(), buff=0.14, color=GOOD, stroke_width=4)

        b_note = self.badge("PREVENTS RETRY STORMS", color=GOOD, width=5.6, height=0.74).move_to(DOWN * 2.55)
        cap = self.caption("Clear 429 headers + jittered backoff keep systems stable", color=GOOD)

        self.play(FadeIn(h1), FadeIn(h2), FadeIn(h3), run_time=0.8)
        self.play(FadeIn(client), GrowArrow(a1), run_time=0.7)
        self.play(FadeIn(b_note), FadeIn(cap), run_time=0.8)
        self.wait(1.0)
