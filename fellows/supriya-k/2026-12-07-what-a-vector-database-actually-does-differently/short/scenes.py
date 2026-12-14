"""scenes.py — portrait (9:16) Manim scenes for what-a-vector-database-actually-does-differently/short.
Full-length short (no beats cut): all 9 Manim beats re-laid-out for portrait. The frame is
narrow in x (frame_width=4.5, safe ±1.95) and unchanged in y (frame_height=8.0, safe ±3.4),
so every layout is restacked vertically: side-by-side panels stack, long notes wrap, and the
closeness beat becomes a list of real number pairs.

DATA + TIMING come from the landscape ../scenes.py (imported, not copied): the same numbers
read from ../py/*.out and ../sql/*.out at render time, the same quotes, the same measured audio
durations and narration-cue placement. Scene classes must be declared as plain Scene
subclasses named B0X_Name — run.sh finds them by regex.
"""
from manim import *
from pathlib import Path
import importlib.util
import random
import numpy as np

# `manim -r 2160,3840` does NOT reset the coordinate frame to portrait — without
# these two lines every scene below renders in the 16:9 default space.
config.frame_width = 4.5
config.frame_height = 8.0

# Import the landscape module for data/timing. run.sh's Gate A/W pre-flights run an
# ISOLATED COPY of this file in a temp dir, so fall back to the reel's real location.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-12-07-what-a-vector-database-actually-does-differently")
_parent = Path(__file__).resolve().parent.parent / "scenes.py"
if not _parent.is_file() or not (_parent.parent / "py").is_dir():
    _parent = _REEL / "scenes.py"
_spec = importlib.util.spec_from_file_location("landscape_scenes", _parent)
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)

# Pango kerns small Text badly at 4K portrait sizes. Every Text here is built at 3x and
# scaled down; the call sites keep the Text(...) form so Gate W still reads them.
_PangoText = Text
_REAL_MANIM = getattr(_PangoText, "__module__", "").startswith("manim.mobject")


def Text(s, font_size=48, **kw):
    if not _REAL_MANIM:  # Gate A's stand-in Manim (no-op scale()): give it the true visual size
        return _PangoText(s, font_size=font_size, **kw)
    return _PangoText(s, font_size=font_size * 3, **kw).scale(1 / 3)


def IText(s, font_size=48, **kw):
    return Text(s, font_size=font_size, slant="ITALIC", **kw)


CREAM, INK, TERRACOTTA, SEC, RULE_C, PALE, MONO = L.CREAM, L.INK, L.TERRACOTTA, L.SEC, L.RULE_C, L.PALE, L.MONO
SAFE_X = 1.9     # layout edge: 0.05 inside the ±1.95 portrait safe area (Gate B is strict at the edge)
NOTES, SCORE, SHARED, RANK = L.NOTES, L.SCORE, L.SHARED, L.RANK


def wrap(text, n):
    out, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    out.append(cur)
    return out


def fit(m, w=2 * SAFE_X):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def handle(scene):
    h = Text("Supriya", color=SEC, font_size=20, weight="BOLD").set_opacity(0.8)
    h.move_to([SAFE_X, -3.25, 0], aligned_edge=RIGHT)
    scene.add(h)
    return h


class Clock(L.Clock):
    """The landscape clock (same cues, same DUR) with the portrait handle."""

    def __init__(self, scene, bid):
        self.s, self.bid, self.t = scene, bid, 0.0
        self.DUR = L.dur(bid)
        scene.camera.background_color = CREAM
        handle(scene)


def lines(strs, size, color=INK, font=None, weight="NORMAL", buff=0.06, align=LEFT, **kw):
    if font:
        kw["font"] = font
    return VGroup(*[Text(s, color=color, font_size=size, weight=weight, **kw) for s in strs]
                  ).arrange(DOWN, buff=buff, aligned_edge=align)


