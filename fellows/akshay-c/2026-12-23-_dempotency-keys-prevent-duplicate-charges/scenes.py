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

        title.move_to(UP * 3.45)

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
        t.move_to(DOWN * 3.40)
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
        text.move_to(rect.get_center())
        return VGroup(rect, text)

    def badge(self, label, color=ACCENT, font_size=24):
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


class B00_DuplicateChargeChaos(BrutalistScene):
    def construct(self):
        h = self.heading("Network Retries Cause Duplicate Charges")
        self.play(FadeIn(h), run_time=0.8)

        client = self.box("Mobile Client\nPOST /charge $50", width=3.3, height=1.35, color=BLUE)
        client.move_to(LEFT * 4.5 + UP * 0.2)

        srv = self.box("Payment API\nNo Deduplication", width=3.3, height=1.35, color=ACCENT)
        srv.move_to(ORIGIN + UP * 0.2)

        ledger = self.box("Ledger DB\nCharged: $100 (2x)", width=3.4, height=1.35, color=BAD)
        ledger.move_to(RIGHT * 4.5 + UP * 0.2)

        self.play(FadeIn(client), FadeIn(srv), FadeIn(ledger), run_time=1.0)

        a1 = Arrow(client.get_right() + UP * 0.3, srv.get_left() + UP * 0.3, color=BLUE, buff=0.12, stroke_width=4)
        b1 = self.badge("1. Attempt ($50) -> Timeout", color=BLUE).next_to(a1, UP, buff=0.16)
        a2 = Arrow(client.get_right() + DOWN * 0.3, srv.get_left() + DOWN * 0.3, color=BAD, buff=0.12, stroke_width=4)
        b2 = self.badge("2. Retry ($50)", color=BAD).next_to(a2, DOWN, buff=0.16)

        self.play(Create(a1), FadeIn(b1), run_time=1.2)
        self.play(Create(a2), FadeIn(b2), run_time=1.2)

        a3 = Arrow(srv.get_right(), ledger.get_left(), color=BAD, buff=0.12, stroke_width=4)
        self.play(Create(a3), run_time=1.0)

        cap = self.caption("Without idempotency, every network retry risks charging the user twice", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.0)


class B01_IdempotencyKeyConcept(BrutalistScene):
    def construct(self):
        h = self.heading("Idempotency Keys Make Retries Safe")
        self.play(FadeIn(h), run_time=0.8)

        client = self.box("Client (3 Retries)\nKey: uuid-9f3a", width=3.4, height=1.4, color=BLUE)
        client.move_to(LEFT * 4.5 + UP * 0.2)

        api = self.box("Idempotent API\nDeduplicates Key", width=3.4, height=1.4, color=ACCENT)
        api.move_to(ORIGIN + UP * 0.2)

        ledger = self.box("Ledger DB\nCharged ONCE ($50)", width=3.4, height=1.4, color=GOOD)
        ledger.move_to(RIGHT * 4.5 + UP * 0.2)

        self.play(FadeIn(client), FadeIn(api), FadeIn(ledger), run_time=1.0)

        a1 = Arrow(client.get_right(), api.get_left(), color=BLUE, buff=0.12, stroke_width=4)
        b1 = self.badge("Idempotency-Key: uuid-9f3a", color=ACCENT).next_to(a1, UP, buff=0.22)
        a2 = Arrow(api.get_right(), ledger.get_left(), color=GOOD, buff=0.12, stroke_width=4)
        b2 = self.badge("1x Execution", color=GOOD).next_to(a2, UP, buff=0.22)

        self.play(Create(a1), FadeIn(b1), run_time=1.2)
        self.play(Create(a2), FadeIn(b2), run_time=1.2)

        cap = self.caption("Repeated requests with the same key produce the exact same result once", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.5)


