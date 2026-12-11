"""
Manim scenes for what-is-knowledge-graph-finance
B01_TriplesThingsNotStrings — a fact as a triple; nodes and edges; "Apple" the string becomes Apple the thing
B02_FinanceGraph            — companies, people, events, securities; dated prices; rows versus paths
B03_BloombergAndGLEIF       — Bloomberg's internal graph (2019 talk), then GLEIF's open who-owns-whom data
B04_MultiHopGraphRAG        — a multi-hop question; search finds, a graph walks; GraphRAG; stale edges

Timing: every scene is laid out on an absolute clock (self.go(t)) that hits
the spoken cue, and ends on the beat's measured audio duration (LOCKED,
2026-12-10): B01 23.85 s · B02 23.32 s · B03 26.22 s · B04 25.45 s.

Every fact on screen is from a cited source:
  Meij, "Understanding News Using the Bloomberg Knowledge Graph" (slides, 2019):
  entity types, relationship types, founderOf(Microsoft, Bill Gates), ranking
  connections for market-moving alerts. Google blog, May 16 2012, "Introducing
  the Knowledge Graph: things, not strings". GLEIF Level 2 "who owns whom".
  Microsoft Research GraphRAG (2024). Illustrative graphs use generic labels
  only (Company A, Supplier B, Bond X, Fund C) and are captioned as such.
"""
import numpy as np
from manim import *

PALETTE = {
    "bg":      "#F3EBDD",
    "ink":     "#2F2A26",
    "teal":    "#1F4E5F",
    "crimson": "#E4572E",
    "slate":   "#29335C",
    "gold":    "#F3A712",
    "sage":    "#A8C686",
    "mute":    "#B9AE9C",
}

BODY_FONT = "Menlo"

# node-type colours used across B02–B04
KIND = {"company": "teal", "person": "gold", "event": "crimson", "security": "slate"}


# --------------------------------------------------------------------------- #
#  helpers                                                                    #
# --------------------------------------------------------------------------- #
class Timed(Scene):
    """Scene on an absolute clock: self.go(t) waits until second t."""

    def setup(self):
        self.t = 0.0
        self.camera.background_color = PALETTE["bg"]

    def p(self, *anims, run_time=0.8):
        self.play(*anims, run_time=run_time)
        self.t = getattr(self, "t", 0.0) + run_time

    def go(self, t):
        gap = t - getattr(self, "t", 0.0)
        if gap > 0.02:
            self.wait(gap)
            self.t = t

    def finish(self, total):
        self.go(total)


def txt(s, color="ink", size=24):
    return Text(s, color=PALETTE[color], font_size=size, font=BODY_FONT, line_spacing=1.15)


def make_title(s, size=34):
    t = txt(s, "ink", size)
    t.move_to([0, 3.05, 0])
    return t


def card(s, color, width, height=0.9, size=22, text_color=None, fill=0.08):
    box = RoundedRectangle(corner_radius=0.12, width=width, height=height,
                           fill_color=PALETTE[color], fill_opacity=fill,
                           stroke_color=PALETTE[color], stroke_width=2)
    label = txt(s, text_color or color, size).move_to(box.get_center())
    return VGroup(box, label)


def node(label, color, pos, r=0.62, size=20):
    c = Circle(radius=r, color=PALETTE[color], stroke_width=3,
               fill_color=PALETTE[color], fill_opacity=0.10).move_to(pos)
    t = VGroup(*[txt(line, color, size) for line in label.split("\n")]).arrange(DOWN, buff=0.08)
    if t.width > 1.62 * r:
        t.scale_to_fit_width(1.62 * r)
    t.move_to(c.get_center())
    return VGroup(c, t)


