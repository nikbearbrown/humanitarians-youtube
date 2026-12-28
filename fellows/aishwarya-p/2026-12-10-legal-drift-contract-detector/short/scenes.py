"""
Portrait (9:16) Manim scenes for legal-drift-contract-detector/short

Same content, numbers and narration cues as the landscape scenes.py (the short
reuses the parent's audio), restacked vertically for an 8 x 14.222 frame.
Every scene keeps the landscape cue times and lasts exactly as long as its mp3.
"""
from manim import *

config.frame_width = 8.0
config.frame_height = 14.222

PALETTE = {
    "bg":      "#F3EBDD",
    "ink":     "#2F2A26",
    "teal":    "#1F4E5F",
    "crimson": "#E4572E",
    "slate":   "#29335C",
    "gold":    "#F3A712",
    "sage":    "#A8C686",
    "grey":    "#9A9389",
}
LEVEL_COLOR = {"high": "crimson", "medium": "gold", "low": "teal"}
BODY_FONT = "Menlo"


# ----------------------------------------------------------------- helpers

def make_title(lines, font_size=24):
    title = VGroup(*[Text(s, color=PALETTE["ink"], font_size=font_size, font=BODY_FONT)
                     for s in lines]).arrange(DOWN, buff=0.15)
    title.to_edge(UP, buff=0.9)
    title.move_to([0, title.get_y(), 0])
    return title


def card(text, color, width, height=0.8, font_size=15, text_color=None, fill=0.08):
    box = RoundedRectangle(
        corner_radius=0.1, width=width, height=height,
        fill_color=PALETTE[color], fill_opacity=fill,
        stroke_color=PALETTE[color], stroke_width=1.5
    )
    label = Text(text, color=PALETTE[text_color or color], font_size=font_size,
                 font=BODY_FONT, line_spacing=1.2).move_to(box.get_center())
    return VGroup(box, label)


def text_at(s, x_left, y, color="ink", font_size=14):
    """A left-aligned line of text whose left edge sits at x_left."""
    t = Text(s, color=PALETTE[color], font_size=font_size, font=BODY_FONT)
    t.move_to([x_left + t.width / 2, y, 0])
    return t


def centered(s, y, color="ink", font_size=14):
    return Text(s, color=PALETTE[color], font_size=font_size, font=BODY_FONT,
                line_spacing=1.2).move_to([0, y, 0])


def show(c):
    """Create a card's box and write its label."""
    return [Create(c[0]), Write(c[1])]


def arrow(a, b, color="ink", width=2, buff=0.1):
    return Arrow(a, b, buff=buff, color=PALETTE[color], stroke_width=width)


class TimedScene(Scene):
    """Tracks elapsed time so cues land on narration and the total equals the audio."""
    DURATION = 0.0

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        self._t = 0.0
        self.build()
        self.hold_until(self.DURATION)

    def run(self, *anims, rt=0.8):
        self.play(*anims, run_time=rt)
        self._t = round(self._t + rt, 3)

    def hold_until(self, t):
        gap = round(t - self._t, 3)
        if gap < -0.01:
            raise ValueError(f"{type(self).__name__}: animations overrun the cue at {t}s "
                             f"by {-gap:.2f}s")
        if gap > 0:
            self.wait(gap)
            self._t = round(self._t + gap, 3)

    def build(self):
        raise NotImplementedError


# ------------------------------------------------------------------- B01

