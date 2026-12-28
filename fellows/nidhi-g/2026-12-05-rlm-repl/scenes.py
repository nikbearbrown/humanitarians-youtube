"""
Manim scenes for rlm-repl (16:9). Body beats B02-B09 + @HumanitariansAI outro B11.

Source: Zhang, Kraska & Khattab, Recursive Language Models, arXiv 2512.24601 (abstract, sec. 2,
Table 1). B02 curves are schematic (labelled). B04 "8,000,000 characters" is illustrative.

Claude palette: cream ground, warm ink, terracotta as the one accent (shapes only).
"""
import os

import numpy as np
from manim import *

HERE = os.path.dirname(os.path.abspath(__file__))
_HOME = os.environ.get("ART_HOME") or os.path.join(HERE, "..", "..", "brutalist")

try:
    import manimpango
    for _rel in ("runtime/fonts/EB_Garamond/static/EBGaramond-Regular.ttf",
                 "runtime/fonts/EB_Garamond/static/EBGaramond-Italic.ttf",
                 "runtime/fonts/PT_Mono/PTMono-Regular.ttf"):
        _p = os.path.join(_HOME, _rel)
        if os.path.isfile(_p):
            manimpango.register_font(_p)
except Exception:
    pass

PAGE = "#FAF9F5"
CARD = "#F2F0E9"
INK = "#3D3929"
INK_SOFT = "#73705F"
SPARK = "#D97757"
OK = "#5B7F4A"
SERIF = "EB Garamond"
MONO = "PT Mono"


def serif(s, size=40, color=INK):
    return Text(s, font=SERIF, font_size=size, color=color)


def mono(s, size=30, color=INK):
    return Text(s, font=MONO, font_size=size, color=color)


def fit(m, width):
    if m.width > width:
        m.scale_to_fit_width(width)
    return m


def spark_line(words):
    c = np.array([-5.85, 2.95, 0])
    arms = VGroup(*[
        Line(c + 0.2 * np.array([np.cos(a), np.sin(a), 0]),
             c - 0.2 * np.array([np.cos(a), np.sin(a), 0]),
             color=SPARK, stroke_width=6)
        for a in (0, np.pi / 3, 2 * np.pi / 3)])
    label = serif(words, 44).next_to(arms, RIGHT, buff=0.3)
    return VGroup(arms, label)


def wordmark(height):
    try:
        m = SVGMobject(os.path.join(HERE, "hai-wordmark.svg"))
        m.set_fill(INK, opacity=1).set_stroke(width=0)
        m.height = height
        return m
    except Exception:
        return serif("Humanitarians AI", int(height * 60))


def logo_bug():
    bug = wordmark(0.22)
    bug.set_fill(INK, opacity=0.4)
    return bug.move_to(np.array([4.95, -3.2, 0]))


def tick(color=OK, s=0.32):
    return VMobject(stroke_color=color, stroke_width=8).set_points_as_corners(
        [[-0.5 * s, 0, 0], [-0.1 * s, -0.4 * s, 0], [0.6 * s, 0.45 * s, 0]])


def box(w, h, fill=PAGE):
    return RoundedRectangle(corner_radius=0.14, width=w, height=h).set_fill(
        fill, opacity=1).set_stroke(INK_SOFT, width=2)


def bar(h=0.5):
    return Line(UP * h / 2, DOWN * h / 2, color=SPARK, stroke_width=8)


def _setup(self):
    self.camera.background_color = PAGE
    self.add(logo_bug())
    self.t = 0.0


def _at(self, target):
    now = getattr(self, "t", 0.0)
    if target > now:
        self.wait(target - now)
    self.t = max(now, target)


def _run(self, *anims, rt=0.6):
    self.play(*anims, run_time=rt)
    self.t = getattr(self, "t", 0.0) + rt


