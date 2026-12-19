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

        t.move_to(DOWN * 5.1)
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


class B00_ConcurrentRaceCondition(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Concurrent Writes Cause Lost Updates")
        self.play(FadeIn(h), run_time=0.8)

        w_a = self.box("Server A\nR: 1 -> W: 0", width=3.2, height=1.4, color=BLUE, border_color=BORDER, font_size=28)
        w_b = self.box("Server B\nR: 1 -> W: 0", width=3.2, height=1.4, color=ACCENT, border_color=BORDER, font_size=28)
        top_row = VGroup(w_a, w_b).arrange(RIGHT, buff=0.35).move_to(UP * 3.1)

        db = self.box("Inventory DB\nstock = 1", width=5.6, height=1.5, color=FG, border_color=BORDER, font_size=28)
        db.move_to(UP * 0.4)

        out = self.box("Result: Oversold\n2 Orders, 1 Item", width=5.6, height=1.5, color=BAD, border_color=BORDER, font_size=28)
        out.move_to(DOWN * 2.4)

        self.play(FadeIn(top_row), FadeIn(db), run_time=1.0)

        a1 = Arrow(w_a.get_bottom(), db.get_top() + LEFT * 1.2, color=BLUE, buff=0.15, stroke_width=4)
        a2 = Arrow(w_b.get_bottom(), db.get_top() + RIGHT * 1.2, color=ACCENT, buff=0.15, stroke_width=4)
        self.play(Create(a1), Create(a2), run_time=1.2)
        self.wait(0.8)

        a3 = Arrow(db.get_bottom(), out.get_top(), color=BAD, buff=0.15, stroke_width=4)
        self.play(Create(a3), FadeIn(out), run_time=1.2)

        cap = self.caption("Without mutual exclusion, concurrent writes overwrite", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.0)


class B01_DistributedLockConcept(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Distributed Lock: Cluster Exclusion")
        self.play(FadeIn(h), run_time=0.8)

        s1 = self.box("Node 1\nOK", width=2.0, height=1.35, color=GOOD, border_color=BORDER, font_size=28)
        s2 = self.box("Node 2\nWAIT", width=2.0, height=1.35, color=BAD, border_color=BORDER, font_size=28)
        s3 = self.box("Node 3\nWAIT", width=2.0, height=1.35, color=BAD, border_color=BORDER, font_size=28)
        servers = VGroup(s1, s2, s3).arrange(RIGHT, buff=0.25).move_to(UP * 3.1)

        coord = self.box("Lock Coordinator\n1 Holder at a Time", width=5.6, height=1.5, color=ACCENT, border_color=BORDER, font_size=28)
        coord.move_to(UP * 0.4)

        crit = self.box("Critical Section\nUpdate DB Row", width=5.6, height=1.5, color=GOOD, border_color=BORDER, font_size=28)
        crit.move_to(DOWN * 2.4)

        self.play(FadeIn(servers), FadeIn(coord), FadeIn(crit), run_time=1.0)

        a1 = Arrow(s1.get_bottom(), coord.get_top() + LEFT * 1.5, color=GOOD, buff=0.15, stroke_width=4)
        a2 = Arrow(s2.get_bottom(), coord.get_top(), color=BAD, buff=0.15, stroke_width=4)
        a3 = Arrow(s3.get_bottom(), coord.get_top() + RIGHT * 1.5, color=BAD, buff=0.15, stroke_width=4)
        self.play(Create(a1), Create(a2), Create(a3), run_time=1.4)

        pass_arrow = Arrow(coord.get_bottom(), crit.get_top(), color=GOOD, buff=0.15, stroke_width=5)
        self.play(Create(pass_arrow), run_time=1.0)

        cap = self.caption("External coordinator serializes access across hosts", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.0)


class B02_LeaseTTLRecovery(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Leases (TTL) Prevent Deadlock")
        self.play(FadeIn(h), run_time=0.8)

        no_ttl = self.box("No TTL: Crash = Deadlock\nOther Nodes Block Forever", width=6.0, height=2.0, color=BAD, border_color=BORDER, font_size=28)
        no_ttl.move_to(UP * 2.2)

        with_ttl = self.box("With TTL: 30s Lease\nAuto-Expires on Crash", width=6.0, height=2.0, color=GOOD, border_color=BORDER, font_size=28)
        with_ttl.move_to(DOWN * 1.4)

        self.play(FadeIn(no_ttl), FadeIn(with_ttl), run_time=1.2)

        b_dead = self.badge("LOCK STUCK", color=BAD).next_to(no_ttl, DOWN, buff=0.22)
        b_free = self.badge("AUTO-RELEASED", color=GOOD).next_to(with_ttl, DOWN, buff=0.22)
        self.play(FadeIn(b_dead), FadeIn(b_free), run_time=1.2)

        cap = self.caption("Every distributed lock needs a bounded expiration lease", color=FG)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B03_AtomicAcquireRelease(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Atomic Acquire & Safe Release")
        self.play(FadeIn(h), run_time=0.8)

        acq = self.box("1. Acquire (Atomic)\nSET key uuid NX PX 30000", width=6.0, height=1.7, color=BLUE, border_color=BORDER, font_size=27)
        acq.move_to(UP * 2.6)

        rel = self.box("2. Release (Lua Script)\nIF GET(key) == uuid THEN DEL", width=6.0, height=1.7, color=GOOD, border_color=BORDER, font_size=27)
        rel.move_to(UP * 0.1)

        note = self.box("Unique UUID stops Worker A\nfrom deleting Worker B's lock", width=6.0, height=1.5, color=FG, border_color=BORDER, font_size=26)
        note.move_to(DOWN * 2.5)

        self.play(FadeIn(acq), run_time=1.0)
        arrow = Arrow(acq.get_bottom(), rel.get_top(), color=ACCENT, buff=0.12, stroke_width=4)
        self.play(Create(arrow), FadeIn(rel), run_time=1.2)
        self.play(FadeIn(note), run_time=1.0)

        cap = self.caption("Never use plain DEL without checking the owner token", color=ACCENT)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.2)


class B04_StaleWorkerGCPause(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("GC Pause Hazard: Stale Writes")
        self.play(FadeIn(h), run_time=0.8)

        s1 = self.box("1. A Acquires Lease (30s)", width=5.8, height=1.15, color=BLUE, border_color=BORDER, font_size=27)
        s2 = self.box("2. A GC Pause -> Lease Expires", width=5.8, height=1.15, color=ACCENT, border_color=BORDER, font_size=27)
        s3 = self.box("3. B Acquires & Writes DB", width=5.8, height=1.15, color=GOOD, border_color=BORDER, font_size=27)
        s4 = self.box("4. A Wakes Up & Corrupts Data", width=5.8, height=1.15, color=BAD, border_color=BORDER, font_size=27)

        steps = VGroup(s1, s2, s3, s4).arrange(DOWN, buff=0.38).move_to(UP * 0.5)

        self.play(FadeIn(s1), run_time=0.8)
        self.play(FadeIn(s2), run_time=0.9)
        self.play(FadeIn(s3), run_time=0.9)
        self.play(FadeIn(s4), run_time=1.0)

        warn = self.badge("SPLIT-BRAIN WRITE", color=BAD).next_to(steps, DOWN, buff=0.35)
        self.play(FadeIn(warn), run_time=0.8)

        cap = self.caption("A client pause longer than TTL breaks mutual exclusion", color=BAD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(4.0)


class B05_FencingTokens(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Fencing Tokens Guard Storage")
        self.play(FadeIn(h), run_time=0.8)

        lock_svc = self.box("Lock Service\nIssues Monotonic Tokens", width=5.8, height=1.35, color=ACCENT, border_color=BORDER, font_size=27)
        lock_svc.move_to(UP * 3.1)

        w_b = self.box("Worker B\nToken #34", width=2.9, height=1.4, color=GOOD, border_color=BORDER, font_size=28)
        w_a = self.box("Stale A\nToken #33", width=2.9, height=1.4, color=BAD, border_color=BORDER, font_size=28)
        mid = VGroup(w_b, w_a).arrange(RIGHT, buff=0.45).move_to(UP * 0.6)

        storage = self.box("Storage Layer\nMax Seen = #34", width=5.8, height=1.55, color=FG, border_color=BORDER, font_size=28)
        storage.move_to(DOWN * 2.2)

        self.play(FadeIn(lock_svc), FadeIn(mid), FadeIn(storage), run_time=1.2)

        ab = Arrow(w_b.get_bottom(), storage.get_top() + LEFT * 1.2, color=GOOD, buff=0.15, stroke_width=4)
        aa = Arrow(w_a.get_bottom(), storage.get_top() + RIGHT * 1.2, color=BAD, buff=0.15, stroke_width=4)
        b_ok = self.badge("ACCEPT", color=GOOD).next_to(w_b, DOWN, buff=0.15)
        b_no = self.badge("REJECT", color=BAD).next_to(w_a, DOWN, buff=0.15)

        self.play(Create(ab), FadeIn(b_ok), run_time=1.1)
        self.play(Create(aa), FadeIn(b_no), run_time=1.1)

        cap = self.caption("Storage rejects any write with an older fencing token", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.0)


class B06_ConsensusVsSingleNode(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Single-Node vs Raft Consensus")
        self.play(FadeIn(h), run_time=0.8)

        single = self.box("Single-Node / Async Redis\nFast, Low Latency\nFailover Can Lose Locks", width=6.0, height=2.2, color=ACCENT, border_color=BORDER, font_size=28)
        single.move_to(UP * 2.1)

        raft = self.box("Consensus (etcd / ZooKeeper)\nRaft Quorum Replication\nStrict Safety, Higher Latency", width=6.0, height=2.2, color=GOOD, border_color=BORDER, font_size=28)
        raft.move_to(DOWN * 1.6)

        self.play(FadeIn(single), FadeIn(raft), run_time=1.4)

        b1 = self.badge("BEST-EFFORT / FAST", color=ACCENT).next_to(single, DOWN, buff=0.22)
        b2 = self.badge("QUORUM / STRICT", color=GOOD).next_to(raft, DOWN, buff=0.22)
        self.play(FadeIn(b1), FadeIn(b2), run_time=1.0)

        cap = self.caption("Use consensus locks when duplicate work corrupts data", color=FG)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(6.0)


class B07_ProductionArchitecture(BrutalistPortraitScene):
    def construct(self):
        h = self.heading("Production Locking Checklist")
        self.play(FadeIn(h), run_time=0.8)

        p1 = self.box("1. Short TTL + Heartbeat\nRenew while healthy", width=6.0, height=1.5, color=BLUE, border_color=BORDER, font_size=27)
        p2 = self.box("2. Unique Owner Token\nSET NX PX + Lua release", width=6.0, height=1.5, color=ACCENT, border_color=BORDER, font_size=27)
        p3 = self.box("3. Storage Fencing\nMonotonic token check", width=6.0, height=1.5, color=GOOD, border_color=BORDER, font_size=27)

        pillars = VGroup(p1, p2, p3).arrange(DOWN, buff=0.45).move_to(UP * 0.4)

        self.play(FadeIn(p1), run_time=0.9)
        self.play(FadeIn(p2), run_time=0.9)
        self.play(FadeIn(p3), run_time=0.9)

        cap = self.caption("Combine leases, atomic release, and storage fencing", color=GOOD)
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(5.7)