class B02_ClientGeneratedUUID(BrutalistScene):
    def construct(self):
        h = self.heading("Client UUID Lifecycle: Retry vs New Order")
        self.play(FadeIn(h), run_time=0.8)

        o1 = self.box("Order #101\nAttempt 1 -> uuid-A", width=4.2, height=1.25, color=BLUE)
        o1.move_to(LEFT * 3.3 + UP * 1.1)
        o1_r = self.box("Order #101 Retry\nReuses uuid-A", width=4.2, height=1.25, color=GOOD)
        o1_r.move_to(RIGHT * 3.3 + UP * 1.1)

        o2 = self.box("Order #102 (New)\nFresh uuid-B", width=4.2, height=1.25, color=ACCENT)
        o2.move_to(LEFT * 3.3 + DOWN * 1.0)
        o2_r = self.box("Separate Charge\nProcessed Independently", width=4.2, height=1.25, color=ACCENT)
        o2_r.move_to(RIGHT * 3.3 + DOWN * 1.0)

        self.play(FadeIn(o1), FadeIn(o1_r), run_time=1.0)
        a1 = Arrow(o1.get_right(), o1_r.get_left(), color=GOOD, buff=0.15, stroke_width=4)
        self.play(Create(a1), run_time=1.0)

        self.play(FadeIn(o2), FadeIn(o2_r), run_time=1.0)
        a2 = Arrow(o2.get_right(), o2_r.get_left(), color=ACCENT, buff=0.15, stroke_width=4)
        self.play(Create(a2), run_time=1.0)

        cap = self.caption("Reuse the same UUID on retries; generate a new UUID per purchase", color=BLUE)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.2)


class B03_AtomicCheckAndLock(BrutalistScene):
    def construct(self):
        h = self.heading("Atomic Check-and-Lock Prevents Races")
        self.play(FadeIn(h), run_time=0.8)

        req1 = self.box("Request 1\nINSERT uuid-A", width=3.2, height=1.25, color=GOOD)
        req1.move_to(LEFT * 4.5 + UP * 1.0)
        req2 = self.box("Concurrent Retry\nINSERT uuid-A", width=3.2, height=1.25, color=BAD)
        req2.move_to(LEFT * 4.5 + DOWN * 1.0)

        store = self.box("Redis / Postgres\nstatus: IN_PROGRESS", width=3.6, height=1.5, color=ACCENT)
        store.move_to(ORIGIN + UP * 0.0)

        out = self.box("Req 1 -> Ledger\nReq 2 -> 409 Conflict", width=3.6, height=1.5, color=GOOD)
        out.move_to(RIGHT * 4.6 + UP * 0.0)

        self.play(FadeIn(req1), FadeIn(req2), FadeIn(store), run_time=1.0)
        a1 = Arrow(req1.get_right(), store.get_left() + UP * 0.3, color=GOOD, buff=0.12, stroke_width=4)
        a2 = Arrow(req2.get_right(), store.get_left() + DOWN * 0.3, color=BAD, buff=0.12, stroke_width=4)
        self.play(Create(a1), Create(a2), run_time=1.2)

        a3 = Arrow(store.get_right(), out.get_left(), color=GOOD, buff=0.12, stroke_width=4)
        self.play(Create(a3), FadeIn(out), run_time=1.2)

        cap = self.caption("Atomic insert-if-absent blocks concurrent retries before touching the ledger", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.5)


class B04_CachedResponseReplay(BrutalistScene):
    def construct(self):
        h = self.heading("Completed Requests Replay Cached Responses")
        self.play(FadeIn(h), run_time=0.8)

        retry = self.box("Client Retry\nKey: uuid-A", width=3.0, height=1.3, color=BLUE)
        retry.move_to(LEFT * 4.6 + UP * 0.2)

        cache = self.box("Idempotency Store\n200 OK | tx_id: 88", width=3.6, height=1.45, color=GOOD)
        cache.move_to(ORIGIN + UP * 0.2)

        ledger = self.box("Payment Ledger\nSKIPPED (Safe)", width=3.2, height=1.3, color=MUTED)
        ledger.move_to(RIGHT * 4.6 + UP * 0.2)

        self.play(FadeIn(retry), FadeIn(cache), FadeIn(ledger), run_time=1.0)

        a1 = Arrow(retry.get_right(), cache.get_left() + UP * 0.2, color=BLUE, buff=0.12, stroke_width=4)
        a2 = Arrow(cache.get_left() + DOWN * 0.2, retry.get_right() + DOWN * 0.2, color=GOOD, buff=0.12, stroke_width=4)
        b_ret = self.badge("Instant 200 OK Replay", color=GOOD).next_to(a2, DOWN, buff=0.2)

        self.play(Create(a1), run_time=1.0)
        self.play(Create(a2), FadeIn(b_ret), run_time=1.2)

        cap = self.caption("Retries receive the stored HTTP status and JSON without re-running payment", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.5)