def edge(a, b, label=None, color="ink", size=18, side=UP, buff=0.12):
    pa, pb = np.array(a[0].get_center()), np.array(b[0].get_center())
    u = (pb - pa) / np.linalg.norm(pb - pa)
    arr = Arrow(pa + u * (a[0].width / 2 + 0.04), pb - u * (b[0].width / 2 + 0.04), buff=0,
                color=PALETTE[color], stroke_width=3, max_tip_length_to_length_ratio=0.2)
    if label is None:
        return VGroup(arr)
    lab = txt(label, color, size).next_to(arr.get_center(), side, buff=buff)
    return VGroup(arr, lab)


def show_card(scene, c, run_time=0.8):
    scene.p(Create(c[0]), Write(c[1]), run_time=run_time)


def show_node(scene, n, run_time=0.6):
    scene.p(GrowFromCenter(n[0]), FadeIn(n[1]), run_time=run_time)


def show_edge(scene, e, run_time=0.6):
    anims = [GrowArrow(e[0])]
    if len(e) > 1:
        anims.append(FadeIn(e[1]))
    scene.p(*anims, run_time=run_time)


def caption(s, color="slate", size=16):
    return txt(s, color, size).move_to([0, -3.15, 0])


# --------------------------------------------------------------------------- #
#  B01 — 23.85 s                                                              #
# --------------------------------------------------------------------------- #
class B01_TriplesThingsNotStrings(Timed):
    def construct(self):
        title = make_title("What Is a Knowledge Graph?")
        self.add(title)

        # 2.7 s — "three parts": three empty slots
        self.go(2.5)
        xs = [-4.2, 0, 4.2]
        slots = VGroup(*[
            RoundedRectangle(corner_radius=0.12, width=3.6, height=1.1,
                             stroke_color=PALETTE[c], stroke_width=2.5,
                             fill_color=PALETTE[c], fill_opacity=0.06).move_to([x, 1.3, 0])
            for x, c in zip(xs, ["teal", "crimson", "teal"])
        ])
        ph = VGroup(*[txt(s, "mute", 24).move_to(slots[i].get_center())
                      for i, s in enumerate(["thing", "relationship", "thing"])])
        self.p(LaggedStart(*[Create(s) for s in slots], lag_ratio=0.3),
               FadeIn(ph), run_time=1.2)

        # 5.8 s — "Bill Gates, founder of, Microsoft": slots fill word by word
        self.go(5.7)
        fill = VGroup(*[txt(s, c, 26).move_to(slots[i].get_center())
                        for i, (s, c) in enumerate([("Bill Gates", "teal"),
                                                     ("founder of", "crimson"),
                                                     ("Microsoft", "teal")])])
        for i in range(3):
            self.p(Transform(ph[i], fill[i]), run_time=0.5)

        # 7.6 s — the triple folds into two nodes joined by a labeled arrow
        self.go(7.6)
        a = node("Bill\nGates", "teal", [-3.6, -0.4, 0], r=0.95, size=24)
        b = node("Microsoft", "teal", [3.6, -0.4, 0], r=0.95, size=22)
        e = edge(a, b, "founder of", "crimson", size=24)
        self.p(ReplacementTransform(VGroup(slots[0], ph[0]), a),
               ReplacementTransform(VGroup(slots[2], ph[2]), b),
               ReplacementTransform(VGroup(slots[1], ph[1]), e), run_time=1.2)

        # ~9.0 s — "Each thing is a node"
        self.go(9.0)
        nlab = VGroup(txt("node", "teal", 24).next_to(a, DOWN, buff=0.3),
                      txt("node", "teal", 24).next_to(b, DOWN, buff=0.3))
        self.p(FadeIn(nlab), Indicate(a[0], color=PALETTE["gold"]),
               Indicate(b[0], color=PALETTE["gold"]), run_time=0.9)

        # ~10.7 s — "each relationship is an edge"
        self.go(10.7)
        elab = txt("edge", "crimson", 24).next_to(e[0], DOWN, buff=0.35)
        self.p(FadeIn(elab), Indicate(e[0], color=PALETTE["gold"]), run_time=0.9)

        # 14.5 s — "things, not strings"
        self.go(14.3)
        self.p(FadeOut(VGroup(a, b, e, nlab, elab)), run_time=0.5)
        slogan = card("Google, 2012:  \"things, not strings\"", "slate", 9.6, 0.9, size=26)
        slogan.move_to([0, 1.9, 0])
        show_card(self, slogan, run_time=0.9)

        # 16.2 s — the word "Apple" is a string: flat monospace characters
        self.go(16.1)
        chars = VGroup(*[
            VGroup(Square(side_length=0.85, color=PALETTE["mute"], stroke_width=2),
                   txt(ch, "ink", 34))
            for ch in "Apple"
        ]).arrange(RIGHT, buff=0.08).move_to([0, 0.0, 0])
        for sq in chars:
            sq[1].move_to(sq[0].get_center())
        slab = txt("a string: five characters", "mute", 22).next_to(chars, DOWN, buff=0.35)
        self.p(LaggedStart(*[FadeIn(c) for c in chars], lag_ratio=0.15),
               FadeIn(slab), run_time=1.0)

        # 19.8 s — "Apple the company … is a thing": the string lifts into a node
        self.go(19.6)
        apple = node("Apple\n(company)", "teal", [0, -0.2, 0], r=0.85, size=22)
        self.p(ReplacementTransform(chars, apple), FadeOut(slab), run_time=0.9)
        spokes = [("CEO", "gold", [-4.4, -0.9, 0]),
                  ("Supplier", "teal", [4.4, -0.9, 0]),
                  ("Ticker", "slate", [0, -2.65, 0])]
        outs = VGroup()
        for lab, col, pos in spokes:
            n = node(lab, col, pos, r=0.6 if lab == "Ticker" else 0.7, size=19)
            outs.add(VGroup(n, edge(apple, n, color=col)))
        self.p(LaggedStart(*[AnimationGroup(GrowArrow(o[1][0]), GrowFromCenter(o[0][0]),
                                            FadeIn(o[0][1])) for o in outs],
                           lag_ratio=0.35), run_time=1.6)
        thing = txt("a thing", "teal", 24).next_to(apple, UP, buff=0.25)
        self.p(FadeIn(thing), Indicate(apple[0], color=PALETTE["gold"]), run_time=0.8)

        self.finish(23.85)


