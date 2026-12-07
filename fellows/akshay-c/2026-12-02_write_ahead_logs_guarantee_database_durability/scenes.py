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


class B00_VolatileMemoryCrash(BrutalistScene):
    def construct(self):
        head = self.heading("Volatile Memory & Power Failure")
        self.play(FadeIn(head), run_time=0.6)

        client = self.box("TXN COMMIT", width=2.8, height=1.2, color=FG).move_to(LEFT * 5.0 + UP * 0.6)
        ram = self.box("RAM BUFFER POOL", width=3.8, height=1.4, color=ACCENT).move_to(UP * 0.6)
        disk = self.box("B-TREE DISK PAGES", width=3.6, height=1.4, color=BLUE).move_to(RIGHT * 4.8 + UP * 0.6)

        a1 = Arrow(client.get_right(), ram.get_left(), buff=0.18, color=FG, stroke_width=4)
        a2 = DashedLine(ram.get_right() + RIGHT * 0.15, disk.get_left() + LEFT * 0.15, color=MUTED, stroke_width=3)

        dirty = self.badge("DIRTY PAGE: $50 -> $90", color=ACCENT, width=3.8, height=0.68).next_to(ram, DOWN, buff=0.45)
        crash = self.badge("POWER LOSS -> DATA LOST!", color=BAD, width=4.4, height=0.72).next_to(dirty, DOWN, buff=0.35)
        stale = self.badge("STALE: $50", color=BAD, width=2.8, height=0.68).next_to(disk, DOWN, buff=0.45)

        cap = self.caption("Unflushed dirty pages in RAM vanish on crash", color=BAD)

        self.play(FadeIn(client), FadeIn(ram), FadeIn(disk), run_time=0.8)
        self.play(GrowArrow(a1), Create(a2), run_time=0.7)
        self.play(FadeIn(dirty), run_time=0.6)
        self.play(FadeIn(crash), FadeIn(stale), FadeIn(cap), run_time=0.8)
        self.wait(3.5)


class B01_WriteAheadLogConcept(BrutalistScene):
    def construct(self):
        head = self.heading("The Write-Ahead Log (WAL) Protocol")
        self.play(FadeIn(head), run_time=0.6)

        client = self.box("CLIENT WRITE", width=2.8, height=1.2, color=FG).move_to(LEFT * 5.0)
        wal = self.box("1. APPEND WAL (DISK)", width=4.2, height=1.2, color=GOOD).move_to(RIGHT * 0.5 + UP * 1.2)
        ram = self.box("2. UPDATE RAM PAGE", width=4.2, height=1.2, color=BLUE).move_to(RIGHT * 0.5 + DOWN * 1.0)
        disk = self.box("DATA FILES (ASYNC)", width=3.4, height=1.2, color=MUTED).move_to(RIGHT * 5.0 + DOWN * 1.0)

        a1 = Arrow(client.get_right(), wal.get_left(), buff=0.18, color=GOOD, stroke_width=4)
        a2 = Arrow(client.get_right(), ram.get_left(), buff=0.18, color=BLUE, stroke_width=4)
        a3 = DashedLine(ram.get_right() + RIGHT * 0.15, disk.get_left() + LEFT * 0.15, color=MUTED, stroke_width=3)

        b_fast = self.badge("SEQUENTIAL I/O: FAST", color=GOOD, width=3.6).next_to(wal, RIGHT, buff=0.35)
        cap = self.caption("Log every change sequentially before modifying data pages", color=GOOD)

        self.play(FadeIn(client), FadeIn(wal), FadeIn(ram), FadeIn(disk), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), Create(a3), run_time=0.8)
        self.play(FadeIn(b_fast), FadeIn(cap), run_time=0.7)
        self.wait(3.7)


class B02_LogSequenceNumber(BrutalistScene):
    def construct(self):
        head = self.heading("Anatomy of a WAL Record")
        self.play(FadeIn(head), run_time=0.6)

        f1 = self.box("LSN: 1042", width=2.6, height=1.3, color=ACCENT).move_to(LEFT * 4.5 + UP * 0.5)
        f2 = self.box("TXN: 88", width=2.4, height=1.3, color=BLUE).next_to(f1, RIGHT, buff=0.25)
        f3 = self.box("DELTA: $50 -> $90", width=3.8, height=1.3, color=FG).next_to(f2, RIGHT, buff=0.25)
        f4 = self.box("CRC32: 0x9F2A", width=2.8, height=1.3, color=GOOD).next_to(f3, RIGHT, buff=0.25)

        b1 = self.badge("Monotonic Order", color=ACCENT, width=2.8).next_to(f1, DOWN, buff=0.45)
        b2 = self.badge("Idempotent Redo", color=FG, width=3.2).next_to(f3, DOWN, buff=0.45)
        b3 = self.badge("Torn-Write Guard", color=GOOD, width=3.0).next_to(f4, DOWN, buff=0.45)

        cap = self.caption("Every WAL entry is ordered by LSN and protected by a checksum", color=FG)

        self.play(FadeIn(f1), FadeIn(f2), FadeIn(f3), FadeIn(f4), run_time=0.9)
        self.play(FadeIn(b1), FadeIn(b2), FadeIn(b3), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.6)
        self.wait(3.7)