class B05_PayloadMismatchGuard(BrutalistScene):
    def construct(self):
        h = self.heading("Payload Fingerprinting Prevents Key Misuse")
        self.play(FadeIn(h), run_time=0.8)

        orig = self.box("Stored: uuid-A\n$50 -> Hash: 9a1c", width=3.4, height=1.35, color=GOOD)
        orig.move_to(LEFT * 4.4 + UP * 1.0)

        bad_req = self.box("Buggy Retry: uuid-A\n$99 -> Hash: 4f0e", width=3.4, height=1.35, color=BAD)
        bad_req.move_to(LEFT * 4.4 + DOWN * 1.0)

        guard = self.box("Hash Check\n9a1c != 4f0e", width=3.2, height=1.45, color=ACCENT)
        guard.move_to(ORIGIN + UP * 0.0)

        err = self.box("422 Error\nPayload Mismatch", width=3.3, height=1.45, color=BAD)
        err.move_to(RIGHT * 4.5 + UP * 0.0)

        self.play(FadeIn(orig), FadeIn(bad_req), FadeIn(guard), run_time=1.0)
        a1 = Arrow(orig.get_right(), guard.get_left() + UP * 0.3, color=GOOD, buff=0.12, stroke_width=4)
        a2 = Arrow(bad_req.get_right(), guard.get_left() + DOWN * 0.3, color=BAD, buff=0.12, stroke_width=4)
        self.play(Create(a1), Create(a2), run_time=1.2)

        a3 = Arrow(guard.get_right(), err.get_left(), color=BAD, buff=0.12, stroke_width=4)
        self.play(Create(a3), FadeIn(err), run_time=1.2)

        cap = self.caption("Hashing the request body catches accidental key reuse with new parameters", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.5)


class B06_KeyTTLExpiration(BrutalistScene):
    def construct(self):
        h = self.heading("24-Hour TTL Keeps Key Storage Bounded")
        self.play(FadeIn(h), run_time=0.8)

        store = self.box("Idempotency Store\nActive Keys (0 - 24h)", width=3.8, height=1.45, color=BLUE)
        store.move_to(LEFT * 4.0 + UP * 0.2)

        ttl = self.badge("TTL = 24 HOURS", color=ACCENT).move_to(ORIGIN + UP * 0.2)

        purged = self.box("Auto-Evicted\nBounded Memory", width=3.6, height=1.45, color=GOOD)
        purged.move_to(RIGHT * 4.1 + UP * 0.2)

        self.play(FadeIn(store), FadeIn(ttl), run_time=1.0)
        a1 = Arrow(store.get_right(), ttl.get_left(), color=ACCENT, buff=0.12, stroke_width=4)
        a2 = Arrow(ttl.get_right(), purged.get_left(), color=GOOD, buff=0.12, stroke_width=4)
        self.play(Create(a1), Create(a2), FadeIn(purged), run_time=1.4)

        cap = self.caption("Expiring keys after 24 hours balances retry safety with storage cost", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.5)


class B07_ProductionIdempotencyFlow(BrutalistScene):
    def construct(self):
        h = self.heading("Production Payment Idempotency Pattern")
        self.play(FadeIn(h), run_time=0.8)

        p1 = self.box("1. Atomic Lock\nIN_PROGRESS Guard", width=3.6, height=1.5, color=BLUE)
        p1.move_to(LEFT * 4.3 + UP * 0.4)

        p2 = self.box("2. Payload Hash\nReject 422 Mismatch", width=3.6, height=1.5, color=ACCENT)
        p2.move_to(ORIGIN + UP * 0.4)

        p3 = self.box("3. Cached Replay\n24h TTL Response", width=3.6, height=1.5, color=GOOD)
        p3.move_to(RIGHT * 4.3 + UP * 0.4)

        self.play(FadeIn(p1), FadeIn(p2), FadeIn(p3), run_time=1.2)

        summary = self.badge("Stripe  |  Adyen  |  Financial APIs", color=FG).move_to(DOWN * 1.4)
        self.play(FadeIn(summary), run_time=1.0)

        cap = self.caption("Combine locks, payload hashes, and response caching for safe retries", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.8)
