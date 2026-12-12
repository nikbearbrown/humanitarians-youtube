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

    def box(self, label, width=5.6, height=0.88, color=FG, border_color=BORDER, font_size=26, fill_color=BG, fill_opacity=0.9):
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

    def badge(self, label, color=GOOD, border_color=BORDER, font_size=26, width=5.6, height=0.68, fill_color=BG, fill_opacity=0.9):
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


class B00_VolatileMemoryCrash(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Volatile Memory & Power Failure")
        self.play(FadeIn(head), run_time=0.6)

        client = self.box("TXN COMMIT", width=4.6, height=0.95, color=FG).move_to(UP * 3.7)
        ram = self.box("RAM BUFFER POOL\n(DIRTY PAGE: $50 -> $90)", width=5.8, height=1.25, color=ACCENT).move_to(UP * 1.4)
        crash = self.badge("POWER LOSS -> DATA LOST!", color=BAD, width=5.4, height=0.72).move_to(DOWN * 0.4)
        disk = self.box("B-TREE DISK PAGES\n(STALE: $50)", width=5.4, height=1.2, color=BLUE).move_to(DOWN * 2.3)

        a1 = Arrow(client.get_bottom(), ram.get_top(), buff=0.16, color=FG, stroke_width=4)
        cap = self.caption("Unflushed dirty pages in RAM vanish on crash", color=BAD)

        self.play(FadeIn(client), FadeIn(ram), FadeIn(disk), run_time=0.8)
        self.play(GrowArrow(a1), run_time=0.7)
        self.play(FadeIn(crash), FadeIn(cap), run_time=0.8)
        self.wait(4.0)


class B01_WriteAheadLogConcept(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("The Write-Ahead Log Protocol")
        self.play(FadeIn(head), run_time=0.6)

        client = self.box("CLIENT WRITE", width=4.8, height=0.95, color=FG, font_size=28).move_to(UP * 3.8)
        wal = self.box("1. APPEND WAL", width=5.6, height=1.05, color=GOOD, font_size=28).move_to(UP * 1.7)
        fast = self.badge("SEQUENTIAL I/O: FAST", color=GOOD, width=5.2, font_size=28).move_to(UP * 0.45)
        ram = self.box("2. UPDATE RAM", width=5.6, height=1.05, color=BLUE, font_size=28).move_to(DOWN * 1.1)
        disk = self.box("DATA FILES (ASYNC)", width=5.6, height=0.95, color=MUTED, font_size=28).move_to(DOWN * 2.8)

        a1 = Arrow(client.get_bottom(), wal.get_top(), buff=0.16, color=GOOD, stroke_width=4)
        a2 = Arrow(fast.get_bottom(), ram.get_top(), buff=0.16, color=BLUE, stroke_width=4)
        a3 = Arrow(ram.get_bottom(), disk.get_top(), buff=0.16, color=BORDER, stroke_width=4)
        cap = self.caption("Log every change sequentially before modifying data pages", color=GOOD)

        self.play(FadeIn(client), FadeIn(wal), FadeIn(fast), run_time=0.8)
        self.play(GrowArrow(a1), FadeIn(ram), GrowArrow(a2), run_time=0.8)
        self.play(FadeIn(disk), GrowArrow(a3), FadeIn(cap), run_time=0.7)
        self.wait(3.8)


class B02_LogSequenceNumber(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Anatomy of a WAL Record")
        self.play(FadeIn(head), run_time=0.6)

        f1 = self.box("LSN: 1042  (Order)", width=6.0, height=1.0, color=ACCENT, font_size=30).move_to(UP * 3.2)
        f2 = self.box("TXN: 88  (ID)", width=6.0, height=1.0, color=BLUE, font_size=30).move_to(UP * 1.7)
        f3 = self.box("DELTA: $50 to $90", width=6.0, height=1.0, color=FG, font_size=30).move_to(UP * 0.2)
        f4 = self.box("CRC32: 0x9F2A", width=6.0, height=1.0, color=GOOD, font_size=30).move_to(DOWN * 1.3)

        b1 = self.badge("Torn-Write Guard & Ordering", color=GOOD, width=5.8, height=0.72, font_size=28).move_to(DOWN * 2.8)
        cap = self.caption("Every WAL entry is ordered by LSN and protected by a checksum", color=FG)

        self.play(FadeIn(f1), FadeIn(f2), FadeIn(f3), FadeIn(f4), run_time=1.0)
        self.play(FadeIn(b1), FadeIn(cap), run_time=0.7)
        self.wait(4.0)


class B03_FsyncDurabilityBoundary(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("The fsync() Durability Boundary")
        self.play(FadeIn(head), run_time=0.6)

        wal_buf = self.box("WAL BUFFER (RAM)", width=5.4, height=1.0, color=BLUE).move_to(UP * 3.7)
        os_cache = self.box("OS PAGE CACHE (VOLATILE)", width=5.6, height=1.0, color=ACCENT).move_to(UP * 1.6)
        nv_disk = self.box("NON-VOLATILE DISK SECTORS", width=5.8, height=1.05, color=GOOD).move_to(DOWN * 0.6)
        ack = self.badge("RETURN COMMIT ACK TO CLIENT", color=GOOD, width=5.8, height=0.75).move_to(DOWN * 2.4)

        a1 = Arrow(wal_buf.get_bottom(), os_cache.get_top(), buff=0.14, color=FG, stroke_width=4)
        a2 = Arrow(os_cache.get_bottom(), nv_disk.get_top(), buff=0.14, color=GOOD, stroke_width=5)
        a3 = Arrow(nv_disk.get_bottom(), ack.get_top(), buff=0.14, color=GOOD, stroke_width=4)

        l1 = self.badge("write()", color=MUTED, width=2.2, height=0.56).next_to(a1, RIGHT, buff=0.2)
        l2 = self.badge("fsync()", color=GOOD, width=2.2, height=0.56).next_to(a2, RIGHT, buff=0.2)
        # Keep badges inside x <= 3.7
        l1.shift(LEFT * 1.1)
        l2.shift(LEFT * 1.1)

        cap = self.caption("Commit succeeds only after fsync() persists bytes to disk", color=GOOD)

        self.play(FadeIn(wal_buf), FadeIn(os_cache), FadeIn(nv_disk), run_time=0.8)
        self.play(GrowArrow(a1), FadeIn(l1), run_time=0.7)
        self.play(GrowArrow(a2), FadeIn(l2), run_time=0.7)
        self.play(GrowArrow(a3), FadeIn(ack), FadeIn(cap), run_time=0.7)
        self.wait(3.5)


class B04_RedoCrashRecovery(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Crash Recovery: Forward WAL Replay")
        self.play(FadeIn(head), run_time=0.6)

        r1 = self.box("LSN 101: TXN 88", width=5.6, height=0.9, color=GOOD).move_to(UP * 3.6)
        r2 = self.box("LSN 102: COMMIT 88", width=5.6, height=0.9, color=GOOD).move_to(UP * 2.3)
        redo = self.badge("REDO -> RESTORE TO PAGES", color=GOOD, width=5.6, height=0.72).move_to(UP * 0.9)

        r3 = self.box("LSN 103: TXN 89 (NO COMMIT)", width=5.8, height=0.9, color=BAD).move_to(DOWN * 0.9)
        undo = self.badge("UNDO / ROLLBACK", color=BAD, width=4.8, height=0.72).move_to(DOWN * 2.3)

        a_redo = Arrow(r2.get_bottom(), redo.get_top(), buff=0.14, color=GOOD, stroke_width=4)
        a_undo = Arrow(r3.get_bottom(), undo.get_top(), buff=0.14, color=BAD, stroke_width=4)
        cap = self.caption("Scan from checkpoint: replay committed changes, discard incomplete ones", color=FG)

        self.play(FadeIn(r1), FadeIn(r2), GrowArrow(a_redo), FadeIn(redo), run_time=0.9)
        self.play(FadeIn(r3), GrowArrow(a_undo), FadeIn(undo), run_time=0.9)
        self.play(FadeIn(cap), run_time=0.6)
        self.wait(4.0)


class B05_CheckpointTruncation(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Checkpointing & Log Truncation")
        self.play(FadeIn(head), run_time=0.6)

        s1 = self.box("WAL SEG 001 (RECYCLED)", width=5.6, height=0.88, color=MUTED).move_to(UP * 3.5)
        s2 = self.box("WAL SEG 002 (RECYCLED)", width=5.6, height=0.88, color=MUTED).move_to(UP * 2.2)
        s3 = self.box("WAL SEG 003 (ACTIVE)", width=5.6, height=0.88, color=GOOD).move_to(UP * 0.9)
        s4 = self.box("WAL SEG 004 (ACTIVE)", width=5.6, height=0.88, color=GOOD).move_to(DOWN * 0.4)

        ckpt = self.badge("CHECKPOINT LSN POINTER", color=ACCENT, width=5.4, height=0.72).move_to(DOWN * 1.8)
        flush = self.badge("DIRTY PAGES FLUSHED TO DISK", color=BLUE, width=5.6, height=0.72).move_to(DOWN * 2.9)
        cap = self.caption("Checkpoints flush dirty pages so old WAL segments can be reclaimed", color=ACCENT)

        self.play(FadeIn(s1), FadeIn(s2), FadeIn(s3), FadeIn(s4), run_time=0.9)
        self.play(FadeIn(ckpt), FadeIn(flush), FadeIn(cap), run_time=0.9)
        self.wait(4.2)


class B06_GroupCommitBatching(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Group Commit Batching")
        self.play(FadeIn(head), run_time=0.6)

        t1 = self.box("TXN A", width=1.9, height=0.85, color=FG).move_to(LEFT * 2.2 + UP * 3.4)
        t2 = self.box("TXN B", width=1.9, height=0.85, color=FG).move_to(UP * 3.4)
        t3 = self.box("TXN C", width=1.9, height=0.85, color=FG).move_to(RIGHT * 2.2 + UP * 3.4)

        batch = self.box("SHARED WAL BATCH BUFFER", width=5.8, height=1.2, color=ACCENT).move_to(UP * 1.2)
        fsync_box = self.box("1x fsync() TO DISK", width=5.2, height=1.05, color=GOOD).move_to(DOWN * 0.9)
        acks = self.badge("3x CLIENT ACKS", color=GOOD, width=4.8, height=0.75).move_to(DOWN * 2.6)

        a1 = Arrow(t1.get_bottom(), batch.get_top() + LEFT * 1.8, buff=0.14, color=FG, stroke_width=3)
        a2 = Arrow(t2.get_bottom(), batch.get_top(), buff=0.14, color=FG, stroke_width=3)
        a3 = Arrow(t3.get_bottom(), batch.get_top() + RIGHT * 1.8, buff=0.14, color=FG, stroke_width=3)
        a4 = Arrow(batch.get_bottom(), fsync_box.get_top(), buff=0.16, color=GOOD, stroke_width=5)
        a5 = Arrow(fsync_box.get_bottom(), acks.get_top(), buff=0.16, color=GOOD, stroke_width=4)

        cap = self.caption("Amortize fsync() latency across many concurrent transactions", color=GOOD)

        self.play(FadeIn(t1), FadeIn(t2), FadeIn(t3), FadeIn(batch), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), GrowArrow(a3), run_time=0.7)
        self.play(FadeIn(fsync_box), GrowArrow(a4), run_time=0.7)
        self.play(GrowArrow(a5), FadeIn(acks), FadeIn(cap), run_time=0.7)
        self.wait(3.5)


class B07_ProductionDatabaseWAL(BrutalistPortraitScene):
    def construct(self):
        head = self.heading("Production WAL & Replication")
        self.play(FadeIn(head), run_time=0.6)

        primary = self.box("PRIMARY DB (RAM + DATA)", width=5.8, height=1.05, color=FG).move_to(UP * 3.6)
        wal_stream = self.box("APPEND-ONLY WAL STREAM", width=5.8, height=1.05, color=ACCENT).move_to(UP * 1.5)
        rep1 = self.box("STANDBY REPLICA 1", width=4.8, height=0.95, color=GOOD).move_to(DOWN * 0.5)
        rep2 = self.box("STANDBY REPLICA 2", width=4.8, height=0.95, color=BLUE).move_to(DOWN * 1.8)
        engines = self.badge("POSTGRESQL | SQLITE | ROCKSDB", color=FG, width=6.0, height=0.75).move_to(DOWN * 3.1)

        a1 = Arrow(primary.get_bottom(), wal_stream.get_top(), buff=0.15, color=ACCENT, stroke_width=5)
        a2 = Arrow(wal_stream.get_bottom(), rep1.get_top(), buff=0.15, color=GOOD, stroke_width=4)
        cap = self.caption("One ordered log guarantees local ACID durability and replica sync", color=FG)

        self.play(FadeIn(primary), FadeIn(wal_stream), GrowArrow(a1), run_time=0.8)
        self.play(FadeIn(rep1), GrowArrow(a2), FadeIn(rep2), run_time=0.8)
        self.play(FadeIn(engines), FadeIn(cap), run_time=0.7)
        self.wait(4.1)