def cross(color=SPARK, s=0.3):
    return VGroup(Line([-s / 2, -s / 2, 0], [s / 2, s / 2, 0], color=color, stroke_width=8),
                  Line([-s / 2, s / 2, 0], [s / 2, -s / 2, 0], color=color, stroke_width=8))


def page_stack(h=4.2, w=3.0, n=5, rows=None):
    pages = VGroup(*[box(w, h).shift(RIGHT * 0.1 * i + UP * 0.1 * i) for i in range(n - 1, -1, -1)])
    front = pages[-1]
    k = rows or int((h - 0.6) / 0.3)
    lines = VGroup(*[Line(LEFT * (w / 2 - 0.3), RIGHT * (w / 2 - 0.3), color=INK_SOFT, stroke_width=3)
                     .set_opacity(0.35).move_to(front).shift(UP * (h / 2 - 0.4 - 0.3 * i)) for i in range(k)])
    return VGroup(pages, lines)


def chipbox(t, size=36, mono_=False, fill=PAGE):
    tx = mono(t, size) if mono_ else serif(t, size)
    b = box(tx.width + 0.5, tx.height + 0.4, fill=fill)
    return VGroup(b, tx.move_to(b))


def arr(a, b, color=INK):
    return Arrow(a, b, buff=0.12, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.25)



def card(w, h):
    """Borderless CARD tint: a border near text fuses with it in gate T (§8.6b)."""
    return RoundedRectangle(corner_radius=0.14, width=w, height=h).set_fill(CARD, opacity=1).set_stroke(width=0)


def node(t, size=28):
    tx = mono(t, size)
    c = card(tx.width + 0.45, tx.height + 0.35)
    return VGroup(c, tx.move_to(c))


