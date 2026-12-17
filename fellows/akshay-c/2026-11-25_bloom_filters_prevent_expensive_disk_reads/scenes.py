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

    def badge(self, label, color=GOOD, border_color=BORDER, font_size=24, width=3.4, height=0.68, fill_color=BG, fill_opacity=0.9):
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


# ============================================================
# Beat B00: Random Disk Seek Bottleneck
# ============================================================
class B00_RandomDiskSeekBottleneck(BrutalistScene):
    def construct(self):
        hdr = self.heading("RANDOM DISK SEEK BOTTLENECK")
        cap = self.caption("Queries for missing keys force expensive random disk seeks across SSTables", color=BAD)
        self.add(hdr, cap)

        # Client Query
        client = self.box("READ QUERY\nKEY: 'user:99999'", width=3.2, height=2.2, color=BLUE, font_size=24).move_to(LEFT * 5.2 + UP * 0.1)

        # In-Memory Index
        mem = self.box("MEMTABLE / RAM\nINDEX SEARCH", width=3.2, height=2.2, color=ACCENT, font_size=24).move_to(LEFT * 1.0 + UP * 0.1)
        mem_tag = self.badge("KEY NOT IN RAM", color=BAD, font_size=20, width=2.8, height=0.55).next_to(mem, DOWN, buff=0.25)

        # Arrow Client -> Mem
        a1 = Arrow(client.get_right(), mem.get_left(), color=ACCENT, stroke_width=4, buff=0.15)
        a1_lbl = self.badge("LOOKUP", color=FG, font_size=18, width=1.6, height=0.45).next_to(a1, UP, buff=0.12)

        # Disk Storage Card
        disk_card = RoundedRectangle(
            width=4.8, height=4.2, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(RIGHT * 3.8 + DOWN * 0.1)
        disk_title = Text("ON-DISK SSTABLES", font="Georgia", font_size=24, color=ACCENT, weight=BOLD).next_to(disk_card.get_top(), DOWN, buff=0.22)

        s1 = self.badge("SSTable 01 (100MB Disk)", color=MUTED, font_size=20, width=4.2, height=0.58).move_to(disk_card.get_center() + UP * 0.65)
        s2 = self.badge("SSTable 02 (500MB Disk)", color=MUTED, font_size=20, width=4.2, height=0.58).move_to(disk_card.get_center() + UP * 0.0)
        s3 = self.badge("SSTable 03 (2GB Disk)", color=MUTED, font_size=20, width=4.2, height=0.58).move_to(disk_card.get_center() + DOWN * 0.65)
        seek_penalty = self.badge("10-20ms RANDOM DISK SEEK", color=BAD, font_size=20, width=4.2, height=0.58).next_to(disk_card.get_bottom(), UP, buff=0.22)

        # Arrow Mem -> Disk
        a2 = Arrow(mem.get_right(), disk_card.get_left(), color=BAD, stroke_width=4, buff=0.15)
        a2_lbl = self.badge("DISK I/O STALL", color=BAD, font_size=18, width=2.2, height=0.45).next_to(a2, UP, buff=0.12)

        self.play(FadeIn(client), FadeIn(mem), FadeIn(mem_tag), FadeIn(disk_card), FadeIn(disk_title), FadeIn(VGroup(s1, s2, s3, seek_penalty)))
        self.wait(3.5)
        self.play(GrowArrow(a1), FadeIn(a1_lbl), GrowArrow(a2), FadeIn(a2_lbl))
        self.wait(6.0)


# ============================================================
# Beat B01: Bloom Filter Concept
# ============================================================
class B01_BloomFilterConcept(BrutalistScene):
    def construct(self):
        hdr = self.heading("BLOOM FILTER GATEKEEPER")
        cap = self.caption("An ultra-compact in-memory gatekeeper delivering instant membership verdicts", color=GOOD)
        self.add(hdr, cap)

        # Incoming Query Card
        query_box = self.box("INCOMING QUERY\nKEY: 'id:4812'", width=3.2, height=2.4, color=BLUE, font_size=24).move_to(LEFT * 5.2 + UP * 0.0)

        # Center Bloom Filter Card
        bf_card = RoundedRectangle(
            width=5.2, height=4.2, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(LEFT * 0.2 + UP * 0.0)
        bf_title = Text("IN-MEMORY BLOOM FILTER", font="Georgia", font_size=24, color=ACCENT, weight=BOLD).next_to(bf_card.get_top(), DOWN, buff=0.25)
        bf_sub = Text("Probabilistic Set Membership", font="Georgia", font_size=20, color=MUTED).next_to(bf_title, DOWN, buff=0.12)

        verdict1 = self.badge("DEFINITELY NOT IN SET\n100% Certain -> Abort", color=GOOD, font_size=20, width=4.6, height=0.8).move_to(bf_card.get_center() + UP * 0.1)
        verdict2 = self.badge("MIGHT BE IN SET\nPossible Positive -> Verify", color=ACCENT, font_size=20, width=4.6, height=0.8).move_to(bf_card.get_center() + DOWN * 0.85)

        # Right Decisions
        res_reject = self.box("FAST 404 ABORT\nZERO DISK I/O", width=3.2, height=1.6, color=GOOD, font_size=22).move_to(RIGHT * 4.8 + UP * 1.2)
        res_verify = self.box("SSTABLE DISK READ\nFETCH RECORD", width=3.2, height=1.6, color=BLUE, font_size=22).move_to(RIGHT * 4.8 + DOWN * 1.2)

        # Arrows
        a_in = Arrow(query_box.get_right(), bf_card.get_left(), color=ACCENT, stroke_width=4, buff=0.15)
        a_top = Arrow(bf_card.get_right() + UP * 1.0, res_reject.get_left(), color=GOOD, stroke_width=4, buff=0.15)
        a_bot = Arrow(bf_card.get_right() + DOWN * 1.0, res_verify.get_left(), color=BLUE, stroke_width=4, buff=0.15)

        self.play(FadeIn(query_box), FadeIn(bf_card), FadeIn(bf_title), FadeIn(bf_sub), FadeIn(VGroup(verdict1, verdict2)))
        self.wait(3.0)
        self.play(GrowArrow(a_in), GrowArrow(a_top), FadeIn(res_reject), GrowArrow(a_bot), FadeIn(res_verify))
        self.wait(6.0)


# ============================================================
# Beat B02: Multi-Hash Function Mapping
# ============================================================
class B02_MultiHashFunctionMapping(BrutalistScene):
    def construct(self):
        hdr = self.heading("MULTI-HASH FUNCTION MAPPING")
        cap = self.caption("Each key is evaluated through k independent, uniform hash functions", color=FG)
        self.add(hdr, cap)

        # Input Key Box
        key_box = self.box("INPUT KEY\nx = 'alice@org'", width=3.2, height=2.8, color=ACCENT, font_size=24).move_to(LEFT * 5.2 + UP * 0.0)

        # Hash Function Boxes Stacked Vertically
        h1 = self.box("h1(x) -> Murmur3\nIndex = 3", width=3.4, height=1.1, color=BLUE, font_size=22).move_to(LEFT * 0.8 + UP * 1.4)
        h2 = self.box("h2(x) -> xxHash\nIndex = 7", width=3.4, height=1.1, color=GOOD, font_size=22).move_to(LEFT * 0.8 + UP * 0.0)
        h3 = self.box("h3(x) -> FNV-1a\nIndex = 11", width=3.4, height=1.1, color=ACCENT, font_size=22).move_to(LEFT * 0.8 + DOWN * 1.4)

        # Target Bit Position Map Card
        out_card = RoundedRectangle(
            width=4.4, height=4.2, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(RIGHT * 3.8 + UP * 0.0)
        out_title = Text("ARRAY BIT SLOTS", font="Georgia", font_size=24, color=FG, weight=BOLD).next_to(out_card.get_top(), DOWN, buff=0.25)
        
        b1 = self.badge("BIT INDEX 3 -> [SLOT 3]", color=BLUE, font_size=20, width=3.8, height=0.6).move_to(out_card.get_center() + UP * 0.6)
        b2 = self.badge("BIT INDEX 7 -> [SLOT 7]", color=GOOD, font_size=20, width=3.8, height=0.6).move_to(out_card.get_center() + UP * 0.0)
        b3 = self.badge("BIT INDEX 11 -> [SLOT 11]", color=ACCENT, font_size=20, width=3.8, height=0.6).move_to(out_card.get_center() + DOWN * 0.6)

        # Arrows key -> hashes
        a1 = Arrow(key_box.get_right(), h1.get_left(), color=BLUE, stroke_width=3.5, buff=0.12)
        a2 = Arrow(key_box.get_right(), h2.get_left(), color=GOOD, stroke_width=3.5, buff=0.12)
        a3 = Arrow(key_box.get_right(), h3.get_left(), color=ACCENT, stroke_width=3.5, buff=0.12)

        # Arrows hashes -> target
        ah1 = Arrow(h1.get_right(), b1.get_left(), color=BLUE, stroke_width=3.5, buff=0.12)
        ah2 = Arrow(h2.get_right(), b2.get_left(), color=GOOD, stroke_width=3.5, buff=0.12)
        ah3 = Arrow(h3.get_right(), b3.get_left(), color=ACCENT, stroke_width=3.5, buff=0.12)

        self.play(FadeIn(key_box), FadeIn(VGroup(h1, h2, h3)), FadeIn(out_card), FadeIn(out_title), FadeIn(VGroup(b1, b2, b3)))
        self.wait(3.0)
        self.play(GrowArrow(a1), GrowArrow(a2), GrowArrow(a3))
        self.wait(1.5)
        self.play(GrowArrow(ah1), GrowArrow(ah2), GrowArrow(ah3))
        self.wait(5.0)


# ============================================================
# Beat B03: Bit Array Representation
# ============================================================
class B03_BitArrayRepresentation(BrutalistScene):
    def construct(self):
        hdr = self.heading("BIT ARRAY REPRESENTATION")
        cap = self.caption("Computed hash positions toggle to 1 without storing raw keys or pointers", color=GOOD)
        self.add(hdr, cap)

        # Bit Array Graphic (12 cells)
        bit_boxes = VGroup()
        active_indices = {3, 7, 11}
        start_x = -5.5
        cell_w = 0.95
        for i in range(12):
            is_active = i in active_indices
            col = ACCENT if is_active else MUTED
            fill_col = BG
            rect = RoundedRectangle(width=cell_w, height=1.1, corner_radius=0.06, stroke_color=BORDER, stroke_width=2.5, fill_color=fill_col, fill_opacity=0.95)
            rect.move_to(RIGHT * (start_x + i * cell_w) + UP * 1.5)
            val_txt = Text("1" if is_active else "0", font="Georgia", font_size=28, color=col, weight=BOLD).move_to(rect)
            idx_txt = Text(str(i), font="Georgia", font_size=18, color=MUTED).next_to(rect, DOWN, buff=0.12)
            bit_boxes.add(VGroup(rect, val_txt, idx_txt))

        array_lbl = Text("FIXED-SIZE BIT ARRAY IN RAM (INITIALIZED TO ZERO)", font="Georgia", font_size=22, color=FG, weight=BOLD).move_to(UP * 2.5)

        # Shared Storage Cards below
        card_a = self.box("KEY 'alice':\nhash -> bits [3, 7, 11]", width=4.8, height=1.3, color=BLUE, font_size=22).move_to(LEFT * 3.0 + DOWN * 0.4)
        card_b = self.box("KEY 'bob':\nhash -> bits [1, 5, 7]", width=4.8, height=1.3, color=GOOD, font_size=22).move_to(RIGHT * 3.0 + DOWN * 0.4)

        # Bottom Efficiency Summary
        m1 = self.badge("ZERO RAW KEYS STORED", color=GOOD, font_size=20, width=3.6, height=0.6).move_to(LEFT * 4.0 + DOWN * 1.6)
        m2 = self.badge("ZERO POINTER OVERHEAD", color=GOOD, font_size=20, width=3.6, height=0.6).move_to(RIGHT * 0.0 + DOWN * 1.6)
        m3 = self.badge("MASSIVE RAM DENSITY", color=ACCENT, font_size=20, width=3.6, height=0.6).move_to(RIGHT * 4.0 + DOWN * 1.6)

        self.play(FadeIn(array_lbl), FadeIn(bit_boxes))
        self.wait(3.0)
        self.play(FadeIn(card_a), FadeIn(card_b))
        self.wait(2.0)
        self.play(FadeIn(VGroup(m1, m2, m3)))
        self.wait(5.5)


# ============================================================
# Beat B04: Definite Negative Zero Disk I/O
# ============================================================
class B04_DefiniteNegativeZeroDiskIO(BrutalistScene):
    def construct(self):
        hdr = self.heading("DEFINITE NEGATIVE: ZERO DISK I/O")
        cap = self.caption("If even one checked bit is zero, the key is mathematically proven absent", color=GOOD)
        self.add(hdr, cap)

        # Left Query Probe
        query_card = self.box("QUERY: 'user:404'\nhashes -> [3, 7, 11]", width=3.6, height=2.4, color=ACCENT, font_size=22).move_to(LEFT * 4.8 + UP * 0.6)

        # Center Inspection Card
        chk_card = RoundedRectangle(
            width=4.6, height=3.6, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(LEFT * 0.2 + UP * 0.6)
        chk_title = Text("BIT PROBE VERIFICATION", font="Georgia", font_size=24, color=FG, weight=BOLD).next_to(chk_card.get_top(), DOWN, buff=0.22)

        p1 = self.badge("BIT 3 = 1  (Present)", color=MUTED, font_size=20, width=4.0, height=0.55).move_to(chk_card.get_center() + UP * 0.45)
        p2 = self.badge("BIT 7 = 0  [MATCH FAILED!]", color=BAD, font_size=20, width=4.0, height=0.55).move_to(chk_card.get_center() - UP * 0.15)
        p3 = self.badge("BIT 11 = 1 (Present)", color=MUTED, font_size=20, width=4.0, height=0.55).move_to(chk_card.get_center() - UP * 0.75)

        # Right Result Card
        res_card = RoundedRectangle(
            width=3.8, height=3.6, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(RIGHT * 4.5 + UP * 0.6)
        res_title = Text("GUARANTEED ABSENT", font="Georgia", font_size=24, color=GOOD, weight=BOLD).next_to(res_card.get_top(), DOWN, buff=0.22)
        r1 = self.badge("ZERO DISK READS", color=GOOD, font_size=20, width=3.4, height=0.55).move_to(res_card.get_center() + UP * 0.3)
        r2 = self.badge("NO SSTABLE SEEK", color=GOOD, font_size=20, width=3.4, height=0.55).move_to(res_card.get_center() - UP * 0.3)
        r3 = self.badge("RETURN 404 IN <10us", color=ACCENT, font_size=20, width=3.4, height=0.55).move_to(res_card.get_center() - UP * 0.9)

        # Arrows
        a1 = Arrow(query_card.get_right(), chk_card.get_left(), color=ACCENT, stroke_width=4, buff=0.15)
        a2 = Arrow(chk_card.get_right(), res_card.get_left(), color=GOOD, stroke_width=4, buff=0.15)

        # Bottom Rule Badge
        rule_tag = self.badge("FALSE NEGATIVE RATE = 0.00% (MATHEMATICALLY IMPOSSIBLE)", color=GOOD, font_size=22, width=8.6, height=0.7).move_to(DOWN * 1.8)

        self.play(FadeIn(query_card), FadeIn(chk_card), FadeIn(chk_title), FadeIn(VGroup(p1, p2, p3)))
        self.wait(3.0)
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(res_card), FadeIn(res_title), FadeIn(VGroup(r1, r2, r3)))
        self.wait(2.5)
        self.play(FadeIn(rule_tag))
        self.wait(5.0)


# ============================================================
# Beat B05: False Positive Tradeoff
# ============================================================
class B05_FalsePositiveTradeoff(BrutalistScene):
    def construct(self):
        hdr = self.heading("THE FALSE POSITIVE TRADEOFF")
        cap = self.caption("Collisions allow rare false positives; false negatives are strictly impossible", color=FG)
        self.add(hdr, cap)

        # Left Card: True Negative
        left_card = RoundedRectangle(
            width=5.4, height=4.2, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(LEFT * 3.2 + DOWN * 0.0)
        l_title = Text("TRUE NEGATIVE (CERTAIN)", font="Georgia", font_size=24, color=GOOD, weight=BOLD).next_to(left_card.get_top(), DOWN, buff=0.22)
        l1 = self.badge("At least one checked bit is 0", color=FG, font_size=20, width=4.8, height=0.58).move_to(left_card.get_center() + UP * 0.7)
        l2 = self.badge("Key is 100% NOT in storage", color=GOOD, font_size=20, width=4.8, height=0.58).move_to(left_card.get_center() + UP * 0.0)
        l3 = self.badge("Disk Read Prevented: YES", color=GOOD, font_size=20, width=4.8, height=0.58).move_to(left_card.get_center() + DOWN * 0.7)

        # Right Card: False Positive
        right_card = RoundedRectangle(
            width=5.4, height=4.2, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(RIGHT * 3.2 + DOWN * 0.0)
        r_title = Text("FALSE POSITIVE (POSSIBLE)", font="Georgia", font_size=24, color=BAD, weight=BOLD).next_to(right_card.get_top(), DOWN, buff=0.22)
        r1 = self.badge("All checked bits equal 1", color=FG, font_size=20, width=4.8, height=0.58).move_to(right_card.get_center() + UP * 0.7)
        r2 = self.badge("Bits were set by OTHER keys!", color=BAD, font_size=20, width=4.8, height=0.58).move_to(right_card.get_center() + UP * 0.0)
        r3 = self.badge("Triggers Wasted Disk Read", color=BAD, font_size=20, width=4.8, height=0.58).move_to(right_card.get_center() + DOWN * 0.7)

        # Bottom Summary Badge
        summary = self.badge("TRADE-OFF: ACCEPT RARE DISK READS TO SAVE 99% OF DISK I/O", color=ACCENT, font_size=22, width=9.2, height=0.7).move_to(DOWN * 2.5)

        self.play(FadeIn(left_card), FadeIn(l_title), FadeIn(VGroup(l1, l2, l3)))
        self.wait(3.5)
        self.play(FadeIn(right_card), FadeIn(r_title), FadeIn(VGroup(r1, r2, r3)))
        self.wait(2.5)
        self.play(FadeIn(summary))
        self.wait(5.0)


# ============================================================
# Beat B06: Optimal Sizing Ratio
# ============================================================
class B06_OptimalSizingRatio(BrutalistScene):
    def construct(self):
        hdr = self.heading("OPTIMAL SIZING & BIT RATIOS")
        cap = self.caption("10 bits per item and 7 hash functions yield a 1% false positive rate", color=GOOD)
        self.add(hdr, cap)

        # Left Card: Mathematical Formulas
        f_card = RoundedRectangle(
            width=5.6, height=4.2, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(LEFT * 3.3 + DOWN * 0.0)
        f_title = Text("MATHEMATICAL FORMULA", font="Georgia", font_size=24, color=ACCENT, weight=BOLD).next_to(f_card.get_top(), DOWN, buff=0.25)
        
        f1 = self.box("Bits per item (m/n):\nm/n = -1.44 * log2(p)", width=5.0, height=0.85, font_size=20, color=FG).move_to(f_card.get_center() + UP * 0.65)
        f2 = self.box("Optimal hashes (k):\nk = ln(2) * (m/n)", width=5.0, height=0.85, font_size=20, color=FG).move_to(f_card.get_center() - UP * 0.25)
        f3 = self.badge("Error Rate p = 1% -> m/n = 9.6 bits", color=GOOD, font_size=20, width=5.0, height=0.6).move_to(f_card.get_center() - UP * 1.05)

        # Right Card: Real-World Benchmark
        b_card = RoundedRectangle(
            width=5.6, height=4.2, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(RIGHT * 3.3 + DOWN * 0.0)
        b_title = Text("REAL-WORLD MEMORY PROFILE", font="Georgia", font_size=24, color=BLUE, weight=BOLD).next_to(b_card.get_top(), DOWN, buff=0.25)

        bm1 = self.badge("1 MILLION KEYS = 1.2 MB RAM", color=GOOD, font_size=22, width=5.0, height=0.65).move_to(b_card.get_center() + UP * 0.7)
        bm2 = self.badge("10 MILLION KEYS = 12 MB RAM", color=GOOD, font_size=22, width=5.0, height=0.65).move_to(b_card.get_center() + UP * 0.0)
        bm3 = self.badge("TRADITIONAL INDEX: 500MB+ RAM", color=BAD, font_size=20, width=5.0, height=0.65).move_to(b_card.get_center() - UP * 0.7)

        arrow_comp = Arrow(f_card.get_right(), b_card.get_left(), color=ACCENT, stroke_width=4, buff=0.2)

        self.play(FadeIn(f_card), FadeIn(f_title), FadeIn(VGroup(f1, f2, f3)))
        self.wait(3.5)
        self.play(GrowArrow(arrow_comp), FadeIn(b_card), FadeIn(b_title), FadeIn(VGroup(bm1, bm2, bm3)))
        self.wait(6.0)


# ============================================================
# Beat B07: LSM Tree Production Architecture
# ============================================================
class B07_LSMTreeProductionArchitecture(BrutalistScene):
    def construct(self):
        hdr = self.heading("LSM-TREE PRODUCTION ARCHITECTURE")
        cap = self.caption("RocksDB, Cassandra, and BigTable front every SSTable with a Bloom filter", color=GOOD)
        self.add(hdr, cap)

        # Top In-Memory Tier
        ram_card = RoundedRectangle(
            width=12.2, height=1.7, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(UP * 1.5)
        ram_title = Text("IN-MEMORY RAM TIER", font="Georgia", font_size=22, color=ACCENT, weight=BOLD).next_to(ram_card.get_top(), DOWN, buff=0.15)
        
        m_mem = self.box("MEMTABLE\n(Active Writes)", width=3.4, height=0.85, font_size=20, color=FG).move_to(ram_card.get_center() + LEFT * 4.0 + DOWN * 0.15)
        m_bf1 = self.box("BLOOM FILTER L0\n(SSTable Filters)", width=3.4, height=0.85, font_size=20, color=GOOD).move_to(ram_card.get_center() + DOWN * 0.15)
        m_bf2 = self.box("BLOOM FILTER L1/L2\n(Tiered Filters)", width=3.4, height=0.85, font_size=20, color=GOOD).move_to(ram_card.get_center() + RIGHT * 4.0 + DOWN * 0.15)

        # Routing Arrows
        a_down1 = Arrow(m_bf1.get_bottom(), m_bf1.get_bottom() + DOWN * 0.8, color=GOOD, stroke_width=4, buff=0.1)
        a_down2 = Arrow(m_bf2.get_bottom(), m_bf2.get_bottom() + DOWN * 0.8, color=GOOD, stroke_width=4, buff=0.1)

        # Bottom Disk Tier
        disk_card = RoundedRectangle(
            width=12.2, height=1.9, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(DOWN * 1.3)
        disk_title = Text("PERSISTENT DISK STORAGE (SSTABLES)", font="Georgia", font_size=22, color=BLUE, weight=BOLD).next_to(disk_card.get_top(), DOWN, buff=0.15)

        d_s0 = self.box("Level 0 SSTables\n(Recent Flushes)", width=3.4, height=0.9, font_size=20, color=MUTED).move_to(disk_card.get_center() + LEFT * 4.0 + DOWN * 0.15)
        d_s1 = self.box("Level 1 SSTables\n(Compacted)", width=3.4, height=0.9, font_size=20, color=MUTED).move_to(disk_card.get_center() + DOWN * 0.15)
        d_s2 = self.box("Level 2 SSTables\n(Cold Tier)", width=3.4, height=0.9, font_size=20, color=MUTED).move_to(disk_card.get_center() + RIGHT * 4.0 + DOWN * 0.15)

        # Bottom Performance Badge
        perf_badge = self.badge("RESULT: OVER 99% OF WASTED DISK READS ELIMINATED AT SCALE", color=GOOD, font_size=22, width=10.2, height=0.65).move_to(DOWN * 2.65)

        self.play(FadeIn(ram_card), FadeIn(ram_title), FadeIn(VGroup(m_mem, m_bf1, m_bf2)))
        self.wait(3.0)
        self.play(GrowArrow(a_down1), GrowArrow(a_down2), FadeIn(disk_card), FadeIn(disk_title), FadeIn(VGroup(d_s0, d_s1, d_s2)))
        self.wait(3.0)
        self.play(FadeIn(perf_badge))
        self.wait(5.0)
