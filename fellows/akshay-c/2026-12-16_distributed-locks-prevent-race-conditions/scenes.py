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


class B00_ConcurrentRaceCondition(BrutalistScene):
    def construct(self):
        h = self.heading("Concurrent Writes Cause Lost Updates")
        self.play(FadeIn(h), run_time=0.8)

        w_a = self.box("Server A", width=2.6, height=1.1, color=BLUE, border_color=BORDER)
        w_a.move_to(LEFT * 4.4 + UP * 1.2)
        w_b = self.box("Server B", width=2.6, height=1.1, color=ACCENT, border_color=BORDER)
        w_b.move_to(LEFT * 4.4 + DOWN * 1.0)

        db = self.box("Inventory DB\nstock = 1", width=3.2, height=1.6, color=FG, border_color=BORDER, font_size=26)
        db.move_to(RIGHT * 0.6 + UP * 0.1)

        out = self.box("Result: Oversold\n2 Orders, 1 Item", width=3.3, height=1.4, color=BAD, border_color=BORDER, font_size=24)
        out.move_to(RIGHT * 4.6 + UP * 0.1)

        self.play(FadeIn(w_a), FadeIn(w_b), FadeIn(db), run_time=1.0)

        r_a = Arrow(w_a.get_right(), db.get_left() + UP * 0.35, color=BLUE, buff=0.15, stroke_width=4)
        r_b = Arrow(w_b.get_right(), db.get_left() + DOWN * 0.35, color=ACCENT, buff=0.15, stroke_width=4)
        lbl_a = self.badge("READ 1 -> WRITE 0", color=BLUE).next_to(r_a, UP, buff=0.12)
        lbl_b = self.badge("READ 1 -> WRITE 0", color=ACCENT).next_to(r_b, DOWN, buff=0.12)

        self.play(Create(r_a), Create(r_b), FadeIn(lbl_a), FadeIn(lbl_b), run_time=1.6)
        self.wait(1.0)

        crash_arrow = Arrow(db.get_right(), out.get_left(), color=BAD, buff=0.15, stroke_width=4)
        self.play(Create(crash_arrow), FadeIn(out), run_time=1.2)

        cap = self.caption("Without mutual exclusion, concurrent reads overwrite each other", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(4.6)


class B01_DistributedLockConcept(BrutalistScene):
    def construct(self):
        h = self.heading("Distributed Lock: Cluster Mutual Exclusion")
        self.play(FadeIn(h), run_time=0.8)

        s1 = self.box("Server 1", width=2.4, height=0.95, color=GOOD, border_color=BORDER)
        s2 = self.box("Server 2", width=2.4, height=0.95, color=MUTED, border_color=BORDER)
        s3 = self.box("Server 3", width=2.4, height=0.95, color=MUTED, border_color=BORDER)
        servers = VGroup(s1, s2, s3).arrange(DOWN, buff=0.45).move_to(LEFT * 4.5 + UP * 0.1)

        coord = self.box("Lock Coordinator\n1 Holder at a Time", width=3.4, height=1.6, color=ACCENT, border_color=BORDER, font_size=26)
        coord.move_to(ORIGIN + UP * 0.1)

        crit = self.box("Critical Section\nUpdate DB Row", width=3.1, height=1.5, color=GOOD, border_color=BORDER, font_size=26)
        crit.move_to(RIGHT * 4.6 + UP * 0.1)

        self.play(FadeIn(servers), FadeIn(coord), FadeIn(crit), run_time=1.0)

        a1 = Arrow(s1.get_right(), coord.get_left() + UP * 0.4, color=GOOD, buff=0.15, stroke_width=4)
        a2 = Arrow(s2.get_right(), coord.get_left(), color=BAD, buff=0.15, stroke_width=4)
        a3 = Arrow(s3.get_right(), coord.get_left() + DOWN * 0.4, color=BAD, buff=0.15, stroke_width=4)

        b_grant = self.badge("GRANTED", color=GOOD).next_to(a1, UP, buff=0.10)
        b_wait = self.badge("BLOCKED", color=BAD).next_to(a3, DOWN, buff=0.10)

        self.play(Create(a1), Create(a2), Create(a3), FadeIn(b_grant), FadeIn(b_wait), run_time=1.6)

        pass_arrow = Arrow(coord.get_right(), crit.get_left(), color=GOOD, buff=0.15, stroke_width=5)
        self.play(Create(pass_arrow), run_time=1.0)

        cap = self.caption("An external coordinator serializes access across independent hosts", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(4.8)


class B02_LeaseTTLRecovery(BrutalistScene):
    def construct(self):
        h = self.heading("Leases (TTL) Prevent Permanent Deadlock")
        self.play(FadeIn(h), run_time=0.8)

        no_ttl = self.box("No TTL: Crash = Deadlock\nOther Nodes Block Forever", width=5.4, height=2.2, color=BAD, border_color=BORDER, font_size=26)
        no_ttl.move_to(LEFT * 3.3 + UP * 0.2)

        with_ttl = self.box("With TTL: 30s Lease\nAuto-Expires on Crash", width=5.4, height=2.2, color=GOOD, border_color=BORDER, font_size=26)
        with_ttl.move_to(RIGHT * 3.3 + UP * 0.2)

        self.play(FadeIn(no_ttl), FadeIn(with_ttl), run_time=1.2)

        b_dead = self.badge("LOCK STUCK", color=BAD).next_to(no_ttl, DOWN, buff=0.35)
        b_free = self.badge("AUTO-RELEASED", color=GOOD).next_to(with_ttl, DOWN, buff=0.35)

        self.play(FadeIn(b_dead), FadeIn(b_free), run_time=1.2)

        cap = self.caption("Every distributed lock needs a bounded expiration lease", color=FG)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B03_AtomicAcquireRelease(BrutalistScene):
    def construct(self):
        h = self.heading("Atomic Acquire & Owner-Verified Release")
        self.play(FadeIn(h), run_time=0.8)

        acq = self.box("1. Acquire (Atomic)\nSET key uuid NX PX 30000", width=5.6, height=1.8, color=BLUE, border_color=BORDER, font_size=26)
        acq.move_to(LEFT * 3.3 + UP * 0.6)

        rel = self.box("2. Release (Lua Script)\nIF GET(key) == uuid THEN DEL", width=5.6, height=1.8, color=GOOD, border_color=BORDER, font_size=26)
        rel.move_to(RIGHT * 3.3 + UP * 0.6)

        self.play(FadeIn(acq), run_time=1.0)
        arrow = Arrow(acq.get_right(), rel.get_left(), color=ACCENT, buff=0.15, stroke_width=4)
        self.play(Create(arrow), FadeIn(rel), run_time=1.2)

        note = self.box("Unique UUID prevents Worker A from deleting Worker B's lock", width=10.8, height=1.1, color=FG, border_color=BORDER, font_size=25)
        note.move_to(DOWN * 1.35)
        self.play(FadeIn(note), run_time=1.0)

        cap = self.caption("Never use plain DEL without checking the owner token", color=ACCENT)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.2)


class B04_StaleWorkerGCPause(BrutalistScene):
    def construct(self):
        h = self.heading("The GC Pause Hazard: Stale Lock Writes")
        self.play(FadeIn(h), run_time=0.8)

        t_line = Line(LEFT * 5.8, RIGHT * 5.8, color=BORDER, stroke_width=4).move_to(DOWN * 0.4)
        self.play(Create(t_line), run_time=0.8)

        s1 = self.box("1. A Acquires\nLease 30s", width=2.5, height=1.2, color=BLUE, border_color=BORDER, font_size=24)
        s1.move_to(LEFT * 4.5 + UP * 1.1)

        s2 = self.box("2. A GC Pause\nLease Expires", width=2.6, height=1.2, color=ACCENT, border_color=BORDER, font_size=24)
        s2.move_to(LEFT * 1.5 + UP * 1.1)

        s3 = self.box("3. B Acquires\nWrites DB", width=2.5, height=1.2, color=GOOD, border_color=BORDER, font_size=24)
        s3.move_to(RIGHT * 1.5 + UP * 1.1)

        s4 = self.box("4. A Wakes Up\nCorrupts Data", width=2.6, height=1.2, color=BAD, border_color=BORDER, font_size=24)
        s4.move_to(RIGHT * 4.5 + UP * 1.1)

        self.play(FadeIn(s1), run_time=0.8)
        self.play(FadeIn(s2), run_time=0.9)
        self.play(FadeIn(s3), run_time=0.9)
        self.play(FadeIn(s4), run_time=1.0)

        warn = self.badge("SPLIT-BRAIN WRITE", color=BAD).move_to(DOWN * 1.45)
        self.play(FadeIn(warn), run_time=0.8)

        cap = self.caption("A client pause longer than the TTL breaks mutual exclusion", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(4.0)


class B05_FencingTokens(BrutalistScene):
    def construct(self):
        h = self.heading("Fencing Tokens Guard the Storage Layer")
        self.play(FadeIn(h), run_time=0.8)

        lock_svc = self.box("Lock Service\nIssues Monotonic Tokens", width=3.3, height=1.6, color=ACCENT, border_color=BORDER, font_size=25)
        lock_svc.move_to(LEFT * 4.5 + UP * 0.2)

        w_b = self.box("Worker B\nToken #34 (New)", width=2.9, height=1.2, color=GOOD, border_color=BORDER, font_size=25)
        w_b.move_to(UP * 1.2)
        w_a = self.box("Stale Worker A\nToken #33 (Old)", width=2.9, height=1.2, color=BAD, border_color=BORDER, font_size=25)
        w_a.move_to(DOWN * 0.9)

        storage = self.box("Storage Layer\nMax Seen = #34", width=3.3, height=1.8, color=FG, border_color=BORDER, font_size=26)
        storage.move_to(RIGHT * 4.5 + UP * 0.2)

        self.play(FadeIn(lock_svc), FadeIn(w_b), FadeIn(w_a), FadeIn(storage), run_time=1.2)

        ab = Arrow(w_b.get_right(), storage.get_left() + UP * 0.4, color=GOOD, buff=0.15, stroke_width=4)
        aa = Arrow(w_a.get_right(), storage.get_left() + DOWN * 0.4, color=BAD, buff=0.15, stroke_width=4)
        b_ok = self.badge("ACCEPT #34", color=GOOD).next_to(ab, UP, buff=0.10)
        b_no = self.badge("REJECT #33", color=BAD).next_to(aa, DOWN, buff=0.10)

        self.play(Create(ab), FadeIn(b_ok), run_time=1.1)
        self.play(Create(aa), FadeIn(b_no), run_time=1.1)

        cap = self.caption("Storage rejects any write with a token older than the highest seen", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.0)


class B06_ConsensusVsSingleNode(BrutalistScene):
    def construct(self):
        h = self.heading("Single-Node Redis vs Raft Consensus")
        self.play(FadeIn(h), run_time=0.8)

        single = self.box("Single-Node / Async Redis\nFast, Low Latency\nFailover Can Lose Locks", width=5.4, height=2.6, color=ACCENT, border_color=BORDER, font_size=26)
        single.move_to(LEFT * 3.3 + UP * 0.2)

        raft = self.box("Consensus (etcd / ZooKeeper)\nRaft Quorum Replication\nStrict Safety, Higher Latency", width=5.4, height=2.6, color=GOOD, border_color=BORDER, font_size=26)
        raft.move_to(RIGHT * 3.3 + UP * 0.2)

        self.play(FadeIn(single), FadeIn(raft), run_time=1.4)

        b1 = self.badge("EFFICIENCY / BEST-EFFORT", color=ACCENT).next_to(single, DOWN, buff=0.30)
        b2 = self.badge("CORRECTNESS / QUORUM", color=GOOD).next_to(raft, DOWN, buff=0.30)
        self.play(FadeIn(b1), FadeIn(b2), run_time=1.0)

        cap = self.caption("Choose consensus-backed locks when duplicate work causes data loss", color=FG)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B07_ProductionArchitecture(BrutalistScene):
    def construct(self):
        h = self.heading("Production Distributed Locking Checklist")
        self.play(FadeIn(h), run_time=0.8)

        p1 = self.box("1. Short TTL + Heartbeat\nRenew while healthy,\nexpire fast on crash", width=3.7, height=2.5, color=BLUE, border_color=BORDER, font_size=25)
        p2 = self.box("2. Unique Owner Token\nSET NX PX + Lua script\nverifies ownership", width=3.7, height=2.5, color=ACCENT, border_color=BORDER, font_size=25)
        p3 = self.box("3. Storage Fencing\nMonotonic token checked\non every DB write", width=3.7, height=2.5, color=GOOD, border_color=BORDER, font_size=25)

        pillars = VGroup(p1, p2, p3).arrange(RIGHT, buff=0.45).move_to(UP * 0.2)

        self.play(FadeIn(p1), run_time=0.9)
        self.play(FadeIn(p2), run_time=0.9)
        self.play(FadeIn(p3), run_time=0.9)

        cap = self.caption("Combine leases, atomic release, and fencing for safe coordination", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.7)