class B01_WhatItDoes(TimedScene):
    DURATION = 23.77   # mp3/beat-B01.mp3

    def build(self):
        self.add(make_title(["What it does:", "two versions in,", "one entry per change out"]))

        # 0.00s  "You give Legal Drift the old version and the new one."
        v1 = card("msa_v1.txt\nold version", "slate", 3.2, 0.95, font_size=15).move_to([-1.85, 3.75, 0])
        v2 = card("msa_v2.txt\nnew version", "slate", 3.2, 0.95, font_size=15).move_to([1.85, 3.75, 0])
        tool = card("legal-drift", "teal", 3.4, 0.8, font_size=18, fill=0.15).move_to([0, 2.25, 0])
        self.run(*show(v1), *show(v2), rt=0.8)
        self.run(GrowArrow(arrow(v1.get_bottom(), tool.get_left() + [0.5, 0.4, 0])),
                 GrowArrow(arrow(v2.get_bottom(), tool.get_right() + [-0.5, 0.4, 0])), rt=0.4)
        self.run(*show(tool), rt=0.6)

        # 3.79s  "It returns a JSON report with one entry per change: the section, the old and
        #         new text, whether the clause was added, removed, modified or moved, and a
        #         risk level of high, medium or low."
        self.hold_until(3.79)
        x0, y0, step, fs, indent = -3.45, 0.95, 0.42, 13.5, 0.4

        def row(i, s, c):
            # Text() drops leading spaces, so indentation is an x offset instead.
            inner = s.startswith("  ")
            return text_at(s.strip(), x0 + (indent if inner else 0), y0 - i * step, c, fs)

        lines_a = [
            ("{", "ink"),
            ('  "change_id": "c-007",', "ink"),
            ('  "old_section": "8.1 Cap",', "slate"),
            ('  "new_section": "10.1 Cap",', "slate"),
            ('  "old_text": "...twelve (12) months...",', "slate"),
            ('  "new_text": "...three (3) months...",', "slate"),
            ('  "change_type": "modified",', "teal"),
            ('  "risk_level": "high",', "crimson"),
        ]
        rows = [row(i, s, c) for i, (s, c) in enumerate(lines_a)]
        self.run(GrowArrow(arrow(tool.get_bottom(), [0, y0 + 0.3, 0])), Write(rows[0]), rt=0.6)
        for r in rows[1:6]:
            self.run(Write(r), rt=0.7)
        types = text_at("change_type: added · removed · modified · moved", x0, -4.75, "grey", 13)
        self.run(Write(rows[6]), FadeIn(types), rt=0.8)
        self.run(Indicate(rows[6], color=PALETTE["teal"]), rt=0.6)
        levels = text_at("risk_level: high · medium · low", x0, -5.25, "grey", 13)
        self.run(Write(rows[7]), FadeIn(levels), rt=0.8)
        self.run(Indicate(rows[7], color=PALETTE["crimson"]), rt=0.6)

        # 15.85s "Each entry also names a category, explains why the change matters, says which
        #         party it hurts, and suggests what to push back on."
        self.hold_until(15.85)
        lines_b = [
            ('  "category": "liability",', "ink"),
            ('  "explanation": "...cut from 12 to 3 months of fees...",', "ink"),
            ('  "affected_party": "Customer",', "ink"),
            ('  "recommendation": "Restore the 12-month cap...",', "ink"),
            ("}", "ink"),
        ]
        for i, (s, c) in enumerate(lines_b):
            self.run(Write(row(8 + i, s, c)), rt=0.9)
        note = text_at("real entry: examples/sample_output.json", x0, -6.0, "grey", 13)
        self.run(FadeIn(note), rt=0.5)


# ------------------------------------------------------------------- B02

V1_SECTIONS = ["Definitions", "Services", "Fees and Payment", "Term and Termination",
               "Confidentiality", "Intellectual Property", "Warranties",
               "Limitation of Liability", "Indemnification", "Non-Solicitation",
               "Force Majeure", "Governing Law", "Notices"]
V2_SECTIONS = ["Definitions", "Services", "Fees and Payment", "Force Majeure",
               "Term and Termination", "Data Processing", "Confidentiality",
               "Intellectual Property", "Warranties", "Limitation of Liability",
               "Indemnification", "Governing Law", "Notices"]
# old section number -> (new section number, status), from segment() on the example files.
SECTION_MAP = {
    1: (1, "modified"), 2: (2, "modified"), 3: (3, "modified"), 4: (5, "modified"),
    5: (7, "same"), 6: (8, "same"), 7: (9, "same"), 8: (10, "modified"), 9: (11, "same"),
    10: (None, "removed"), 11: (4, "moved"), 12: (12, "modified"), 13: (13, "modified"),
}
RENUMBERED_NEW = [5, 7, 8, 9, 10, 11]
TILE_X, TILE_W = 2.0, 2.9
INNER = TILE_X - TILE_W / 2


def tile_y(n):
    return 3.9 - 0.6 * (n - 1)