def receipt(fname, label, y=3.25):
    f = Text(fname, font=MONO, color=SEC, font_size=13)
    ch = Text(label, font=MONO, color=TERRACOTTA, font_size=11, weight="BOLD")
    box = SurroundingRectangle(ch, color=TERRACOTTA, stroke_width=2, buff=0.06, corner_radius=0.04)
    return fit(VGroup(f, VGroup(box, ch)).arrange(RIGHT, buff=0.14).move_to([0, y, 0]))


def chip(s, size=11):
    t = Text(s, font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=2, buff=0.05, corner_radius=0.04)
    return fit(VGroup(b, t))


def quote(q, src, n=44, size=12):
    """A verbatim source line (wrapped) with its source chip underneath."""
    return VGroup(VGroup(*[IText(s, size, color=INK) for s in wrap(q, n)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                  chip(src, size - 1)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)


def stamp(word, size=22, angle=4):
    t = Text(word, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=4, buff=0.08, corner_radius=0.05)
    return fit(VGroup(b, t).rotate(angle * DEGREES))


def column(items, top=2.85, buff=0.16):
    """Stack items top-down from y=top, left-aligned at the safe edge, scaled to fit the width."""
    col = VGroup(*items).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    fit(col)
    col.move_to([0, top - col.height / 2, 0]).align_to([-SAFE_X, 0, 0], LEFT)
    return col


def rule(y):
    return Line([-SAFE_X, y, 0], [SAFE_X, y, 0], color=RULE_C, stroke_width=2)


def qtext(q, n=24, size=22):
    s = wrap(f"“{q}”", n)
    return lines(s, size, INK, weight="BOLD", buff=0.04)


def row(i, text, size=14, color=INK, n=None):
    body = lines(wrap(text, n), size, color, buff=0.03) if n else Text(text, color=color, font_size=size)
    return VGroup(Text(str(i), color=SEC, font_size=size, font=MONO, weight="BOLD"), body
                  ).arrange(RIGHT, buff=0.14, aligned_edge=UP)


def mark(ok, size=22):
    return Text("✓" if ok else "✗", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD")


def num(v):
    return v.replace("-", "−")


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_NoSharedWords(Scene):
    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("pages.db · table pages", "9 SCHOOL NOTES · ONE SQLITE TABLE"))
        q = qtext(L.Q, 22, 23)
        rows = VGroup(*[row(i, NOTES[i], 14, n=34) for i in range(1, 10)]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        zero = VGroup(Text("words in common", color=SEC, font_size=15, weight="BOLD"),
                      Text(str(SHARED[3]), color=TERRACOTTA, font_size=64, weight="BOLD")).arrange(RIGHT, buff=0.3)
        zf = RoundedRectangle(width=zero.width + 0.4, height=zero.height + 0.3, corner_radius=0.08,
                              stroke_color=TERRACOTTA, stroke_width=3)
        zg = VGroup(zf, zero)
        col = column([q, rows, zg], top=2.9, buff=0.3)
        zf.move_to(zero)
        c.run(FadeIn(rows, lag_ratio=0.08), rt=1.2)
        c.until("The question")
        c.run(FadeIn(q, shift=DOWN * 0.1), rt=0.6)
        r3 = rows[2]
        box = RoundedRectangle(width=r3.width + 0.16, height=r3.height + 0.12, corner_radius=0.05,
                               stroke_color=TERRACOTTA, stroke_width=3).move_to(r3)
        c.until("in note three")
        c.run(Create(box), r3[1].animate.set_color(TERRACOTTA), rt=0.6)
        c.until("But they don't share")
        c.run(Create(zf), FadeIn(zero), rt=0.6)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

class B04_LettersNotMeaning(Scene):
    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("sql/q1_hamster.out · q2_question.out", "REAL SQLITE OUTPUT"))
        h1 = Text("WHERE text LIKE '%hamster%'", color=SEC, font_size=15, font=MONO, weight="BOLD")
        r1 = VGroup(*[row(i, t, 15, n=32) for i, t in L.Q1]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        r1g = VGroup(r1, mark(True)).arrange(RIGHT, buff=0.25)
        h2 = lines(["WHERE … '%snack%' · '%furry%'", "      · '%pet%' · '%enjoy%'"], 15, SEC, font=MONO, weight="BOLD", buff=0.04)
        i9, t9 = L.Q2[0]
        r2 = VGroup(Text(str(i9), color=SEC, font_size=19, font=MONO, weight="BOLD"),
                    VGroup(*[Text(s, color=INK, font_size=19, t2c={"pet": TERRACOTTA}) for s in wrap(t9, 22)]
                           ).arrange(DOWN, buff=0.04, aligned_edge=LEFT)).arrange(RIGHT, buff=0.16, aligned_edge=UP)
        r2g = VGroup(r2, mark(False, 26)).arrange(RIGHT, buff=0.25)
        note = VGroup(Text("p · e · t", color=TERRACOTTA, font_size=20, font=MONO, weight="BOLD"),
                      lines(["sits inside “pets” —", "that's all LIKE checks"], 15, INK, buff=0.03)).arrange(RIGHT, buff=0.25)
        end = Text("letters, not meaning", color=INK, font_size=28, weight="BOLD")
        qt = quote(L.LIKE_Q, "SQLite docs, LIKE", 40, 12)
        col = column([h1, r1g, h2, r2g, note, end, qt], top=2.85, buff=0.28)
        rule1, rule2 = rule(h1.get_bottom()[1] - 0.08), rule(h2.get_bottom()[1] - 0.08)
        rule3 = rule(end.get_top()[1] + 0.14)
        c.run(FadeIn(h1), Create(rule1), rt=0.5)
        c.run(FadeIn(r1g, lag_ratio=0.2), rt=0.7)
        c.until("Search the question's words")
        c.run(FadeIn(h2), Create(rule2), rt=0.5)
        c.until("no pets are allowed")
        c.run(FadeIn(r2g), rt=0.6)
        c.until("The letters P, E, T")
        c.run(FadeIn(note), rt=0.6)
        c.until("SQL matches letters")
        c.run(Create(rule3), FadeIn(end), FadeIn(qt), rt=0.6)
        c.pad()


# ── B05 — EMBEDDING ───────────────────────────────────────────────────────────

class B05_Embedding(Scene):
    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("py/peek.out · py/build_db.py", "REAL NUMBERS · ALL-MINILM-L6-V2"))

        def numblock(vals):
            g = VGroup(Text("  ".join(num(v) for v in vals[:3]), color=INK, font_size=17, font=MONO),
                       Text("  ".join(num(v) for v in vals[3:]) + "  …", color=INK, font_size=17, font=MONO))
            return g.arrange(DOWN, buff=0.08, aligned_edge=LEFT)

        r3 = row(3, NOTES[3], 18, n=26)
        tag = Text("embedding", color=TERRACOTTA, font_size=18, font=MONO, weight="BOLD")
        e3 = numblock(L.NV)
        lab = Text(f"{L.N_DIM} numbers in all", color=TERRACOTTA, font_size=16, weight="BOLD")
        qa = Text("the question", color=SEC, font_size=16, weight="BOLD")
        qt = lines(wrap(L.Q, 26), 18, INK, buff=0.03)
        qtag = Text("embedding", color=TERRACOTTA, font_size=18, font=MONO, weight="BOLD")
        qn = numblock(L.QV)
        q1 = quote(L.CARD_Q, "model card, all-MiniLM-L6-v2", 40, 12)
        q2 = quote(L.PAIRS_Q, "model card", 40, 12)
        col = column([r3, tag, e3, lab, qa, qt, qtag, qn, q1, q2], top=2.85, buff=0.2)
        for m, dy in ((e3, 0.1), (lab, 0.12)):
            m.shift(UP * dy)
        c.run(FadeIn(r3), rt=0.6)
        c.until("an embedding")
        c.run(FadeIn(tag), rt=0.3)
        c.until("a list of three hundred")
        c.run(FadeIn(e3, shift=RIGHT * 0.1), rt=0.7)
        c.run(FadeIn(lab), rt=0.3)
        c.until("made by a model")
        c.run(FadeIn(qa), FadeIn(qt), FadeIn(qtag), FadeIn(qn, shift=RIGHT * 0.1), rt=0.7)
        c.until("The model learned")
        c.run(FadeIn(q1), FadeIn(q2), rt=0.6)
        c.pad()


# ── B08 — OUTPUT, cycle 2: the real ranking ───────────────────────────────────

class B08_Ranking(Scene):
    def construct(self):
        c = Clock(self, "B08")
        self.add(receipt("py/vector_search.out", "SAME TABLE · SAME QUESTION"))
        W, VMAX = 2.6, 0.5
        hdr = Text("closeness to the question", color=SEC, font_size=15, weight="BOLD")
        items = VGroup()
        for k, (s, i, n, t) in enumerate(RANK):
            col = TERRACOTTA if k == 0 else INK
            lab = row(i, t, 13, col)
            b = L.bar(s, VMAX, W, col, h=0.16)
            v = Text(f"{s:.3f}".replace("-", "−"), color=col, font_size=15, font=MONO, weight="BOLD")
            br = VGroup(b, v).arrange(RIGHT, buff=0.1)
            items.add(VGroup(lab, br).arrange(DOWN, buff=0.06, aligned_edge=LEFT))
        items.arrange(DOWN, buff=0.13, aligned_edge=LEFT)
        z = lines(["note 3 and the question:", f"{SHARED[3]} words in common"], 17, TERRACOTTA, weight="BOLD", buff=0.03)
        column([hdr, items, z], top=2.9, buff=0.22)
        for g in items:                       # bars start at a common left edge (indented under the id)
            g[1].align_to(g[0][1], LEFT)
        c.run(FadeIn(hdr), rt=0.4)
        c.run(*[FadeIn(g[0]) for g in items], rt=0.6)
        c.run(*[GrowFromEdge(g[1][0], LEFT) for g in items[:4]], rt=0.5)
        c.run(*[GrowFromEdge(g[1][0], LEFT) for g in items[4:]], rt=0.4)
        c.run(*[FadeIn(g[1][1]) for g in items], rt=0.4)
        c.until("Top of the list")
        c.run(Indicate(items[0][1][0], color=TERRACOTTA, scale_factor=1.05), rt=0.6)
        c.until("with zero words")
        c.run(FadeIn(z), rt=0.4)
        k9 = [k for k, r in enumerate(RANK) if r[1] == 9][0]
        k2 = [k for k, r in enumerate(RANK) if r[1] == 2][0]
        c.until("The no pets note")
        c.run(Create(SurroundingRectangle(items[k9], color=TERRACOTTA, stroke_width=2.5, buff=0.04, corner_radius=0.04)), rt=0.6)
        c.until("The bus note")
        c.run(Create(SurroundingRectangle(items[k2], color=SEC, stroke_width=2.5, buff=0.04, corner_radius=0.04)), rt=0.6)
        c.pad()


# ── B09 — CLOSENESS ───────────────────────────────────────────────────────────

class B09_Closeness(Scene):
    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("py/peek.out", "THE SCORE, COMPUTED BY HAND"))
        head = Text("closeness", color=INK, font_size=30, weight="BOLD")
        hdr = VGroup(Text("question", color=SEC, font_size=15, weight="BOLD"),
                     Text("note 3", color=TERRACOTTA, font_size=15, weight="BOLD")).arrange(RIGHT, buff=1.15)
        pairs = VGroup(*[VGroup(Text(num(a), color=INK, font_size=19, font=MONO, weight="BOLD"),
                                Text("×", color=SEC, font_size=19, weight="BOLD"),
                                Text(num(b), color=TERRACOTTA, font_size=19, font=MONO, weight="BOLD")).arrange(RIGHT, buff=0.3)
                         for a, b in zip(L.QV, L.NV)]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        more = Text(f"… {L.N_DIM - 6} more pairs", color=SEC, font_size=15)
        total = VGroup(Text(f"add up all {L.N_DIM} products =", color=INK, font_size=18, weight="BOLD"),
                       Text(f"{L.DOT:.3f}", color=TERRACOTTA, font_size=40, font=MONO, weight="BOLD")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        s1 = VGroup(Text("note 3 × itself", color=INK, font_size=17, weight="BOLD"),
                    Text(f"{L.SELF:.3f}", color=INK, font_size=22, font=MONO, weight="BOLD")).arrange(RIGHT, buff=0.25)
        lo = [r for r in RANK if r[1] in (7, 2)]
        s2 = VGroup(Text("unrelated, here:", color=SEC, font_size=15, weight="BOLD"),
                    *[VGroup(lines(wrap(t, 26), 13, SEC, buff=0.02),
                             Text(f"{s:.3f}".replace("-", "−"), color=SEC, font_size=15, font=MONO, weight="BOLD")
                             ).arrange(RIGHT, buff=0.15) for s, i, n, t in lo]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        column([head, hdr, pairs, more, total, s1, s2], top=2.85, buff=0.2)
        hdr[0].align_to(pairs, LEFT)
        hdr[1].align_to(VGroup(*[p[2] for p in pairs]), LEFT)
        bracket = Line(pairs.get_corner(UR) + RIGHT * 0.15, pairs.get_corner(DR) + RIGHT * 0.15, color=RULE_C, stroke_width=3)
        c.run(FadeIn(head), rt=0.5)
        c.until("Multiply the two lists")
        c.run(FadeIn(hdr), rt=0.3)
        c.run(LaggedStart(*[FadeIn(p) for p in pairs], lag_ratio=0.15), rt=1.0)
        c.run(FadeIn(more), Create(bracket), rt=0.3)
        sumrule = rule(total.get_top()[1] + 0.1)
        c.until("and add it all")
        c.run(Create(sumrule), FadeIn(total[0]), rt=0.4)
        c.run(FadeIn(total[1], scale=1.2), rt=0.5)
        c.until("A note against itself")
        c.run(FadeIn(s1), rt=0.5)
        c.until("unrelated notes here")
        c.run(FadeIn(s2), rt=0.5)
        c.pad()


# ── B10 — THE LIMIT ───────────────────────────────────────────────────────────

class B10_TheLimit(Scene):
    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("py/no_match.out", "A QUESTION NO NOTE ANSWERS"))
        q = qtext(L.Q_TRIP, 20, 24)

        def panel(title, body):
            g = VGroup(Text(title, color=SEC, font_size=16, weight="BOLD"), body).arrange(DOWN, buff=0.16)
            fr = RoundedRectangle(width=2 * SAFE_X, height=g.height + 0.4, corner_radius=0.1, stroke_color=RULE_C, stroke_width=2.5)
            return VGroup(fr, g.move_to(fr))

        sql = panel("regular database (SQL)", VGroup(Text(str(L.SQL_TRIP), color=INK, font_size=48, weight="BOLD"),
                                                     Text("rows", color=INK, font_size=18)).arrange(RIGHT, buff=0.2))
        s0, i0, t0 = L.TRIP[0]
        vec = panel("vector database", VGroup(Text(f"{s0:.3f}", color=TERRACOTTA, font_size=36, font=MONO, weight="BOLD"),
                                              lines(wrap(t0, 24), 16, INK, buff=0.03, align=ORIGIN)).arrange(DOWN, buff=0.12))
        st = stamp("closest ≠ right", 22, -4)
        top = VGroup(lines(["so: return the top few,", "with their scores"], 17, INK, weight="BOLD", buff=0.03),
                     quote(L.TOPK_Q, "sentence-transformers, util.semantic_search", 40, 12)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        column([q, sql, vec, st, top], top=2.85, buff=0.18)
        st.set_x(0.6)
        c.until("Ask")
        c.run(FadeIn(q, shift=DOWN * 0.1), rt=0.6)
        c.until("SQL returns nothing")
        c.run(FadeIn(sql), rt=0.6)
        c.until("The vector search still")
        c.run(FadeIn(vec), rt=0.6)
        c.run(FadeIn(st, scale=1.1), rt=0.4)
        c.until("That's why it returns")
        c.run(FadeIn(top), rt=0.6)
        c.pad()


# ── B11 — SCALE ───────────────────────────────────────────────────────────────

class B11_Scale(Scene):
    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("py/vector_search.py", "HOW IT SCALES"))
        lab1 = Text("9 notes: every one checked", color=INK, font_size=20, weight="BOLD").move_to([0, 2.8, 0])
        key = VGroup(Dot(radius=0.06, color=TERRACOTTA), Text("= the question", color=TERRACOTTA, font_size=14, weight="BOLD")
                     ).arrange(RIGHT, buff=0.08).move_to([0, 2.48, 0])
        qd = Dot([0, 1.45, 0], radius=0.08, color=TERRACOTTA)
        ang = [k * TAU / 9 + 0.3 for k in range(9)]
        notes = VGroup(*[Dot(qd.get_center() + 0.78 * np.array([np.cos(a), np.sin(a), 0]), radius=0.06, color=INK) for a in ang])
        spokes = VGroup(*[Line(qd.get_center(), d.get_center(), color=SEC, stroke_width=1.5) for d in notes])
        q1 = quote(L.BRUTE_Q, "sqlite-vec docs", 40, 12).move_to([0, 0.3, 0])
        c.run(FadeIn(lab1), FadeIn(key), FadeIn(qd), FadeIn(notes), rt=0.6)
        c.run(LaggedStart(*[Create(s) for s in spokes], lag_ratio=0.1), rt=1.0)
        c.run(FadeIn(q1), rt=0.4)

        lab2 = Text("millions: an index", color=INK, font_size=20, weight="BOLD").move_to([0, -0.3, 0])
        rng = random.Random(7)
        pts = [(rng.uniform(-1.85, 1.85), rng.uniform(-2.5, -1.15)) for _ in range(250)]
        field = VGroup(*[Dot([x, y, 0], radius=0.018, color=SEC) for x, y in pts])
        sch = Text("SCHEMATIC — NOT REAL DATA", color=SEC, font_size=11, font=MONO, weight="BOLD").move_to([0, -0.58, 0])
        c.until("With millions")
        c.run(FadeIn(lab2), FadeIn(field, lag_ratio=0.002), FadeIn(sch), rt=0.9)
        qc = np.array([-0.2, -1.83, 0])
        q2 = Dot(qc, radius=0.08, color=TERRACOTTA)
        hood = Circle(radius=0.5, color=TERRACOTTA, stroke_width=3).move_to(qc)
        inside = VGroup(*[d for d in field if np.linalg.norm(d.get_center() - qc) < 0.5])
        c.until("checks only a nearby")
        c.run(FadeIn(q2), Create(hood), inside.animate.set_color(INK), rt=0.8)
        miss = Dot(qc + np.array([0.42, 0.33, 0]), radius=0.05, color=TERRACOTTA)
        ml = Text("the very closest, missed", color=TERRACOTTA, font_size=13, weight="BOLD").move_to([0.55, -0.9, 0])
        c.until("much faster")
        c.run(Flash(hood, color=TERRACOTTA, line_length=0.12), rt=0.5)
        c.until("at the cost")
        c.run(FadeIn(miss), FadeIn(ml), rt=0.5)
        q3 = quote(L.PGV_Q, "pgvector README", 34, 11)
        q3.move_to([0, -2.98, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        c.run(FadeIn(q3), rt=0.4)
        c.pad()


# ── B12 — RAG ─────────────────────────────────────────────────────────────────

class B12_Rag(Scene):
    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("py/callback.out", "THE RAG REEL'S QUESTION"))
        rag = VGroup(VGroup(Text("RAG =", color=INK, font_size=28, weight="BOLD"),
                            Text("find the page", color=TERRACOTTA, font_size=28, weight="BOLD")).arrange(RIGHT, buff=0.18),
                     Text("→ answer from it", color=SEC, font_size=24, weight="BOLD")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        q = qtext(L.Q_HAM, 24, 21)
        n, t = L.V1_BEST
        a = VGroup(lines(["counting shared words", "(RAG ELI5 reel, rag_v1.out)"], 14, SEC, weight="BOLD", buff=0.02),
                   VGroup(lines(wrap(t, 24), 17, INK, buff=0.03), mark(False)).arrange(RIGHT, buff=0.2),
                   Text(f"shared words: {n}  (“the” × 4)", color=TERRACOTTA, font_size=14)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        s, i, t2 = L.CB[0]
        b = VGroup(Text("closeness", color=SEC, font_size=14, weight="BOLD"),
                   Text(f"{s:.3f}", color=TERRACOTTA, font_size=30, font=MONO, weight="BOLD"),
                   VGroup(lines(wrap(t2, 24), 17, INK, buff=0.03), mark(True)).arrange(RIGHT, buff=0.2)
                   ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        fa = RoundedRectangle(width=2 * SAFE_X, height=a.height + 0.3, corner_radius=0.08, stroke_color=RULE_C, stroke_width=2.5)
        fb = RoundedRectangle(width=2 * SAFE_X, height=b.height + 0.3, corner_radius=0.08, stroke_color=TERRACOTTA, stroke_width=2.5)
        ga, gb = VGroup(fa, a), VGroup(fb, b)
        column([rag, q, ga, gb], top=2.85, buff=0.4)
        a.move_to(fa).align_to(fa.get_left() + RIGHT * 0.15, LEFT)
        b.move_to(fb).align_to(fb.get_left() + RIGHT * 0.15, LEFT)
        ul = Line(rag[0][1].get_corner(DL) + DOWN * 0.06, rag[0][1].get_corner(DR) + DOWN * 0.06, color=TERRACOTTA, stroke_width=4)
        c.run(FadeIn(rag), rt=0.6)
        c.until("find-the-page step")
        c.run(Create(ul), rt=0.5)
        c.until("Remember our hamster")
        c.run(FadeIn(q), rt=0.5)
        c.until("Counting shared words")
        c.run(FadeIn(a), Create(fa), rt=0.6)
        c.until("Searching by closeness")
        c.run(FadeIn(b), Create(fb), rt=0.6)
        c.pad()


# ── B13 — SUMMARY ─────────────────────────────────────────────────────────────

class B13_Summary(Scene):
    def construct(self):
        c = Clock(self, "B13")
        head = Text("what's actually different", color=SEC, font_size=18, weight="BOLD")

        def block(title, strs, color):
            t = Text(title, color=color, font_size=30, weight="BOLD")
            return VGroup(t, lines(strs, 21, INK, buff=0.1)).arrange(DOWN, buff=0.22, aligned_edge=LEFT)

        a = block("regular database", ["rows where a condition", "is exactly true", "right for names,", "dates and prices"], INK)
        b = block("vector database", ["rows whose embeddings", "sit closest", "always an answer · ranked", "never a guarantee"], TERRACOTTA)
        column([head, a, b], top=2.9, buff=0.55)
        ua = Line(a[0].get_corner(DL) + DOWN * 0.07, a[0].get_corner(DR) + DOWN * 0.07, color=INK, stroke_width=3)
        ub = Line(b[0].get_corner(DL) + DOWN * 0.07, b[0].get_corner(DR) + DOWN * 0.07, color=TERRACOTTA, stroke_width=3)
        div = rule((a.get_bottom()[1] + b.get_top()[1]) / 2)
        c.run(FadeIn(head), Create(div), rt=0.5)
        c.until("a regular database returns")
        c.run(FadeIn(a[0]), Create(ua), FadeIn(a[1][:2]), rt=0.6)
        c.until("Right for names")
        c.run(FadeIn(a[1][2:]), rt=0.5)
        c.until("A vector database returns")
        c.run(FadeIn(b[0]), Create(ub), FadeIn(b[1][:2]), rt=0.6)
        c.until("Always an answer")
        c.run(FadeIn(b[1][2]), rt=0.4)
        c.until("never a guarantee")
        c.run(FadeIn(b[1][3]), rt=0.4)
        c.pad()