class B03_FsyncDurabilityBoundary(BrutalistScene):
    def construct(self):
        head = self.heading("The fsync() Durability Boundary")
        self.play(FadeIn(head), run_time=0.6)

        wal_buf = self.box("WAL BUFFER\n(RAM)", width=3.0, height=1.4, color=BLUE).move_to(LEFT * 4.8 + UP * 0.6)
        os_cache = self.box("OS PAGE CACHE\n(VOLATILE)", width=3.4, height=1.4, color=ACCENT).move_to(LEFT * 0.2 + UP * 0.6)
        nv_disk = self.box("NON-VOLATILE\nDISK SECTORS", width=3.4, height=1.4, color=GOOD).move_to(RIGHT * 4.6 + UP * 0.6)

        a1 = Arrow(wal_buf.get_right(), os_cache.get_left(), buff=0.18, color=FG, stroke_width=4)
        a2 = Arrow(os_cache.get_right(), nv_disk.get_left(), buff=0.18, color=GOOD, stroke_width=5)

        l1 = self.badge("write()", color=MUTED, width=2.0).next_to(a1, UP, buff=0.25)
        l2 = self.badge("fsync()", color=GOOD, width=2.2).next_to(a2, UP, buff=0.25)
        ack = self.badge("RETURN COMMIT ACK TO CLIENT", color=GOOD, width=5.6, height=0.75).move_to(DOWN * 1.4)

        cap = self.caption("Commit succeeds only after fsync() persists bytes to disk", color=GOOD)

        self.play(FadeIn(wal_buf), FadeIn(os_cache), FadeIn(nv_disk), run_time=0.8)
        self.play(GrowArrow(a1), FadeIn(l1), run_time=0.7)
        self.play(GrowArrow(a2), FadeIn(l2), run_time=0.7)
        self.play(FadeIn(ack), FadeIn(cap), run_time=0.7)
        self.wait(3.5)


class B04_RedoCrashRecovery(BrutalistScene):
    def construct(self):
        head = self.heading("Crash Recovery: Forward WAL Replay")
        self.play(FadeIn(head), run_time=0.6)

        r1 = self.box("LSN 101: TXN 88", width=3.2, height=1.0, color=GOOD).move_to(LEFT * 4.2 + UP * 1.1)
        r2 = self.box("LSN 102: COMMIT 88", width=3.4, height=1.0, color=GOOD).next_to(r1, RIGHT, buff=0.35)
        r3 = self.box("LSN 103: TXN 89 (NO COMMIT)", width=4.6, height=1.0, color=BAD).next_to(r2, RIGHT, buff=0.35)

        redo = self.badge("REDO -> RESTORE TO PAGES", color=GOOD, width=4.6, height=0.75).move_to(LEFT * 2.5 + DOWN * 1.0)
        undo = self.badge("UNDO / ROLLBACK", color=BAD, width=3.6, height=0.75).move_to(RIGHT * 3.8 + DOWN * 1.0)

        a_redo = Arrow(r2.get_bottom(), redo.get_top(), buff=0.18, color=GOOD, stroke_width=4)
        a_undo = Arrow(r3.get_bottom(), undo.get_top(), buff=0.18, color=BAD, stroke_width=4)

        cap = self.caption("Scan from checkpoint: replay committed changes, discard incomplete ones", color=FG)

        self.play(FadeIn(r1), FadeIn(r2), FadeIn(r3), run_time=0.9)
        self.play(GrowArrow(a_redo), FadeIn(redo), run_time=0.8)
        self.play(GrowArrow(a_undo), FadeIn(undo), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.6)
        self.wait(3.9)


class B05_CheckpointTruncation(BrutalistScene):
    def construct(self):
        head = self.heading("Checkpointing & Log Truncation")
        self.play(FadeIn(head), run_time=0.6)

        s1 = self.box("WAL SEG 001\n(RECYCLED)", width=2.8, height=1.2, color=MUTED).move_to(LEFT * 4.8 + UP * 0.8)
        s2 = self.box("WAL SEG 002\n(RECYCLED)", width=2.8, height=1.2, color=MUTED).move_to(LEFT * 1.6 + UP * 0.8)
        s3 = self.box("WAL SEG 003\n(ACTIVE)", width=2.8, height=1.2, color=GOOD).move_to(RIGHT * 1.6 + UP * 0.8)
        s4 = self.box("WAL SEG 004\n(ACTIVE)", width=2.8, height=1.2, color=GOOD).move_to(RIGHT * 4.8 + UP * 0.8)

        ckpt = self.badge("CHECKPOINT LSN POINTER", color=ACCENT, width=4.4, height=0.75).move_to(RIGHT * 1.6 + DOWN * 1.1)
        a_ckpt = Arrow(ckpt.get_top(), s3.get_bottom(), buff=0.18, color=ACCENT, stroke_width=4)

        flush = self.badge("DIRTY PAGES FLUSHED TO DATA FILES", color=BLUE, width=5.4, height=0.75).move_to(LEFT * 3.5 + DOWN * 1.1)
        cap = self.caption("Checkpoints flush dirty pages so old WAL segments can be reclaimed", color=ACCENT)

        self.play(FadeIn(s1), FadeIn(s2), FadeIn(s3), FadeIn(s4), run_time=0.8)
        self.play(FadeIn(flush), FadeIn(ckpt), GrowArrow(a_ckpt), run_time=0.9)
        self.play(FadeIn(cap), run_time=0.6)
        self.wait(4.1)


