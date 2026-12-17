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

    def badge(self, label, color=GOOD, border_color=BORDER, font_size=24, width=5.6, height=0.68, fill_color=BG, fill_opacity=0.9):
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
# Beat B00: Random Disk Seek Bottleneck (Portrait)
# ============================================================
class B00_RandomDiskSeekBottleneck(BrutalistPortraitScene):
    def construct(self):
        hdr = self.heading("RANDOM DISK SEEK BOTTLENECK")
        cap = self.caption("Missing key queries force expensive random disk seeks across SSTables", color=BAD)
        self.add(hdr, cap)

        # Top: Client Query
        client = self.box("READ QUERY: 'user:99999'", width=5.8, height=1.0, color=BLUE, font_size=24).move_to(UP * 4.5)

        # Arrow Down
        a1 = Arrow(client.get_bottom(), client.get_bottom() + DOWN * 0.9, color=ACCENT, stroke_width=4, buff=0.1)

        # Middle: MemTable
        mem = self.box("MEMTABLE / RAM INDEX\n[KEY NOT FOUND IN CACHE]", width=5.8, height=1.2, color=BAD, font_size=22).move_to(UP * 2.1)

        # Arrow Down
        a2 = Arrow(mem.get_bottom(), mem.get_bottom() + DOWN * 0.9, color=BAD, stroke_width=4, buff=0.1)
        a2_tag = self.badge("PROCEED TO PHYSICAL DISK", color=BAD, font_size=18, width=3.8, height=0.45).move_to(UP * 1.05)

        # Bottom: SSTable Disk Blocks
        disk_card = RoundedRectangle(
            width=6.0, height=3.6, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(DOWN * 1.4)
        disk_title = Text("ON-DISK SSTABLES", font="Georgia", font_size=24, color=ACCENT, weight=BOLD).next_to(disk_card.get_top(), DOWN, buff=0.2)

        s1 = self.badge("SSTable 01 (100MB Disk)", color=MUTED, font_size=20, width=5.2, height=0.55).move_to(disk_card.get_center() + UP * 0.5)
        s2 = self.badge("SSTable 02 (500MB Disk)", color=MUTED, font_size=20, width=5.2, height=0.55).move_to(disk_card.get_center() - UP * 0.15)
        seek = self.badge("10-20ms RANDOM DISK SEEK", color=BAD, font_size=20, width=5.2, height=0.55).move_to(disk_card.get_center() - UP * 0.8)

        self.play(FadeIn(client), FadeIn(mem), FadeIn(disk_card), FadeIn(disk_title), FadeIn(VGroup(s1, s2, seek)))
        self.wait(3.0)
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(a2_tag))
        self.wait(6.0)