def codelines(lines, size=30, indent=0.6):
    """Text() strips leading spaces, so indentation is a shift: (depth, text) pairs."""
    g = VGroup(*[mono(t, size) for _, t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    for m, (d, _) in zip(g, lines):
        m.shift(RIGHT * indent * d)
    return g




def lcard(t, size=40, w=3.0, h=0.95):
    c = card(w, h)
    return VGroup(c, serif(t, size).move_to(c))


# ── B02 — the problem: context rot (10.09 s) ────────────────────────────────

class B02_Rot(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The problem: context rot.")), rt=0.4)
        o = np.array([-5.4, -1.85, 0])
        xax = Line(o, o + RIGHT * 8.6, color=INK_SOFT, stroke_width=3)
        yax = Line(o, o + UP * 3.9, color=INK_SOFT, stroke_width=3)
        xl = serif("input length", 34, INK_SOFT).next_to(xax, DOWN, buff=0.2)
        yl = serif("accuracy", 34, INK_SOFT).next_to(yax, UP, buff=0.15).align_to(yax, LEFT)
        easy = VMobject(color=INK, stroke_width=6).set_points_smoothly(
            [o + [0.2, 3.3, 0], o + [3.0, 3.1, 0], o + [6.0, 2.7, 0], o + [8.2, 2.3, 0]])
        hard = VMobject(color=INK, stroke_width=6).set_points_smoothly(
            [o + [0.2, 3.1, 0], o + [2.5, 2.6, 0], o + [5.0, 1.2, 0], o + [8.2, 0.35, 0]])
        hard.set_stroke(INK_SOFT)
        le = serif("easier task", 32).next_to(easy.get_end(), RIGHT, buff=0.25)
        lh = serif("harder task", 32, INK_SOFT).next_to(hard.get_end(), RIGHT, buff=0.25)
        rot = serif("context rot", 48).move_to([0.6, 1.95, 0])
        pt = rot.get_bottom() + DOWN * 0.1
        pointer = Arrow(pt, o + [5.0, 1.45, 0], buff=0.1, color=SPARK, stroke_width=5, max_tip_length_to_length_ratio=0.2)
        note = mono("schematic, not data", 26, INK_SOFT).move_to([0, -2.85, 0]).align_to([-6.0, 0, 0], LEFT)
        self.run(Create(xax), Create(yax), FadeIn(xl), FadeIn(yl), FadeIn(note), rt=0.6)
        self.at(2.2)   # "As inputs grow, models get worse"
        self.run(Create(easy), Create(hard), rt=1.6)
        self.run(FadeIn(le), FadeIn(lh), rt=0.4)
        self.at(8.8)   # "Researchers call this context rot"
        self.run(FadeIn(rot), GrowArrow(pointer), rt=0.6)
        self.at(10.09)


# ── B03 — what a REPL is (9.54 s) ───────────────────────────────────────────

class B03_Repl(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("What a REPL is.")), rt=0.4)
        rd = lcard("Read").move_to([-3.75, 1.25, 0])
        ev = lcard("Evaluate").move_to([0.75, 1.25, 0])
        pr = lcard("Print").move_to([0.75, -1.05, 0])
        lp = lcard("Loop").move_to([-3.75, -1.05, 0])
        arrows = [arr(rd.get_right(), ev.get_left()), arr(ev.get_bottom(), pr.get_top()),
                  arr(pr.get_left(), lp.get_right()), arr(lp.get_top(), rd.get_bottom())]
        var = mono("x = 42", 34)
        vc = card(var.width + 0.7, var.height + 0.5)
        varg = VGroup(vc, var.move_to(vc)).move_to([4.6, 0.55, 0])
        cap = serif("survives\neach lap", 36, INK_SOFT).next_to(varg, DOWN, buff=0.3)
        self.at(2.4)   # "read some code, evaluate it, print the result, and loop"
        for st, a in zip((rd, ev, pr, lp), arrows):
            self.run(FadeIn(st), GrowArrow(a), rt=0.45)
        self.at(6.4)   # "Variables survive from one step to the next"
        self.run(FadeIn(varg), FadeIn(cap), rt=0.5)
        self.run(Indicate(var, color=INK, scale_factor=1.1), rt=0.8)
        self.at(9.54)


# ── B04 — the RLM setup (10.37 s) ───────────────────────────────────────────

class B04_Setup(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The RLM setup.")), rt=0.4)
        rc = card(5.2, 3.0).move_to([-3.3, 0.0, 0])
        rh = serif("the session", 38, INK_SOFT).next_to(rc, UP, buff=0.2).align_to(rc, LEFT)
        ctx = VGroup(mono('context = "..."', 32), mono("8,000,000 characters", 26, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        ctx.move_to(rc)
        mc = card(4.2, 3.0).move_to([3.8, 0.0, 0])
        mh = serif("the model", 38, INK_SOFT).next_to(mc, UP, buff=0.2).align_to(mc, LEFT)
        sees = VGroup(mono("len(context)", 28), mono("-> 8000000", 26, INK_SOFT),
                      mono("context[:80]", 28), mono("-> a preview", 26, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        sees.move_to(mc)
        a_code = arr([1.55, 0.65, 0], [-0.55, 0.65, 0])
        l_code = serif("code", 32).next_to(a_code, UP, buff=0.12)
        a_out = arr([-0.55, -0.65, 0], [1.55, -0.65, 0])
        l_out = serif("printout", 32).next_to(a_out, DOWN, buff=0.12)
        self.run(FadeIn(rc), FadeIn(rh), rt=0.4)
        self.at(2.8)   # "sits in that session as a variable"
        self.run(FadeIn(ctx), rt=0.5)
        self.at(4.6)   # "The model sees only its length and a short preview"
        self.run(FadeIn(mc), FadeIn(mh), FadeIn(sees), rt=0.6)
        self.at(7.2)   # "then writes code to search it and slice it up"
        self.run(GrowArrow(a_code), FadeIn(l_code), rt=0.4)
        self.run(GrowArrow(a_out), FadeIn(l_out), rt=0.4)
        self.at(10.37)


# ── B05 — the recursive part (8.32 s) ───────────────────────────────────────

class B05_Recurse(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The recursive part.")), rt=0.3)
        code = codelines([(0, "answers = []"), (0, "for part in parts:"), (1, "a = llm_query(q, part)"),
                          (1, "answers.append(a)")], 26, 0.5)
        cc = card(code.width + 0.7, code.height + 0.7)
        codeg = VGroup(cc, code.move_to(cc)).move_to([0, 0.35, 0]).align_to([-6.0, 0, 0], LEFT)
        parts, models, links = VGroup(), VGroup(), VGroup()
        for i in range(4):
            y = 1.55 - 0.85 * i
            p = VGroup(card(1.75, 0.62), mono(f"part {i + 1}", 26)).move_to([2.05, y, 0])
            p[1].move_to(p[0])
            m = VGroup(card(1.6, 0.62), serif("model", 32)).move_to([4.85, y, 0])
            m[1].move_to(m[0])
            parts.add(p); models.add(m)
            links.add(arr(p.get_right(), m.get_left()))
        res = mono("answers = [a1, a2, a3, a4]", 26).move_to([0, -2.35, 0]).align_to([-0.2, 0, 0], LEFT)
        self.run(FadeIn(codeg), FadeIn(parts), rt=0.5)
        self.at(3.2)   # "the model can call a model on each slice"
        for i in range(4):
            self.run(GrowArrow(links[i]), FadeIn(models[i]), rt=0.4)
        self.at(7.0)   # "and keep the answers in variables"
        self.run(FadeIn(res), rt=0.5)
        self.at(8.32)


# ── B06 — what the model actually sees (8.49 s) ─────────────────────────────

class B06_Sees(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("What the model sees.")), rt=0.3)

        def column(head, items, x, color=INK):
            c = card(5.6, 3.3).move_to([x, 0.35, 0])
            h = serif(head, 40).move_to(c.get_top() + DOWN * 0.55)
            body = VGroup(*[serif(t, 36, color) for t in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            body.next_to(h, DOWN, buff=0.35)
            return VGroup(c, h, body)
        goes = column("goes to the model", ["its own code", "short printouts"], 3.05)
        stays = column("stays in the session", ["the whole document", "every slice", "working results"], -3.05, INK_SOFT)
        tag = serif("so the model's own context stays small", 38).move_to([0, -2.4, 0])
        self.run(FadeIn(goes), rt=0.5)
        self.at(2.6)   # "The document and the working results stay in the session"
        self.run(FadeIn(stays), rt=0.5)
        self.at(6.0)   # "so the model's own context stays small"
        self.run(FadeIn(tag), rt=0.5)
        self.at(8.49)


# ── B07 — reported results (16.11 s) ────────────────────────────────────────

class B07_Results(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Reported results.")), rt=0.4)
        sub = serif("BrowseComp-Plus · 6–11 million tokens · GPT-5", 34, INK_SOFT)
        sub.move_to([0, 2.15, 0]).align_to([-6.0, 0, 0], LEFT)
        rows = (("base model", 0.0), ("search agent (BM25)", 51.0), ("summarizing agent", 70.5), ("RLM", 91.3))
        x0, full = -1.5, 5.9
        labels, bars, vals = VGroup(), VGroup(), VGroup()
        for i, (name, v) in enumerate(rows):
            y = 1.15 - 0.95 * i
            labels.add(serif(name, 38).move_to([0, y, 0]).align_to([-6.0, 0, 0], LEFT))
            w = max(full * v / 91.3, 0.06)
            b = Rectangle(width=w, height=0.5).set_fill(INK_SOFT, opacity=1).set_stroke(width=0)
            bars.add(b.move_to([x0 + w / 2, y, 0]))
            vals.add(mono("0 (didn't fit)" if v == 0 else f"{v:.1f}", 32).next_to(b, RIGHT, buff=0.3))
        cite = serif("Zhang, Kraska & Khattab, MIT · arXiv 2512.24601, Table 1", 32, INK_SOFT)
        cite.move_to([0, -2.75, 0]).align_to([-6.0, 0, 0], LEFT)
        self.run(FadeIn(sub), FadeIn(labels), FadeIn(cite), rt=0.6)
        self.at(4.4)   # "up to eleven million tokens of documents"
        self.run(LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars], lag_ratio=0.3), rt=1.8)
        self.run(FadeIn(vals), rt=0.4)
        self.at(8.6)   # "an RLM built on GPT-5 scored ninety-one percent"
        self.run(bars[3].animate.set_fill(INK), Indicate(vals[3], color=INK, scale_factor=1.12), rt=0.7)
        self.at(16.11)


# ── B08 — the catch (11.07 s) ───────────────────────────────────────────────

class B08_Catch(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The catch.")), rt=0.3)
        cards = VGroup()
        for i, t in enumerate(("needs a\nstrong coder", "first plan\nmatters", "sub-calls\nadd up")):
            c = card(3.7, 1.75)
            cards.add(VGroup(c, serif(t, 40).move_to(c)).move_to([-3.95 + 3.95 * i, 0.85, 0]))
        crit = serif("One critique: no reliable edge over plain keyword search", 38)
        src = serif("When Are Recursive Language Models Useful? (NeurIPS 2026)", 32, INK_SOFT)
        cg = VGroup(crit, src).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0, -1.75, 0]).align_to([-6.0, 0, 0], LEFT)
        self.at(2.2)   # "The model must be a strong coder"
        self.run(FadeIn(cards[0], shift=UP * 0.1), rt=0.4)
        self.at(3.6)   # "results depend on its first plan"
        self.run(FadeIn(cards[1], shift=UP * 0.1), rt=0.4)
        self.at(5.3)   # "and sub-calls add up"
        self.run(FadeIn(cards[2], shift=UP * 0.1), rt=0.4)
        self.at(6.9)   # "One critique found no reliable edge"
        self.run(FadeIn(cg), rt=0.5)
        self.at(11.07)


# ── B09 — where my project fits (8.85 s) — verdict/artifact page ───────────

class B09_Project(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Where my project fits.")), rt=0.3)
        c0 = np.array([-3.4, -0.1, 0])
        ring = Circle(radius=1.35, color=INK_SOFT, stroke_width=5).move_to(c0)
        tip = Triangle(color=INK_SOFT).set_fill(INK_SOFT, opacity=1).set_stroke(width=0).scale(0.14).rotate(-PI / 2)
        tip.move_to(c0 + UP * 1.35)
        lab = VGroup(serif("read", 34).next_to(ring, UP, buff=0.25), serif("run", 34).next_to(ring, RIGHT, buff=0.25),
                     serif("print", 34).next_to(ring, DOWN, buff=0.25), serif("loop", 34).next_to(ring, LEFT, buff=0.25))
        head = serif("cheap tools inside the loop", 38).move_to([3.1, 1.85, 0])
        chips = VGroup(*[node(t, 30) for t in ("search", "grep", "note", "submit")]).arrange_in_grid(2, 2, buff=(0.5, 0.45))
        chips.move_to([3.1, 0.25, 0])
        foot = serif("answers carry their sources", 36, INK_SOFT).move_to([3.1, -1.45, 0])
        self.run(Create(ring), FadeIn(tip), FadeIn(lab), rt=0.6)
        self.at(3.0)   # "puts cheap tools inside it"
        self.run(FadeIn(head), LaggedStart(*[FadeIn(c, scale=0.9) for c in chips], lag_ratio=0.25), rt=1.2)
        self.at(6.6)   # "notes that carry their sources"
        self.run(FadeIn(foot), rt=0.5)
        self.at(8.85)


# ── B11 — outro (2.99 s) ────────────────────────────────────────────────────

class B11_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("Recursive Language Models", 84)
        t2 = serif("code over context", 56, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        fit(title, 11.5)
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(2.99)