# --------------------------------------------------------------------------- #
#  B02 — 23.32 s                                                              #
# --------------------------------------------------------------------------- #
class B02_FinanceGraph(Timed):
    def construct(self):
        title = make_title("What Finance Puts in the Graph")
        self.add(title)

        # 1.8 s — four node types, one by one
        self.go(1.6)
        chips = VGroup(*[
            card(lab, KIND[k], 2.7, 0.62, size=20)
            for lab, k in [("company", "company"), ("person", "person"),
                           ("event", "event"), ("security", "security")]
        ]).arrange(RIGHT, buff=0.3).move_to([0, 2.2, 0])
        for c in chips:
            show_card(self, c, run_time=0.55)
            self.go(self.t + 0.25)

        # the graph canvas: y from -3.0 to 1.4
        compA = node("Company\nA", "teal", [-4.6, -0.2, 0], r=0.8)
        compB = node("Company\nB", "teal", [-0.6, -0.2, 0], r=0.8)
        person = node("Person\nP", "gold", [-0.6, -2.4, 0], r=0.65)

        # 5.7 s — "this company supplies that one"
        self.go(5.5)
        show_node(self, compA)
        show_node(self, compB)
        sup = edge(compA, compB, "supplies", "teal", size=20)
        show_edge(self, sup)

        # 7.4 s — "this person sits on that board"
        self.go(7.3)
        show_node(self, person, run_time=0.5)
        board = edge(person, compB, "board member", "gold", size=20, side=RIGHT, buff=0.15)
        show_edge(self, board, run_time=0.5)

        # 9.5 s — "this bond was issued by that parent"
        self.go(9.3)
        parent = node("Parent\nCo", "teal", [3.2, -0.2, 0], r=0.8)
        bond = node("Bond\nX", "slate", [3.2, -2.4, 0], r=0.65)
        show_node(self, parent, run_time=0.5)
        owns = edge(parent, compB, "parent of", "teal", size=20)
        show_edge(self, owns, run_time=0.5)
        show_node(self, bond, run_time=0.5)
        iss = edge(bond, parent, "issued by", "slate", size=20, side=LEFT, buff=0.15)
        show_edge(self, iss, run_time=0.5)

        # 12.0 s — "Prices attach to the securities, dated": a dated price line,
        # an event drops in, the marker snaps the price on that date
        self.go(11.9)
        ax = Line([4.3, -3.0, 0], [6.2, -3.0, 0], color=PALETTE["ink"], stroke_width=2)
        pts = [[4.3, -2.2, 0], [4.65, -2.0, 0], [5.0, -2.3, 0], [5.35, -2.1, 0],
               [5.7, -2.6, 0], [6.2, -2.5, 0]]
        price = VMobject(color=PALETTE["slate"], stroke_width=3).set_points_as_corners(pts)
        plab = txt("price, by date", "slate", 16).next_to(ax, DOWN, buff=0.1)
        tether = DashedLine(bond[0].get_right(), [4.3, -2.2, 0], color=PALETTE["slate"],
                            stroke_width=2)
        self.p(Create(tether), Create(ax), run_time=0.6)
        self.p(Create(price), FadeIn(plab), run_time=1.4)

        self.go(14.6)
        event = node("Event\nE", "crimson", [-4.6, -2.4, 0], r=0.6, size=18)
        hits = edge(event, compA, "affects", "crimson", size=18, side=LEFT, buff=0.15)
        self.p(FadeIn(event, shift=UP * 0.6), run_time=0.6)
        show_edge(self, hits, run_time=0.5)
        marker = DashedLine([5.35, -3.0, 0], [5.35, -1.7, 0], color=PALETTE["crimson"],
                            stroke_width=3)
        snap = Dot([5.35, -2.1, 0], radius=0.09, color=PALETTE["crimson"])
        dlab = txt("event day", "crimson", 16).next_to(marker, UP, buff=0.08)
        self.p(Create(marker), FadeIn(snap, scale=2), FadeIn(dlab), run_time=0.8)

        graph = VGroup(compA, compB, person, parent, bond, sup, board, owns, iss, event, hits)
        pricebits = VGroup(ax, price, plab, tether, marker, snap, dlab)

        # 19.4 s — "A spreadsheet holds rows": graph moves right, a flat table on the left
        self.go(19.1)
        self.p(FadeOut(pricebits), FadeOut(chips), run_time=0.5)
        rows = VGroup(*[txt(r, "ink", 20) for r in [
            "Company A | supplies     | Company B",
            "Person P  | board member | Company B",
            "Bond X    | issued by    | Parent Co   …",
        ]]).arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to([0.4, 1.75, 0])
        frame = SurroundingRectangle(rows, color=PALETTE["mute"], buff=0.2, stroke_width=2)
        rl = txt("rows", "mute", 24).next_to(frame, LEFT, buff=0.3)
        self.p(Create(frame), FadeIn(rows), FadeIn(rl), run_time=0.8)

        # 21.9 s — "the paths between them": a path lights edge by edge; the table stays dark
        self.go(21.4)
        pl = txt("paths", "crimson", 24).move_to([5.3, 0.55, 0])
        self.p(rows.animate.set_opacity(0.35), FadeIn(pl), run_time=0.4)
        for e in (hits, sup, board):
            self.p(e[0].animate.set_color(PALETTE["crimson"]), run_time=0.4)

        self.finish(23.32)