class B02_DiffWithoutModel(TimedScene):
    DURATION = 33.34   # mp3/beat-B02.mp3

    def build(self):
        self.add(make_title(["The diff needs", "no model"]))
        caption = [None]

        def say(s, rt=0.6, color="ink"):
            new = centered(s, -4.75, color, 15)
            anims = [FadeIn(new)] + ([FadeOut(caption[0])] if caption[0] else [])
            self.run(*anims, rt=rt)
            caption[0] = new

        def tile(n, name, x, color="slate"):
            return card(f"{n} {name}", color, TILE_W, 0.46, font_size=11.5).move_to([x, tile_y(n), 0])

        # 0.00s  "The first half needs no AI."
        h1 = Text("msa_v1.txt", color=PALETTE["slate"], font_size=14, font=BODY_FONT).move_to([-TILE_X, 4.55, 0])
        h2 = Text("msa_v2.txt", color=PALETTE["slate"], font_size=14, font=BODY_FONT).move_to([TILE_X, 4.55, 0])
        old = {n: tile(n, s, -TILE_X) for n, s in enumerate(V1_SECTIONS, start=1)}
        say("step 1 of 2:\nno AI involved")
        self.run(FadeIn(h1), LaggedStart(*[FadeIn(t) for t in old.values()], lag_ratio=0.08), rt=1.6)

        # 2.47s  "The tool splits each version into clauses, then matches them by content,
        #         not by section number."
        self.hold_until(2.47)
        new = {n: tile(n, s, TILE_X) for n, s in enumerate(V2_SECTIONS, start=1)}
        say("split into clauses, then match\nby content, not by number")
        self.run(FadeIn(h2), LaggedStart(*[FadeIn(t) for t in new.values()], lag_ratio=0.08), rt=1.6)

        # 9.06s  "That matters, because one inserted section renumbers everything after it."
        self.hold_until(9.06)
        say("an inserted section shifts\nthe numbers after it")
        added = new[6]
        self.run(added[0].animate.set_fill(PALETTE["sage"], opacity=0.5), rt=0.6)
        self.run(Indicate(added, color=PALETTE["teal"]), rt=0.8)

        # 13.17s "In the sample contract, a new section and one moved clause renumber six others."
        self.hold_until(13.17)
        say("new section 6 + Force Majeure\nmoved up: six others renumbered")
        self.run(new[4][0].animate.set_fill(PALETTE["gold"], opacity=0.35), rt=0.6)
        self.run(*[Indicate(new[m], color=PALETTE["slate"]) for m in RENUMBERED_NEW], rt=1.2)

        # 18.93s "The diff still finds exactly ten real changes, and stays silent about the
        #         renumbering."
        self.hold_until(18.93)
        links = {}
        for o, (m, status) in SECTION_MAP.items():
            if m is None:
                continue
            color = {"same": "grey", "modified": "teal", "moved": "gold"}[status]
            ln = Line([-INNER, tile_y(o), 0], [INNER, tile_y(m), 0], color=PALETTE[color],
                      stroke_width=1.5 if status == "same" else 2.5)
            if status == "same":
                ln.set_stroke(opacity=0.45)
            links[o] = ln
        self.run(LaggedStart(*[Create(l) for l in links.values()], lag_ratio=0.06), rt=1.6)
        removed = old[10]
        self.run(removed[0].animate.set_stroke(PALETTE["crimson"], width=2.5),
                 removed[1].animate.set_color(PALETTE["crimson"]), rt=0.6)
        say("10 changes: 7 modified · 1 added\n1 removed · 1 moved")
        self.run(*[new[m][0].animate.set_stroke(PALETTE["grey"], width=1)
                   for o, (m, st) in SECTION_MAP.items() if st == "same"], rt=0.6)

        # 24.70s "Only one clause is reported as moved: force majeure, because its order
        #         actually changed."
        self.hold_until(24.70)
        say("only one 'moved': Force Majeure,\n11 -> 4, because its order changed", color="slate")
        self.run(links[11].animate.set_stroke(width=5), rt=0.6)
        self.run(Indicate(old[11], color=PALETTE["gold"]), Indicate(new[4], color=PALETTE["gold"]), rt=1.0)

        # 30.46s "This step is free and runs offline."
        self.hold_until(30.46)
        say("free · offline · no API key", color="teal")


# ------------------------------------------------------------------- B03

