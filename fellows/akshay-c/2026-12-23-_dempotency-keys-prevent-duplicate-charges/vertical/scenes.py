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

        title.move_to(UP * 6.0)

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

        t.move_to(DOWN * 5.0)
        return t

    def box(self, label, width=5.8, height=1.35, color=FG, border_color=BORDER, font_size=28, fill_color=BG, fill_opacity=0.9):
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
        max_text_width = width - 0.45
        if text.width > max_text_width:
            text.scale_to_fit_width(max_text_width)
        text.move_to(rect.get_center())
        return VGroup(rect, text)

    def badge(self, label, color=ACCENT, font_size=26):
        text = Text(label, font="Arial", font_size=font_size, color=color, weight=BOLD)
        rect = RoundedRectangle(
            width=text.width + 0.45,
            height=text.height + 0.28,
            corner_radius=0.06,
            stroke_color=BORDER,
            stroke_width=2.5,
            fill_color=BG,
            fill_opacity=0.9
        )
        text.move_to(rect.get_center())
        return VGroup(rect, text)


class B00_DuplicateChargeChaos(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Network Retries Cause Duplicate Charges")
        self.play(FadeIn(h), run_time=0.8)

        c = self.box("Client: POST /charge $50\nTimeout -> Retries!", width=5.8, height=1.35, color=BLUE)
        s = self.box("Payment API\nNo Deduplication", width=5.8, height=1.35, color=ACCENT)
        l = self.box("Ledger DB\nCharged $100 (2x!)", width=5.8, height=1.35, color=BAD)
        stack = VGroup(c, s, l).arrange(DOWN, buff=0.7).move_to(UP * 0.6)

        self.play(FadeIn(c), FadeIn(s), FadeIn(l), run_time=1.0)
        a1 = Arrow(c.get_bottom(), s.get_top(), color=BLUE, buff=0.1, stroke_width=4)
        a2 = Arrow(s.get_bottom(), l.get_top(), color=BAD, buff=0.1, stroke_width=4)
        self.play(Create(a1), Create(a2), run_time=1.4)

        cap = self.caption("Without idempotency, every network retry risks charging twice", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B01_IdempotencyKeyConcept(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Idempotency Keys Make Retries Safe")
        self.play(FadeIn(h), run_time=0.8)

        c = self.box("Client (3 Retries)\nIdempotency-Key: uuid-9f3a", width=5.8, height=1.4, color=BLUE)
        s = self.box("Idempotent API\nDeduplicates Key", width=5.8, height=1.4, color=ACCENT)
        l = self.box("Ledger DB\nCharged ONCE ($50)", width=5.8, height=1.4, color=GOOD)
        stack = VGroup(c, s, l).arrange(DOWN, buff=0.7).move_to(UP * 0.6)

        self.play(FadeIn(c), FadeIn(s), FadeIn(l), run_time=1.0)
        a1 = Arrow(c.get_bottom(), s.get_top(), color=BLUE, buff=0.1, stroke_width=4)
        a2 = Arrow(s.get_bottom(), l.get_top(), color=GOOD, buff=0.1, stroke_width=4)
        self.play(Create(a1), Create(a2), run_time=1.4)

        cap = self.caption("Repeated requests with the same key produce the same result once", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B02_ClientGeneratedUUID(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Client UUID Lifecycle: Retry vs New Order")
        self.play(FadeIn(h), run_time=0.8)

        o1 = self.box("Order #101 (Retries)\nReuses uuid-A", width=5.8, height=1.5, color=GOOD)
        o1.move_to(UP * 2.2)

        o2 = self.box("Order #102 (New Purchase)\nGenerates Fresh uuid-B", width=5.8, height=1.5, color=ACCENT)
        o2.move_to(DOWN * 0.8)

        self.play(FadeIn(o1), FadeIn(o2), run_time=1.4)

        cap = self.caption("Reuse the same UUID on retries; generate a new UUID per purchase", color=BLUE)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(7.0)


class B03_AtomicCheckAndLock(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Atomic Check-and-Lock Prevents Races")
        self.play(FadeIn(h), run_time=0.8)

        req = self.box("Atomic INSERT uuid-A\nWHERE NOT EXISTS", width=5.8, height=1.35, color=BLUE)
        lock = self.box("Key Store Status\nIN_PROGRESS Lock", width=5.8, height=1.35, color=ACCENT)
        res = self.box("Req 1 -> Ledger\nConcurrent Retry -> 409", width=5.8, height=1.35, color=GOOD)
        stack = VGroup(req, lock, res).arrange(DOWN, buff=0.7).move_to(UP * 0.6)

        self.play(FadeIn(req), FadeIn(lock), FadeIn(res), run_time=1.0)
        a1 = Arrow(req.get_bottom(), lock.get_top(), color=ACCENT, buff=0.1, stroke_width=4)
        a2 = Arrow(lock.get_bottom(), res.get_top(), color=GOOD, buff=0.1, stroke_width=4)
        self.play(Create(a1), Create(a2), run_time=1.4)

        cap = self.caption("Atomic insert-if-absent blocks concurrent retries before the ledger", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B04_CachedResponseReplay(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Completed Requests Replay Cached Responses")
        self.play(FadeIn(h), run_time=0.8)

        r = self.box("Client Retry\nKey: uuid-A", width=5.8, height=1.35, color=BLUE)
        c = self.box("Idempotency Store\nStored: 200 OK | tx_id=88", width=5.8, height=1.35, color=GOOD)
        l = self.box("Payment Ledger\nSKIPPED (Safe Replay)", width=5.8, height=1.35, color=MUTED)
        stack = VGroup(r, c, l).arrange(DOWN, buff=0.7).move_to(UP * 0.6)

        self.play(FadeIn(r), FadeIn(c), FadeIn(l), run_time=1.0)
        a1 = Arrow(r.get_bottom(), c.get_top(), color=GOOD, buff=0.1, stroke_width=4)
        self.play(Create(a1), run_time=1.2)

        cap = self.caption("Retries receive the stored response without re-running payment", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.2)


class B05_PayloadMismatchGuard(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Payload Fingerprinting Prevents Key Misuse")
        self.play(FadeIn(h), run_time=0.8)

        orig = self.box("Stored: uuid-A + $50\nHash: 9a1c", width=5.8, height=1.35, color=GOOD)
        bad_req = self.box("Retry: uuid-A + $99\nHash: 4f0e (Mismatch!)", width=5.8, height=1.35, color=BAD)
        err = self.box("422 Unprocessable Entity\nRequest Rejected", width=5.8, height=1.35, color=BAD)
        stack = VGroup(orig, bad_req, err).arrange(DOWN, buff=0.7).move_to(UP * 0.6)

        self.play(FadeIn(orig), FadeIn(bad_req), FadeIn(err), run_time=1.0)
        a1 = Arrow(bad_req.get_bottom(), err.get_top(), color=BAD, buff=0.1, stroke_width=4)
        self.play(Create(a1), run_time=1.2)

        cap = self.caption("Hashing the request body catches key reuse with new parameters", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.2)


class B06_KeyTTLExpiration(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("24-Hour TTL Keeps Key Storage Bounded")
        self.play(FadeIn(h), run_time=0.8)

        s = self.box("Idempotency Store\nActive Keys (0 - 24h)", width=5.8, height=1.45, color=BLUE)
        s.move_to(UP * 2.8)

        ttl = self.badge("TTL = 24 HOURS", color=ACCENT).move_to(UP * 0.7)

        p = self.box("Auto-Evicted\nBounded Memory", width=5.8, height=1.45, color=GOOD)
        p.move_to(DOWN * 1.4)

        self.play(FadeIn(s), FadeIn(ttl), run_time=1.0)
        a1 = Arrow(s.get_bottom(), ttl.get_top(), color=ACCENT, buff=0.12, stroke_width=4)
        a2 = Arrow(ttl.get_bottom(), p.get_top(), color=GOOD, buff=0.12, stroke_width=4)
        self.play(Create(a1), Create(a2), FadeIn(p), run_time=1.4)

        cap = self.caption("Expiring keys after 24 hours balances retry safety with cost", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B07_ProductionIdempotencyFlow(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Production Payment Idempotency Pattern")
        self.play(FadeIn(h), run_time=0.8)

        p1 = self.box("1. Atomic IN_PROGRESS Lock", width=6.0, height=1.3, color=BLUE)
        p2 = self.box("2. Payload Hash (422 Guard)", width=6.0, height=1.3, color=ACCENT)
        p3 = self.box("3. Cached Replay (24h TTL)", width=6.0, height=1.3, color=GOOD)
        stack = VGroup(p1, p2, p3).arrange(DOWN, buff=0.6).move_to(UP * 0.6)

        self.play(FadeIn(p1), FadeIn(p2), FadeIn(p3), run_time=1.4)

        cap = self.caption("Combine locks, payload hashes, and response caching for safe retries", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(7.0)