# --------------------------------------------------------------------------- #
#  B03 — 26.22 s                                                              #
# --------------------------------------------------------------------------- #
class B03_BloombergAndGLEIF(Timed):
    def construct(self):
        title = make_title("Real Examples")
        self.add(title)

        # 0 s — "Bloomberg builds one of these internally": source card
        src = card("Bloomberg Knowledge Graph\nfrom a 2019 engineering talk (Meij)",
                   "slate", 9.2, 1.15, size=24).move_to([0, 2.05, 0])
        self.go(0.3)
        show_card(self, src, run_time=1.0)

        # 5.2 s — entity types pop in on the spoken word (left column)
        self.go(4.9)
        ents = ["companies", "people", "products", "instruments", "currencies", "places"]
        cols = ["teal", "gold", "teal", "slate", "sage", "crimson"]
        echips = VGroup(*[card(s, c, 2.9, 0.78, size=22, text_color="ink" if c == "sage" else c)
                          for s, c in zip(ents, cols)])
        echips.arrange_in_grid(rows=3, cols=2, buff=(0.3, 0.32)).move_to([-3.1, -0.75, 0])
        eh = txt("entities", "mute", 20).next_to(echips, UP, buff=0.2)
        self.p(FadeIn(eh), run_time=0.3)
        for c in echips:
            self.p(FadeIn(c, scale=0.8), run_time=0.45)

        # 9.3 s — relationship types draw as labeled arrows (right column)
        self.go(9.2)
        rels = ["supply chain", "subsidiary", "issuer", "board"]
        rgroup = VGroup()
        for i, r in enumerate(rels):
            y = 0.35 - i * 0.85
            arr = Arrow([1.6, y, 0], [3.3, y, 0], buff=0, color=PALETTE["crimson"],
                        stroke_width=3, max_tip_length_to_length_ratio=0.2)
            lab = txt(r, "crimson", 22).next_to(arr, RIGHT, buff=0.2)
            rgroup.add(VGroup(arr, lab))
        rh = txt("relationships", "mute", 20).move_to([3.2, 1.0, 0])
        self.p(FadeIn(rh), run_time=0.3)
        for g in rgroup:
            self.p(GrowArrow(g[0]), FadeIn(g[1]), run_time=0.55)
        note = caption("Redrawn (simplified) from Meij, Bloomberg, 2019")
        self.p(FadeIn(note), run_time=0.4)

        # 13.7 s — "read the news": a headline card; names snap to the companies chip
        self.go(13.5)
        self.p(FadeOut(rgroup), FadeOut(rh), run_time=0.4)
        head = card("NEWS · Company A halts\nshipments to Company B", "ink", 5.6, 1.15, size=20)
        head.move_to([3.15, 0.15, 0])
        self.p(FadeIn(head, shift=LEFT * 0.8), run_time=0.6)
        self.p(Indicate(echips[0], color=PALETTE["gold"]), run_time=0.7)
        illus = txt("illustrative headline", "mute", 16).next_to(head, DOWN, buff=0.15)
        self.p(FadeIn(illus), run_time=0.3)

        # ~15.8 s — "rank which connections matter for market-moving alerts"
        self.go(15.7)
        ranks = VGroup(*[
            card(s, c, 5.2, 0.52, size=18, fill=f)
            for s, c, f in [("1  A supplies B        ALERT", "crimson", 0.2),
                            ("2  B's board seats", "mute", 0.05),
                            ("3  B's bonds outstanding", "mute", 0.05)]
        ]).arrange(DOWN, buff=0.14).move_to([3.15, -1.95, 0])
        self.p(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in ranks], lag_ratio=0.3),
               run_time=0.9)
        self.p(Indicate(ranks[0], color=PALETTE["crimson"]), run_time=0.7)

        # 18.2 s — "There's an open one too": wipe to GLEIF
        self.go(18.2)
        self.p(FadeOut(VGroup(src, echips, eh, head, illus, ranks, note)), run_time=0.5)
        gl = card("GLEIF  ·  Level 2: who owns whom\nfree, open data", "teal", 9.2, 1.15,
                  size=24).move_to([0, 2.05, 0])
        show_card(self, gl, run_time=0.8)

        # ~20.5 s — a subsidiary climbs parent edges to its ultimate parent
        self.go(20.3)
        boxes = VGroup(*[
            card(s, c, 4.4, 0.7, size=22)
            for s, c in [("ultimate parent", "slate"), ("direct parent", "teal"),
                         ("subsidiary", "sage")]
        ]).arrange(DOWN, buff=0.55).move_to([0, -0.85, 0])
        links = VGroup(*[
            Arrow(boxes[i + 1].get_top(), boxes[i].get_bottom(), buff=0.06,
                  color=PALETTE["ink"], stroke_width=3)
            for i in range(2)
        ])
        self.p(FadeIn(boxes[2]), run_time=0.4)
        self.p(GrowArrow(links[1]), FadeIn(boxes[1]), run_time=0.6)
        self.p(GrowArrow(links[0]), FadeIn(boxes[0]), run_time=0.6)
        climber = Dot(boxes[2].get_left() + LEFT * 0.35, radius=0.12, color=PALETTE["crimson"])
        self.p(FadeIn(climber), run_time=0.3)
        self.p(climber.animate.move_to(boxes[1].get_left() + LEFT * 0.35), run_time=0.8)
        self.p(climber.animate.move_to(boxes[0].get_left() + LEFT * 0.35), run_time=0.8)
        self.p(Indicate(boxes[0], color=PALETTE["crimson"]), run_time=0.8)

        self.finish(26.22)