class B03_ClaudeReadsChanges(TimedScene):
    DURATION = 23.02   # mp3/beat-B03.mp3

    def build(self):
        self.add(make_title(["Step 2:", "Claude reads", "only what changed"]))

        # 0.00s  "The second half sends only the changed clauses to Claude, in one request,
        #         with a rubric."
        head = Text("10 changes", color=PALETTE["ink"], font_size=15, font=BODY_FONT).move_to([-2.35, 4.3, 0])
        chips = VGroup(*[
            card(f"c-{i:03d}", "slate", 1.1, 0.4, font_size=12).move_to(
                [-2.95 + 1.2 * ((i - 1) // 5), 3.7 - 0.5 * ((i - 1) % 5), 0])
            for i in range(1, 11)
        ])
        ignored = Text("unchanged clauses\nare never sent", color=PALETTE["grey"],
                       font_size=12, font=BODY_FONT).move_to([-2.35, 1.05, 0])
        claude = card("Claude\n1 request", "teal", 3.4, 1.15, font_size=17, fill=0.15).move_to([0, -0.4, 0])
        self.run(Write(head), LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.1), rt=1.4)
        self.run(FadeIn(ignored), rt=0.5)
        self.run(GrowArrow(arrow([-2.35, 0.6, 0], claude.get_top() + [-0.9, 0, 0])), rt=0.5)
        self.run(*show(claude), rt=0.8)
        rub = Text("rubric", color=PALETTE["ink"], font_size=15, font=BODY_FONT).move_to([1.85, 4.3, 0])
        self.run(Write(rub), GrowArrow(arrow([1.85, 1.0, 0], claude.get_top() + [0.9, 0, 0],
                                             color="grey")), rt=0.6)

        # 5.94s  "High means rights or exposure shift, like liability caps, indemnities or
        #         governing law."
        self.hold_until(5.94)
        high = card("high: rights or exposure shift\nliability caps · indemnities\ngoverning law",
                    "crimson", 3.5, 1.1, font_size=11.5).move_to([1.85, 3.5, 0])
        self.run(*show(high), rt=1.0)

        # 10.77s "Medium means business terms, like payment timing or notice periods."
        self.hold_until(10.77)
        med = card("medium: business terms\npayment timing · notice periods",
                   "gold", 3.5, 0.8, font_size=11.5, text_color="ink").move_to([1.85, 2.3, 0])
        self.run(*show(med), rt=1.0)

        # 14.48s "Low means wording."
        self.hold_until(14.48)
        low = card("low: wording", "teal", 3.5, 0.5, font_size=12).move_to([1.85, 1.45, 0])
        self.run(*show(low), rt=0.8)

        # 15.59s "The reply has to match a fixed schema, so it's checked before it's used,
        #         not scraped out of free text."
        self.hold_until(15.59)
        reply = card("reply (JSON)", "slate", 3.4, 0.75, font_size=15).move_to([0, -2.1, 0])
        check = card("schema check", "gold", 3.4, 0.75, font_size=15, text_color="ink").move_to([0, -3.45, 0])
        report = card("report", "teal", 3.4, 0.75, font_size=15).move_to([0, -4.8, 0])
        self.run(GrowArrow(arrow(claude.get_bottom(), reply.get_top())), *show(reply), rt=1.0)
        self.run(GrowArrow(arrow(reply.get_bottom(), check.get_top())), *show(check), rt=1.0)
        passed = Text("pass", color=PALETTE["teal"], font_size=15, font=BODY_FONT).next_to(check, RIGHT, buff=0.25)
        self.run(check[0].animate.set_fill(PALETTE["sage"], opacity=0.4), FadeIn(passed), rt=0.6)
        self.run(GrowArrow(arrow(check.get_bottom(), report.get_top())), *show(report), rt=1.0)
        not_free = centered("not scraped from free text", -5.75, "grey", 13)
        self.run(FadeIn(not_free), rt=0.6)


# ------------------------------------------------------------------- B04

# (change id, section, Claude's level, planted level) — sample_output.json + README table
RESULTS = [
    ("c-001", "1 Definitions", "high", "high"),
    ("c-002", "2 Services", "low", "low"),
    ("c-003", "3 Fees and Payment", "high", "medium/high"),
    ("c-004", "4 Force Majeure (moved)", "low", "low"),
    ("c-005", "5.2 Termination for Conv.", "medium", "medium"),
    ("c-006", "6 Data Processing (added)", "high", "high"),
    ("c-007", "10.1 Cap", "high", "high"),
    ("c-008", "10 Non-Solicit. (removed)", "medium", "medium"),
    ("c-009", "12 Governing Law", "high", "high"),
    ("c-010", "13 Notices", "low", "low"),
]


class B04_FirstRealRun(TimedScene):
    DURATION = 35.96   # mp3/beat-B04.mp3

    def build(self):
        self.add(make_title(["The first real run"]))

        # 0.00s  "On the sample contract, one request used about four thousand tokens in and
        #         two thousand out."
        req = card("1 request · sample contract", "slate", 6.4, 0.8, font_size=17).move_to([0, 4.2, 0])
        bar_w = 6.4 / 4084
        in_lbl = text_at("input · 4,084 tokens", -3.2, 2.9, "ink", 16)
        in_bar = Rectangle(width=4084 * bar_w, height=0.6, fill_color=PALETTE["teal"],
                           fill_opacity=0.85, stroke_width=0).move_to([-3.2 + 4084 * bar_w / 2, 2.2, 0])
        out_lbl = text_at("output · 2,032 tokens", -3.2, 1.2, "ink", 16)
        out_bar = Rectangle(width=2032 * bar_w, height=0.6, fill_color=PALETTE["gold"],
                            fill_opacity=0.85, stroke_width=0).move_to([-3.2 + 2032 * bar_w / 2, 0.5, 0])
        self.run(*show(req), rt=0.8)
        self.run(FadeIn(in_lbl), GrowFromEdge(in_bar, LEFT), rt=1.0)
        self.run(FadeIn(out_lbl), GrowFromEdge(out_bar, LEFT), rt=1.0)
        stage1 = VGroup(req, in_lbl, in_bar, out_lbl, out_bar)

        # 6.12s  "It rated five changes high, two medium and three low, which matches the
        #         levels I planted."
        self.hold_until(6.12)
        self.run(FadeOut(stage1), rt=0.5)
        hdr = VGroup(text_at("change", -3.5, 4.75, "grey", 12), text_at("Claude", 0.6, 4.75, "grey", 12),
                     text_at("planted", 1.95, 4.75, "grey", 12))
        self.run(FadeIn(hdr), rt=0.3)
        rows = []
        for i, (cid, sec, got, planted) in enumerate(RESULTS):
            y = 4.15 - 0.62 * i
            name = text_at(f"{cid}  {sec}", -3.5, y, "ink", 12)
            chip = card(got, LEVEL_COLOR[got], 1.25, 0.42, font_size=12,
                        text_color="ink" if got == "medium" else None, fill=0.2).move_to([1.15, y, 0])
            plant = text_at(planted, 1.95, y, "slate", 11)
            rows.append(VGroup(name, chip, plant))
        self.run(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.15), rt=3.0)
        self.run(Indicate(rows[2][2], color=PALETTE["gold"]), rt=0.6)
        tally = card("5 high · 2 medium · 3 low\nall 10 match the planted levels", "slate",
                     7.0, 1.1, font_size=15).move_to([0, -3.0, 0])
        self.run(*show(tally), rt=0.8)
        table = VGroup(hdr, *rows, tally)

        # 12.24s "Two answers went past a plain diff."
        self.hold_until(12.24)
        self.run(FadeOut(table), rt=0.5)
        past = centered("two answers went\npast a plain diff", 4.4, "slate", 18)
        self.run(Write(past), rt=0.9)

        # 14.92s "It rated the payment change high, not because fifteen days is shorter than
        #         thirty, but because the customer's right to dispute an invoice disappeared."
        self.hold_until(14.92)
        fees = card("c-003  3 Fees and Payment\nrated high", "crimson", 7.0, 1.15,
                    font_size=17).move_to([0, 2.6, 0])
        self.run(*show(fees), rt=0.8)
        term = card("payment term 30 -> 15 days", "slate", 7.0, 0.85, font_size=16).move_to([0, 0.75, 0])
        dispute = card("right to dispute\nan invoice: removed", "slate", 7.0, 1.1,
                       font_size=16).move_to([0, -1.75, 0])
        self.run(*show(term), *show(dispute), rt=0.8)
        self.hold_until(18.6)
        not_main = centered("not the main reason", -0.05, "grey", 15)
        self.run(term[0].animate.set_stroke(opacity=0.35), term[1].animate.set_opacity(0.35),
                 FadeIn(not_main), rt=0.7)
        self.hold_until(20.6)
        main = centered("main reason", -2.75, "crimson", 15)
        self.run(dispute[0].animate.set_style(stroke_color=PALETTE["crimson"], stroke_width=2.5,
                                              fill_color=PALETTE["crimson"], fill_opacity=0.18),
                 dispute[1].animate.set_color(PALETTE["crimson"]), FadeIn(main), rt=0.8)
        self.run(Indicate(dispute, color=PALETTE["crimson"]), rt=0.8)
        stage3 = VGroup(past, fees, term, not_main, dispute, main)

        # 24.10s "And it connected three separate edits: a smaller liability cap, a narrower
        #         confidentiality definition and a new data-use clause together leave the
        #         customer with much less recourse after a data breach."
        self.hold_until(24.10)
        self.run(FadeOut(stage3), rt=0.5)
        ys = [4.3, 2.85, 1.4]
        edits = [
            card("10.1 Cap\n12 -> 3 months", "slate", 5.6, 1.1, font_size=16).move_to([-0.7, ys[0], 0]),
            card("1 Definitions\nnarrower confidentiality", "slate", 5.6, 1.1, font_size=16).move_to([-0.7, ys[1], 0]),
            card("6 Data Processing\nnew data-use clause", "slate", 5.6, 1.1, font_size=16).move_to([-0.7, ys[2], 0]),
        ]
        src = centered("from Claude's c-007 explanation", -3.6, "grey", 14)
        self.run(*show(edits[0]), FadeIn(src), rt=0.9)
        for e in edits[1:]:
            self.run(*show(e), rt=0.9)
        result = card("Customer:\nmuch less recourse\nafter a data breach", "crimson", 7.0, 1.7,
                      font_size=19, fill=0.15).move_to([0, -1.4, 0])
        self.hold_until(30.5)
        bx = 2.75   # the bracket that joins the three edits
        joins = [Line([2.1, y, 0], [bx, y, 0], color=PALETTE["crimson"], stroke_width=2.5) for y in ys]
        spine = Line([bx, ys[0], 0], [bx, ys[2], 0], color=PALETTE["crimson"], stroke_width=2.5)
        down = arrow([bx, ys[2], 0], [bx, result.get_top()[1], 0], color="crimson", width=2.5, buff=0.05)
        self.run(*[Create(j) for j in joins], Create(spine), GrowArrow(down), rt=0.8)
        self.run(*show(result), rt=1.0)
        self.run(Indicate(result, color=PALETTE["crimson"], scale_factor=1.05), rt=0.5)


# ------------------------------------------------------------------- B05

class B05_WhereItFallsShort(TimedScene):
    DURATION = 32.98   # mp3/beat-B05.mp3

    def build(self):
        self.add(make_title(["Where it falls short"]))

        # 0.00s  "This run proves the pipeline works end to end."
        works = card("pipeline works end to end:\nshown", "teal", 7.2, 1.0, font_size=17).move_to([0, 4.55, 0])
        self.run(*show(works), rt=0.9)

        # 3.30s  "It doesn't prove the ratings are reliable: it's one fictional contract, with
        #         changes I planted myself, and I knew the answers."
        self.hold_until(3.30)
        reliable = card("ratings reliable:\nnot shown", "crimson", 7.2, 1.0, font_size=17).move_to([0, 3.35, 0])
        self.run(*show(reliable), rt=0.9)
        why = centered("1 fictional contract\nchanges I planted · answers known", 2.25, "slate", 15)
        self.run(Write(why), rt=1.2)

        limits = [
            (10.99, "plain text only\n(.txt, .md)"),
            (13.30, "(a), (b) sub-items stay\ninside the parent clause"),
            (16.40, "rewritten + renumbered\n-> 1 removal + 1 addition"),
            (21.62, "contract text goes to\nan outside API"),
            (24.92, "a risk level is a model's\njudgement, not legal advice"),
        ]
        for i, (cue, s) in enumerate(limits):
            # 10.99s "The tool reads only plain text, keeps lettered sub-items inside their parent
            #         clause, and treats a clause that was heavily rewritten and renumbered as one
            #         removal plus one addition."
            # 21.62s "It also sends contract text to an outside API."
            # 24.92s "And a risk level is a model's judgement, not legal advice."
            self.hold_until(cue)
            row = card(s, "slate", 7.2, 0.95, font_size=15).move_to([0, 1.0 - 1.15 * i, 0])
            self.run(*show(row), rt=0.9)

        # 28.95s "Its job is to tell a reviewer where to look first."
        self.hold_until(28.95)
        job = card("its job: tell a reviewer\nwhere to look first", "gold", 7.2, 1.1,
                   font_size=18, text_color="ink", fill=0.25).move_to([0, -5.2, 0])
        self.run(*show(job), rt=1.0)
        self.run(Indicate(job, color=PALETTE["gold"]), rt=0.8)