class B06_GroupCommitBatching(BrutalistScene):
    def construct(self):
        head = self.heading("Group Commit Batching")
        self.play(FadeIn(head), run_time=0.6)

        t1 = self.box("TXN A", width=2.2, height=0.85, color=FG).move_to(LEFT * 5.0 + UP * 1.2)
        t2 = self.box("TXN B", width=2.2, height=0.85, color=FG).move_to(LEFT * 5.0)
        t3 = self.box("TXN C", width=2.2, height=0.85, color=FG).move_to(LEFT * 5.0 + DOWN * 1.2)

        batch = self.box("SHARED WAL\nBATCH BUFFER", width=3.4, height=2.2, color=ACCENT).move_to(LEFT * 0.6)
        fsync_box = self.box("1x fsync()\nTO DISK", width=2.8, height=1.5, color=GOOD).move_to(RIGHT * 3.8 + UP * 0.6)
        acks = self.badge("3x CLIENT ACKS", color=GOOD, width=3.2, height=0.75).move_to(RIGHT * 3.8 + DOWN * 1.1)

        a1 = Arrow(t1.get_right(), batch.get_left() + UP * 0.6, buff=0.15, color=FG, stroke_width=3)
        a2 = Arrow(t2.get_right(), batch.get_left(), buff=0.15, color=FG, stroke_width=3)
        a3 = Arrow(t3.get_right(), batch.get_left() + DOWN * 0.6, buff=0.15, color=FG, stroke_width=3)
        a4 = Arrow(batch.get_right(), fsync_box.get_left(), buff=0.18, color=GOOD, stroke_width=5)

        cap = self.caption("Amortize fsync() latency across many concurrent transactions", color=GOOD)

        self.play(FadeIn(t1), FadeIn(t2), FadeIn(t3), FadeIn(batch), run_time=0.8)
        self.play(GrowArrow(a1), GrowArrow(a2), GrowArrow(a3), run_time=0.7)
        self.play(FadeIn(fsync_box), GrowArrow(a4), run_time=0.7)
        self.play(FadeIn(acks), FadeIn(cap), run_time=0.7)
        self.wait(3.5)


class B07_ProductionDatabaseWAL(BrutalistScene):
    def construct(self):
        head = self.heading("Production WAL & Streaming Replication")
        self.play(FadeIn(head), run_time=0.6)

        primary = self.box("PRIMARY DB\n(RAM + DATA)", width=3.4, height=1.5, color=FG).move_to(LEFT * 4.8 + UP * 0.4)
        wal_stream = self.box("APPEND-ONLY\nWAL STREAM", width=3.4, height=1.5, color=ACCENT).move_to(ORIGIN + UP * 0.4)

        rep1 = self.box("STANDBY REPLICA 1", width=3.6, height=1.0, color=GOOD).move_to(RIGHT * 4.6 + UP * 1.3)
        rep2 = self.box("STANDBY REPLICA 2", width=3.6, height=1.0, color=BLUE).move_to(RIGHT * 4.6 + DOWN * 0.5)

        a1 = Arrow(primary.get_right(), wal_stream.get_left(), buff=0.18, color=ACCENT, stroke_width=5)
        a2 = Arrow(wal_stream.get_right(), rep1.get_left(), buff=0.18, color=GOOD, stroke_width=4)
        a3 = Arrow(wal_stream.get_right(), rep2.get_left(), buff=0.18, color=BLUE, stroke_width=4)

        engines = self.badge("POSTGRESQL  |  SQLITE  |  ROCKSDB", color=FG, width=6.4, height=0.75).move_to(DOWN * 1.8)
        cap = self.caption("One ordered log guarantees local ACID durability and replica sync", color=FG)

        self.play(FadeIn(primary), FadeIn(wal_stream), GrowArrow(a1), run_time=0.8)
        self.play(FadeIn(rep1), FadeIn(rep2), GrowArrow(a2), GrowArrow(a3), run_time=0.8)
        self.play(FadeIn(engines), FadeIn(cap), run_time=0.7)
        self.wait(4.1)