# --------------------------------------------------------------------------- #
#  B04 — 25.45 s                                                              #
# --------------------------------------------------------------------------- #
class B04_MultiHopGraphRAG(Timed):
    def construct(self):
        title = make_title("Why It Matters for AI")
        self.add(title)

        # 0.4 s — a fluent answer types in, tethered to a source
        self.go(0.4)
        ans = card("\"Company A's outlook is strong,\n driven by its supply partners.\"",
                   "ink", 8.4, 1.4, size=24).move_to([0, 1.0, 0])
        self.p(Create(ans[0]), Write(ans[1]), run_time=2.0)
        srcbox = card("source?", "mute", 2.6, 0.7, size=22).move_to([0, -1.6, 0])
        tether = Line(ans[0].get_bottom(), srcbox[0].get_top(), color=PALETTE["ink"],
                      stroke_width=3)
        self.p(Create(tether), FadeIn(srcbox), run_time=0.6)

        # 4.0 s — "nothing to trace it back to": the tether is cut
        self.go(3.8)
        cut = Cross(Square(0.4).move_to(tether.get_center()), stroke_color=PALETTE["crimson"],
                    stroke_width=5)
        self.p(Create(cut), tether.animate.set_stroke(color=PALETTE["crimson"], opacity=0.4),
               run_time=0.6)

        # 7.6 s — the multi-hop question
        self.go(7.3)
        self.p(FadeOut(VGroup(ans, srcbox, tether, cut)), run_time=0.4)
        q = txt("Which funds hold bonds from a supplier\nto a company that just issued a recall?",
                "ink", 24).move_to([0, 2.05, 0])
        ill = txt("illustrative", "mute", 16).next_to(q, DOWN, buff=0.12)
        self.p(Write(q), FadeIn(ill), run_time=1.4)

        # 12.6 s — "Search finds documents": four unconnected document cards, one hop each
        self.go(12.3)
        docs = VGroup(*[card(s, "mute", 4.4, 0.62, size=18, text_color="ink")
                        for s in ["doc: Company A issues recall",
                                  "doc: Supplier B supplies A",
                                  "doc: Bond X issued by B",
                                  "doc: Fund C holds Bond X"]])
        docs.arrange(DOWN, buff=0.18).move_to([-3.75, -0.45, 0])
        docs[1].shift(RIGHT * 0.35)
        docs[3].shift(RIGHT * 0.35)
        dl = txt("search: documents", "mute", 18).next_to(docs, UP, buff=0.2)
        self.p(LaggedStart(*[FadeIn(d, shift=UP * 0.2) for d in docs], lag_ratio=0.15),
               FadeIn(dl), run_time=0.9)

        # 13.6 s — "A graph walks the path": hop by hop to Fund C
        self.go(13.4)
        pos = [[1.2, 0.45, 0], [3.55, 0.45, 0], [3.55, -1.6, 0], [5.5, -1.6, 0]]
        labs = [("Company\nA", "teal"), ("Supplier\nB", "teal"), ("Bond\nX", "slate"),
                ("Fund\nC", "gold")]
        ns = VGroup(*[node(l, c, p_, r=0.75, size=19) for (l, c), p_ in zip(labs, pos)])
        hops = VGroup(edge(ns[1], ns[0], color="crimson"), edge(ns[1], ns[2], color="crimson"),
                      edge(ns[3], ns[2], color="crimson"))
        gl = txt("graph: path", "crimson", 18).move_to([3.45, 1.45, 0])
        self.p(FadeIn(gl), GrowFromCenter(ns[0][0]), FadeIn(ns[0][1]), run_time=0.4)
        order = [(0, 1), (1, 2), (2, 3)]
        for hi, (_, j) in enumerate(order):
            self.p(GrowArrow(hops[hi][0]), GrowFromCenter(ns[j][0]), FadeIn(ns[j][1]),
                   run_time=0.45)
        self.p(Indicate(ns[3], color=PALETTE["gold"], scale_factor=1.25), run_time=0.3)

        # 15.5 s — GraphRAG pipeline strip (documents fade)
        self.go(15.4)
        self.p(FadeOut(docs), FadeOut(dl), run_time=0.4)
        steps = VGroup(*[card(s, c, 2.15, 0.62, size=18)
                         for s, c in [("documents", "mute"), ("model", "slate"),
                                      ("graph", "teal"), ("answer", "gold")]])
        steps.arrange_in_grid(rows=4, cols=1, buff=0.32).move_to([-3.9, -0.85, 0])
        arrows = VGroup(*[Arrow(steps[i].get_bottom(), steps[i + 1].get_top(), buff=0.05,
                                color=PALETTE["ink"], stroke_width=3)
                          for i in range(3)])
        gr = txt("GraphRAG\nMicrosoft Research, 2024", "slate", 18).next_to(steps, UP,
                                                                           buff=0.15)
        self.p(FadeIn(gr), run_time=0.4)
        for i, s in enumerate(steps):
            self.p(FadeIn(s, shift=DOWN * 0.15), run_time=0.45)
            if i < 3:
                self.p(GrowArrow(arrows[i]), run_time=0.3)

        # 21.8 s — "only as good as the edges": one edge greys, the answer flickers
        self.go(21.6)
        self.p(hops[2][0].animate.set_stroke(color=PALETTE["mute"], opacity=0.5), run_time=0.6)
        self.p(ns[3].animate.set_opacity(0.35), run_time=0.25)
        self.p(ns[3].animate.set_opacity(1.0), run_time=0.25)
        self.p(ns[3].animate.set_opacity(0.35), run_time=0.25)

        # 24.1 s — "the edges go stale": a date stamp on that edge ages forward
        self.go(23.6)
        stamp = txt("checked: last week", "mute", 16).next_to(hops[2][0], DOWN, buff=0.75)
        old = txt("checked: a year ago", "crimson", 16).move_to(stamp.get_center())
        self.p(FadeIn(stamp), run_time=0.4)
        self.p(Transform(stamp, old), run_time=0.6)

        self.finish(25.45)