# ============================================================
# Beat B01: Bloom Filter Concept (Portrait)
# ============================================================
class B01_BloomFilterConcept(BrutalistPortraitScene):
    def construct(self):
        hdr = self.heading("BLOOM FILTER GATEKEEPER")
        cap = self.caption("An ultra-compact in-memory gatekeeper delivering instant verdicts", color=GOOD)
        self.add(hdr, cap)

        # Top: Query
        query_box = self.box("READ QUERY: 'id:4812'", width=5.8, height=0.9, color=BLUE, font_size=24).move_to(UP * 4.6)

        # Arrow Down
        a_in = Arrow(query_box.get_bottom(), query_box.get_bottom() + DOWN * 0.8, color=ACCENT, stroke_width=4, buff=0.1)

        # Center Card: Bloom Filter
        bf_card = RoundedRectangle(
            width=6.0, height=3.8, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(UP * 1.5)
        bf_title = Text("IN-MEMORY BLOOM FILTER", font="Georgia", font_size=24, color=ACCENT, weight=BOLD).next_to(bf_card.get_top(), DOWN, buff=0.22)
        bf_sub = Text("Probabilistic Set Membership", font="Georgia", font_size=20, color=MUTED).next_to(bf_title, DOWN, buff=0.12)

        v1 = self.badge("DEFINITELY NOT IN SET (100%)", color=GOOD, font_size=20, width=5.4, height=0.65).move_to(bf_card.get_center() - UP * 0.1)
        v2 = self.badge("MIGHT BE IN SET (Verify)", color=ACCENT, font_size=20, width=5.4, height=0.65).move_to(bf_card.get_center() - UP * 0.9)

        # Two Output Cards Below
        res_reject = self.box("FAST 404 ABORT (0 DISK I/O)", width=5.8, height=0.9, color=GOOD, font_size=22).move_to(DOWN * 1.6)
        res_verify = self.box("SSTABLE DISK READ (VERIFY)", width=5.8, height=0.9, color=BLUE, font_size=22).move_to(DOWN * 3.0)

        a_rej = Arrow(bf_card.get_bottom() + LEFT * 1.5, res_reject.get_top() + LEFT * 1.5, color=GOOD, stroke_width=4, buff=0.1)
        a_ver = Arrow(res_reject.get_bottom(), res_verify.get_top(), color=BLUE, stroke_width=4, buff=0.1)

        self.play(FadeIn(query_box), FadeIn(bf_card), FadeIn(bf_title), FadeIn(bf_sub), FadeIn(VGroup(v1, v2)))
        self.wait(3.0)
        self.play(GrowArrow(a_in), GrowArrow(a_rej), FadeIn(res_reject), GrowArrow(a_ver), FadeIn(res_verify))
        self.wait(6.0)


# ============================================================
# Beat B02: Multi-Hash Function Mapping (Portrait)
# ============================================================
class B02_MultiHashFunctionMapping(BrutalistPortraitScene):
    def construct(self):
        hdr = self.heading("MULTI-HASH FUNCTION MAPPING")
        cap = self.caption("Each key is evaluated through k independent, uniform hash functions", color=FG)
        self.add(hdr, cap)

        # Top: Input Key
        key_box = self.box("INPUT KEY: 'alice@org'", width=5.8, height=1.0, color=ACCENT, font_size=24).move_to(UP * 4.6)

        # 3 Hash Functions Stacked
        h1 = self.box("h1(x) -> Murmur3: Index 3", width=5.8, height=0.85, color=BLUE, font_size=22).move_to(UP * 2.8)
        h2 = self.box("h2(x) -> xxHash: Index 7", width=5.8, height=0.85, color=GOOD, font_size=22).move_to(UP * 1.6)
        h3 = self.box("h3(x) -> FNV-1a: Index 11", width=5.8, height=0.85, color=ACCENT, font_size=22).move_to(UP * 0.4)

        # Target Map Card
        out_card = RoundedRectangle(
            width=6.0, height=2.8, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(DOWN * 2.0)
        out_title = Text("TARGET BIT ARRAY INDICES", font="Georgia", font_size=24, color=FG, weight=BOLD).next_to(out_card.get_top(), DOWN, buff=0.2)

        b1 = self.badge("BIT 3 -> SLOT 3 (BLUE)", color=BLUE, font_size=24, width=5.2, height=0.55).move_to(out_card.get_center() + UP * 0.25)
        b2 = self.badge("BIT 7 -> SLOT 7 (GREEN)", color=GOOD, font_size=24, width=5.2, height=0.55).move_to(out_card.get_center() - UP * 0.4)
        b3 = self.badge("BIT 11 -> SLOT 11 (ORANGE)", color=ACCENT, font_size=24, width=5.2, height=0.55).move_to(out_card.get_center() - UP * 1.05)

        a1 = Arrow(key_box.get_bottom(), h1.get_top(), color=BLUE, stroke_width=3.5, buff=0.1)
        a_out = Arrow(h3.get_bottom(), out_card.get_top(), color=ACCENT, stroke_width=3.5, buff=0.1)

        self.play(FadeIn(key_box), FadeIn(VGroup(h1, h2, h3)), FadeIn(out_card), FadeIn(out_title), FadeIn(VGroup(b1, b2, b3)))
        self.wait(3.0)
        self.play(GrowArrow(a1), GrowArrow(a_out))
        self.wait(5.0)


# ============================================================
# Beat B03: Bit Array Representation (Portrait)
# ============================================================
class B03_BitArrayRepresentation(BrutalistPortraitScene):
    def construct(self):
        hdr = self.heading("BIT ARRAY REPRESENTATION")
        cap = self.caption("Hash positions toggle to 1 without storing raw keys or pointers", color=GOOD)
        self.add(hdr, cap)

        # Top: Bit Array 2 Rows of 6
        array_lbl = Text("BIT ARRAY IN RAM (12 SLOTS)", font="Georgia", font_size=22, color=FG, weight=BOLD).move_to(UP * 4.6)
        
        bit_boxes = VGroup()
        active = {3, 7, 11}
        # Row 1: 0 to 5
        for i in range(6):
            is_active = i in active
            col = ACCENT if is_active else MUTED
            rect = RoundedRectangle(width=0.9, height=0.95, corner_radius=0.06, stroke_color=BORDER, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
            rect.move_to(RIGHT * (-2.5 + i * 1.0) + UP * 3.6)
            txt = Text("1" if is_active else "0", font="Georgia", font_size=24, color=col, weight=BOLD).move_to(rect)
            idx = Text(str(i), font="Georgia", font_size=16, color=MUTED).next_to(rect, DOWN, buff=0.08)
            bit_boxes.add(VGroup(rect, txt, idx))
        # Row 2: 6 to 11
        for i in range(6, 12):
            is_active = i in active
            col = ACCENT if is_active else MUTED
            rect = RoundedRectangle(width=0.9, height=0.95, corner_radius=0.06, stroke_color=BORDER, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
            rect.move_to(RIGHT * (-2.5 + (i - 6) * 1.0) + UP * 2.1)
            txt = Text("1" if is_active else "0", font="Georgia", font_size=24, color=col, weight=BOLD).move_to(rect)
            idx = Text(str(i), font="Georgia", font_size=16, color=MUTED).next_to(rect, DOWN, buff=0.08)
            bit_boxes.add(VGroup(rect, txt, idx))

        # Keys
        card_a = self.box("KEY 'alice' -> sets bits [3, 7, 11]", width=5.8, height=0.88, color=BLUE, font_size=22).move_to(UP * 0.4)
        card_b = self.box("KEY 'bob' -> sets bits [1, 5, 7]", width=5.8, height=0.88, color=GOOD, font_size=22).move_to(DOWN * 0.7)

        # Efficiency
        m1 = self.badge("ZERO RAW KEYS STORED", color=GOOD, font_size=20, width=5.8, height=0.6).move_to(DOWN * 1.8)
        m2 = self.badge("ZERO POINTER OVERHEAD", color=GOOD, font_size=20, width=5.8, height=0.6).move_to(DOWN * 2.6)
        m3 = self.badge("MASSIVE RAM COMPRESSION", color=ACCENT, font_size=20, width=5.8, height=0.6).move_to(DOWN * 3.4)

        self.play(FadeIn(array_lbl), FadeIn(bit_boxes))
        self.wait(3.0)
        self.play(FadeIn(card_a), FadeIn(card_b))
        self.wait(2.0)
        self.play(FadeIn(VGroup(m1, m2, m3)))
        self.wait(5.0)


# ============================================================
# Beat B04: Definite Negative Zero Disk I/O (Portrait)
# ============================================================
class B04_DefiniteNegativeZeroDiskIO(BrutalistPortraitScene):
    def construct(self):
        hdr = self.heading("DEFINITE NEGATIVE: ZERO DISK I/O")
        cap = self.caption("If even one checked bit is zero, the key is proven absent", color=GOOD)
        self.add(hdr, cap)

        # Query
        query_card = self.box("QUERY 'user:404' -> [3, 7, 11]", width=5.8, height=0.9, color=ACCENT, font_size=22).move_to(UP * 4.6)

        # Verification Card
        chk_card = RoundedRectangle(
            width=6.0, height=3.2, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(UP * 1.9)
        chk_title = Text("BIT PROBE VERIFICATION", font="Georgia", font_size=24, color=FG, weight=BOLD).next_to(chk_card.get_top(), DOWN, buff=0.2)

        p1 = self.badge("BIT 3 = 1 (Present)", color=MUTED, font_size=20, width=5.2, height=0.55).move_to(chk_card.get_center() + UP * 0.4)
        p2 = self.badge("BIT 7 = 0 [MATCH FAILED!]", color=BAD, font_size=20, width=5.2, height=0.55).move_to(chk_card.get_center() - UP * 0.25)
        p3 = self.badge("BIT 11 = 1 (Present)", color=MUTED, font_size=20, width=5.2, height=0.55).move_to(chk_card.get_center() - UP * 0.9)

        # Result Card
        res_card = RoundedRectangle(
            width=6.0, height=2.8, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(DOWN * 1.8)
        res_title = Text("GUARANTEED ABSENT", font="Georgia", font_size=24, color=GOOD, weight=BOLD).next_to(res_card.get_top(), DOWN, buff=0.2)

        r1 = self.badge("ZERO DISK READS", color=GOOD, font_size=20, width=5.2, height=0.52).move_to(res_card.get_center() + UP * 0.25)
        r2 = self.badge("NO SSTABLE SEEK", color=GOOD, font_size=20, width=5.2, height=0.52).move_to(res_card.get_center() - UP * 0.35)
        r3 = self.badge("RETURN 404 IN <10us", color=ACCENT, font_size=20, width=5.2, height=0.52).move_to(res_card.get_center() - UP * 0.95)

        a1 = Arrow(query_card.get_bottom(), chk_card.get_top(), color=ACCENT, stroke_width=4, buff=0.1)
        a2 = Arrow(chk_card.get_bottom(), res_card.get_top(), color=GOOD, stroke_width=4, buff=0.1)

        self.play(FadeIn(query_card), FadeIn(chk_card), FadeIn(chk_title), FadeIn(VGroup(p1, p2, p3)))
        self.wait(3.0)
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(res_card), FadeIn(res_title), FadeIn(VGroup(r1, r2, r3)))
        self.wait(6.0)


# ============================================================
# Beat B05: False Positive Tradeoff (Portrait)
# ============================================================
class B05_FalsePositiveTradeoff(BrutalistPortraitScene):
    def construct(self):
        hdr = self.heading("THE FALSE POSITIVE TRADEOFF")
        cap = self.caption("Collisions allow rare false positives; false negatives are impossible", color=FG)
        self.add(hdr, cap)

        # Card 1: True Negative
        c1 = RoundedRectangle(
            width=6.0, height=2.8, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(UP * 2.8)
        t1 = Text("TRUE NEGATIVE (CERTAIN)", font="Georgia", font_size=24, color=GOOD, weight=BOLD).next_to(c1.get_top(), DOWN, buff=0.2)
        m1 = self.badge("At least one bit is 0", color=FG, font_size=24, width=5.2, height=0.55).move_to(c1.get_center() + UP * 0.15)
        m2 = self.badge("Disk Read Prevented: YES", color=GOOD, font_size=24, width=5.2, height=0.55).move_to(c1.get_center() - UP * 0.55)

        # Card 2: False Positive
        c2 = RoundedRectangle(
            width=6.0, height=2.8, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(DOWN * 0.4)
        t2 = Text("FALSE POSITIVE (POSSIBLE)", font="Georgia", font_size=24, color=BAD, weight=BOLD).next_to(c2.get_top(), DOWN, buff=0.2)
        m3 = self.badge("Bits set by OTHER keys (Collision)", color=BAD, font_size=22, width=5.2, height=0.55).move_to(c2.get_center() + UP * 0.15)
        m4 = self.badge("Triggers Wasted Disk Read", color=BAD, font_size=24, width=5.2, height=0.55).move_to(c2.get_center() - UP * 0.55)

        # Summary
        rule = self.badge("FALSE NEGATIVE RATE = 0.00%", color=GOOD, font_size=24, width=5.8, height=0.68).move_to(DOWN * 2.5)
        sum_tag = self.badge("TRADEOFF: PREVENTS 99% OF DISK I/O", color=ACCENT, font_size=22, width=5.8, height=0.68).move_to(DOWN * 3.4)

        self.play(FadeIn(c1), FadeIn(t1), FadeIn(VGroup(m1, m2)))
        self.wait(3.0)
        self.play(FadeIn(c2), FadeIn(t2), FadeIn(VGroup(m3, m4)))
        self.wait(2.5)
        self.play(FadeIn(rule), FadeIn(sum_tag))
        self.wait(5.0)


# ============================================================
# Beat B06: Optimal Sizing Ratio (Portrait)
# ============================================================
class B06_OptimalSizingRatio(BrutalistPortraitScene):
    def construct(self):
        hdr = self.heading("OPTIMAL SIZING & BIT RATIOS")
        cap = self.caption("10 bits per item and 7 hash functions yield a 1% false positive rate", color=GOOD)
        self.add(hdr, cap)

        # Top Card: Formula
        f_card = RoundedRectangle(
            width=6.0, height=2.8, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(UP * 2.8)
        f_title = Text("MATHEMATICAL FORMULA", font="Georgia", font_size=24, color=ACCENT, weight=BOLD).next_to(f_card.get_top(), DOWN, buff=0.2)
        f1 = self.badge("Bits/item: m/n = -1.44 * log2(p)", color=FG, font_size=22, width=5.2, height=0.55).move_to(f_card.get_center() + UP * 0.2)
        f2 = self.badge("Optimal hashes: k = ln(2) * (m/n)", color=FG, font_size=22, width=5.2, height=0.55).move_to(f_card.get_center() - UP * 0.5)

        # Bottom Card: Benchmark
        b_card = RoundedRectangle(
            width=6.0, height=3.6, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(DOWN * 1.0)
        b_title = Text("REAL-WORLD RAM PROFILE", font="Georgia", font_size=24, color=BLUE, weight=BOLD).next_to(b_card.get_top(), DOWN, buff=0.2)

        bm1 = self.badge("1M KEYS = 1.2 MB RAM", color=GOOD, font_size=24, width=5.2, height=0.58).move_to(b_card.get_center() + UP * 0.5)
        bm2 = self.badge("10M KEYS = 12 MB RAM", color=GOOD, font_size=24, width=5.2, height=0.58).move_to(b_card.get_center() - UP * 0.15)
        bm3 = self.badge("VS 500MB+ B-TREE INDEX", color=BAD, font_size=24, width=5.2, height=0.58).move_to(b_card.get_center() - UP * 0.8)

        # Summary
        summary = self.badge("ELIMINATES 99% OF WASTED READS", color=ACCENT, font_size=22, width=5.8, height=0.65).move_to(DOWN * 3.4)

        a_down = Arrow(f_card.get_bottom(), b_card.get_top(), color=ACCENT, stroke_width=4, buff=0.1)

        self.play(FadeIn(f_card), FadeIn(f_title), FadeIn(VGroup(f1, f2)))
        self.wait(3.0)
        self.play(GrowArrow(a_down), FadeIn(b_card), FadeIn(b_title), FadeIn(VGroup(bm1, bm2, bm3)))
        self.wait(2.5)
        self.play(FadeIn(summary))
        self.wait(5.0)


# ============================================================
# Beat B07: LSM Tree Production Architecture (Portrait)
# ============================================================
class B07_LSMTreeProductionArchitecture(BrutalistPortraitScene):
    def construct(self):
        hdr = self.heading("LSM PRODUCTION ARCHITECTURE")
        cap = self.caption("RocksDB, Cassandra, and BigTable front every SSTable with a Bloom filter", color=GOOD)
        self.add(hdr, cap)

        # Tier 1: In-Memory
        ram_card = RoundedRectangle(
            width=6.0, height=2.8, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(UP * 2.8)
        ram_title = Text("IN-MEMORY RAM TIER", font="Georgia", font_size=24, color=ACCENT, weight=BOLD).next_to(ram_card.get_top(), DOWN, buff=0.2)
        r1 = self.badge("MEMTABLE (Active Writes)", color=FG, font_size=20, width=5.2, height=0.55).move_to(ram_card.get_center() + UP * 0.2)
        r2 = self.badge("BLOOM FILTERS (L0, L1, L2)", color=GOOD, font_size=20, width=5.2, height=0.55).move_to(ram_card.get_center() - UP * 0.5)

        # Arrow Down
        a_down = Arrow(ram_card.get_bottom(), ram_card.get_bottom() + DOWN * 0.9, color=GOOD, stroke_width=4, buff=0.1)

        # Tier 2: SSTables on Disk
        disk_card = RoundedRectangle(
            width=6.0, height=3.6, corner_radius=0.1,
            stroke_color=BORDER, stroke_width=3, fill_color=BG, fill_opacity=0.95
        ).move_to(DOWN * 1.1)
        disk_title = Text("PERSISTENT DISK (SSTABLES)", font="Georgia", font_size=24, color=BLUE, weight=BOLD).next_to(disk_card.get_top(), DOWN, buff=0.2)

        d1 = self.badge("Level 0 SSTables (Flushes)", color=MUTED, font_size=20, width=5.2, height=0.55).move_to(disk_card.get_center() + UP * 0.5)
        d2 = self.badge("Level 1 SSTables (Compacted)", color=MUTED, font_size=20, width=5.2, height=0.55).move_to(disk_card.get_center() - UP * 0.15)
        d3 = self.badge("Level 2 SSTables (Cold Tier)", color=MUTED, font_size=20, width=5.2, height=0.55).move_to(disk_card.get_center() - UP * 0.8)

        # Result
        perf_badge = self.badge("99% OF WASTED READS ELIMINATED", color=GOOD, font_size=20, width=5.8, height=0.65).move_to(DOWN * 3.4)

        self.play(FadeIn(ram_card), FadeIn(ram_title), FadeIn(VGroup(r1, r2)))
        self.wait(3.0)
        self.play(GrowArrow(a_down), FadeIn(disk_card), FadeIn(disk_title), FadeIn(VGroup(d1, d2, d3)))
        self.wait(2.5)
        self.play(FadeIn(perf_badge))
        self.wait(5.0)
