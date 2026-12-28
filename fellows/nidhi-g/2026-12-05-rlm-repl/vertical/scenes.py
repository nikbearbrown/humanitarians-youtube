"""
Manim scenes for rlm-repl/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
Body beats B02-B09 + @HumanitariansAI outro B11.

Source: Zhang, Kraska & Khattab, Recursive Language Models, arXiv 2512.24601 (Table 1).
B02 curves are schematic (labelled). Claude palette; terracotta for shapes only.
"""
import os

import numpy as np
from manim import *

config.frame_height = 8.0
config.frame_width = 4.5

HERE = os.path.dirname(os.path.abspath(__file__))
_HOME = os.environ.get("ART_HOME") or os.path.join(HERE, "..", "..", "..", "brutalist")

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
    c = np.array([-1.75, 3.05, 0])
    arms = VGroup(*[
        Line(c + 0.15 * np.array([np.cos(a), np.sin(a), 0]),
             c - 0.15 * np.array([np.cos(a), np.sin(a), 0]),
             color=SPARK, stroke_width=6)
        for a in (0, np.pi / 3, 2 * np.pi / 3)])
    label = fit(serif(words, 36), 3.25).next_to(arms, RIGHT, buff=0.22)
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
    bug = wordmark(0.13)
    bug.set_fill(INK, opacity=0.4)
    return bug.move_to(np.array([1.2, -3.42, 0]))


def tick(color=OK, s=0.26):
    return VMobject(stroke_color=color, stroke_width=8).set_points_as_corners(
        [[-0.5 * s, 0, 0], [-0.1 * s, -0.4 * s, 0], [0.6 * s, 0.45 * s, 0]])


def box(w, h, fill=PAGE):
    # portrait: borderless card fill. At 9:16 a border sits too close to its text and gate T
    # reads the pair as one fused run (§8.6b), so grouping comes from the CARD tint instead.
    return RoundedRectangle(corner_radius=0.1, width=w, height=h).set_fill(
        CARD, opacity=1).set_stroke(width=0)


def bar(h=0.5):
    return Line(UP * h / 2, DOWN * h / 2, color=SPARK, stroke_width=8)



def wrap(text, size=37, maxw=3.4, color=INK):
    """Greedy word-wrap to a max width; returns left-aligned lines (never shrinks type)."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if cur and serif(trial, size).width > maxw:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    lines.append(cur)
    # one multi-line Text: a fixed baseline pitch, so lines without descenders are not crammed
    return Text("\n".join(lines), font=SERIF, font_size=size, color=color)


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


def cross(color=SPARK, s=0.24):
    return VGroup(Line([-s / 2, -s / 2, 0], [s / 2, s / 2, 0], color=color, stroke_width=7),
                  Line([-s / 2, s / 2, 0], [s / 2, -s / 2, 0], color=color, stroke_width=7))


def page_stack(h=2.6, w=2.0, n=4):
    pages = VGroup(*[box(w, h).shift(RIGHT * 0.07 * i + UP * 0.07 * i) for i in range(n - 1, -1, -1)])
    front = pages[-1]
    k = int((h - 0.4) / 0.2)
    lines = VGroup(*[Line(LEFT * (w / 2 - 0.2), RIGHT * (w / 2 - 0.2), color=INK_SOFT, stroke_width=2)
                     .set_opacity(0.35).move_to(front).shift(UP * (h / 2 - 0.28 - 0.2 * i)) for i in range(k)])
    return VGroup(pages, lines)


L = -1.85   # left text edge


L = -1.85   # left text edge


def chipbox(t, size=38, mono_=False, fill=PAGE):
    tx = mono(t, size) if mono_ else serif(t, size)
    b = box(tx.width + 0.4, tx.height + 0.3, fill=fill)
    return VGroup(b, tx.move_to(b))


def arr(a, b, color=INK):
    # fixed head size: Manim scales heads with length, and a short arrow's tiny head reads as
    # sub-floor text in gate T (72 px at 9:16 4K), so short arrows get a fuller head
    return Arrow(a, b, buff=0.08, color=color, stroke_width=5, tip_length=0.2, max_tip_length_to_length_ratio=0.7)


def left(m, y):
    return m.move_to([0, y, 0]).align_to([L, 0, 0], LEFT)




def card(w, h):
    """Borderless CARD tint: at 9:16 a border near text fuses with it in gate T (§8.6b)."""
    return RoundedRectangle(corner_radius=0.1, width=w, height=h).set_fill(CARD, opacity=1).set_stroke(width=0)


def codelines(lines, size=26, indent=0.4):
    """Text() strips leading spaces, so indentation is a shift: (depth, text) pairs."""
    g = VGroup(*[mono(t, size) for _, t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    for m, (d, _) in zip(g, lines):
        m.shift(RIGHT * indent * d)
    return g




def node(t, size=28):
    tx = mono(t, size)
    c = card(tx.width + 0.4, tx.height + 0.3)
    return VGroup(c, tx.move_to(c))


def ccard(t, size=36, w=1.6, h=0.8):
    c = card(w, h)
    return VGroup(c, serif(t, size).move_to(c))


# ── B02 — context rot (10.09 s) ─────────────────────────────────────────────

class B02_Rot(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Context rot.")), rt=0.4)
        o = np.array([-1.7, -1.2, 0])
        xax = Line(o, o + RIGHT * 3.45, color=INK_SOFT, stroke_width=3)
        yax = Line(o, o + UP * 3.1, color=INK_SOFT, stroke_width=3)
        yl = serif("accuracy", 36, INK_SOFT).next_to(yax, UP, buff=0.12).align_to(yax, LEFT)
        xl = serif("input length", 36, INK_SOFT).next_to(xax, DOWN, buff=0.15).align_to([L, 0, 0], LEFT)
        easy = VMobject(color=INK, stroke_width=6).set_points_smoothly(
            [o + [0.15, 2.7, 0], o + [1.3, 2.55, 0], o + [2.4, 2.3, 0], o + [3.3, 2.0, 0]])
        hard = VMobject(color=INK_SOFT, stroke_width=6).set_points_smoothly(
            [o + [0.15, 2.5, 0], o + [1.1, 2.1, 0], o + [2.1, 0.9, 0], o + [3.3, 0.3, 0]])
        le = serif("easier", 36).move_to(o + [2.75, 2.85, 0])
        lh = serif("harder", 36, INK_SOFT).move_to(o + [2.55, 1.35, 0])
        rot = left(serif("context rot", 46), -2.35)
        pointer = Arrow(rot.get_right() + RIGHT * 0.15 + UP * 0.1, o + [2.95, 0.55, 0], buff=0.08,
                        color=SPARK, stroke_width=5, max_tip_length_to_length_ratio=0.25)
        note = left(mono("schematic only", 26, INK_SOFT), -3.0)
        self.run(Create(xax), Create(yax), FadeIn(yl), FadeIn(xl), FadeIn(note), rt=0.6)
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
        rd = ccard("Read").move_to([-1.05, 1.7, 0])
        ev = ccard("Evaluate").move_to([1.05, 1.7, 0])
        pr = ccard("Print").move_to([1.05, -0.05, 0])
        lp = ccard("Loop").move_to([-1.05, -0.05, 0])
        arrows = [arr(rd.get_right(), ev.get_left()), arr(ev.get_bottom(), pr.get_top()),
                  arr(pr.get_left(), lp.get_right()), arr(lp.get_top(), rd.get_bottom())]
        var = mono("x = 42", 32)
        vc = card(var.width + 0.6, var.height + 0.45)
        varg = VGroup(vc, var.move_to(vc)).move_to([0, -1.55, 0]).align_to([L, 0, 0], LEFT)
        cap = left(serif("survives each lap", 36, INK_SOFT), -2.45)
        # stations and the empty variable card are the frame; arrows and the value arrive on cue
        self.run(FadeIn(VGroup(rd, ev, pr, lp)), FadeIn(varg), rt=0.4)
        self.at(2.4)   # "read some code, evaluate it, print the result, and loop"
        for a in arrows:
            self.run(GrowArrow(a), rt=0.45)
        self.at(6.4)   # "Variables survive from one step to the next"
        self.run(FadeIn(cap), rt=0.5)
        self.run(Indicate(var, color=INK, scale_factor=1.1), rt=0.8)
        self.at(9.54)


# ── B04 — the RLM setup (10.37 s) ───────────────────────────────────────────

class B04_Setup(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The RLM setup.")), rt=0.4)
        sh = left(serif("the session", 36, INK_SOFT), 2.45)
        sc = card(3.7, 1.25).move_to([0, 1.55, 0])
        ctx = VGroup(mono('context = "..."', 26), mono("8,000,000 chars", 26, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        ctx.move_to(sc).align_to(sc, LEFT).shift(RIGHT * 0.2)
        up = arr([-0.75, -0.15, 0], [-0.75, 0.85, 0])
        dn = arr([-0.25, 0.85, 0], [-0.25, -0.15, 0])
        lu = serif("code", 36).next_to(up, LEFT, buff=0.2)
        ld = serif("printout", 36).next_to(dn, RIGHT, buff=0.2)
        mh = left(serif("the model", 36, INK_SOFT), -0.55)
        mc = card(3.7, 1.75).move_to([0, -1.75, 0])
        sees = VGroup(mono("len(context)", 26), mono("-> 8000000", 26, INK_SOFT),
                      mono("context[:80]", 26), mono("-> a preview", 26, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        sees.move_to(mc).align_to(mc, LEFT).shift(RIGHT * 0.2)
        self.run(FadeIn(sc), FadeIn(sh), FadeIn(mc), FadeIn(mh), rt=0.4)
        self.at(2.8)   # "sits in that session as a variable"
        self.run(FadeIn(ctx), rt=0.5)
        self.at(4.6)   # "The model sees only its length and a short preview"
        self.run(FadeIn(sees), rt=0.6)
        self.at(7.2)   # "then writes code to search it and slice it up"
        self.run(GrowArrow(up), FadeIn(lu), rt=0.4)
        self.run(GrowArrow(dn), FadeIn(ld), rt=0.4)
        self.at(10.37)


# ── B05 — the recursive part (8.32 s) ───────────────────────────────────────

class B05_Recurse(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The recursive part.")), rt=0.3)
        code = codelines([(0, "out = []"), (0, "for p in parts:"), (1, "a = llm(q, p)"), (1, "out.append(a)")], 26, 0.35)
        cc = card(3.7, code.height + 0.4)
        codeg = VGroup(cc, code.move_to(cc).align_to(cc, LEFT).shift(RIGHT * 0.2)).move_to([0, 1.65, 0])
        parts, models, links = VGroup(), VGroup(), VGroup()
        for i in range(4):
            y = 0.35 - 0.72 * i
            p = VGroup(card(1.5, 0.56), mono(f"part {i + 1}", 26)).move_to([-1.1, y, 0])
            p[1].move_to(p[0])
            m = VGroup(card(1.35, 0.56), serif("model", 36)).move_to([1.15, y, 0])
            m[1].move_to(m[0])
            parts.add(p); models.add(m)
            links.add(arr(p.get_right(), m.get_left()))
        res = left(mono("out = [a1..a4]", 26), -2.65)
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
        self.run(FadeIn(spark_line("What it sees.")), rt=0.3)

        def column(head, items, y, h, color=INK):
            c = card(3.7, h).move_to([0, y, 0])
            hd = serif(head, 38)
            body = serif("\n".join(items), 36, color)
            g = VGroup(hd, body).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            g.move_to(c).align_to(c, LEFT).shift(RIGHT * 0.2)
            return VGroup(c, g)
        goes = column("goes to the model", ["its own code", "short printouts"], 1.65, 1.55)
        stays = column("stays in session", ["the document", "every slice", "working results"], -0.55, 2.05, INK_SOFT)
        tag = left(serif("model context\nstays small", 38), -2.55)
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
        sub = left(serif("BrowseComp-Plus,\nup to 11M tokens", 36, INK_SOFT), 2.2)
        rows = (("base model", 0.0), ("search agent", 51.0), ("summarizing agent", 70.5), ("RLM", 91.3))
        full = 2.4
        labels, bars, vals = VGroup(), VGroup(), VGroup()
        for i, (name, v) in enumerate(rows):
            y = 1.15 - 0.93 * i
            labels.add(left(serif(name, 36), y))
            w = max(full * v / 91.3, 0.05)
            b = Rectangle(width=w, height=0.36).set_fill(INK_SOFT, opacity=1).set_stroke(width=0)
            bars.add(b.move_to([L + w / 2, y - 0.43, 0]))
            vals.add(mono("0, didn't fit" if v == 0 else f"{v:.1f}", 26 if v == 0 else 28).next_to(b, RIGHT, buff=0.2))
        cite = left(VGroup(serif("Zhang et al., GPT-5", 36, INK_SOFT), mono("arXiv 2512.24601", 26, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.1), -2.75)
        self.run(FadeIn(sub), FadeIn(labels), FadeIn(cite), rt=0.6)
        self.at(4.4)   # "up to eleven million tokens of documents"
        self.run(LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars], lag_ratio=0.3), rt=1.8)
        self.run(FadeIn(vals), rt=0.4)
        self.at(8.6)   # "an RLM built on GPT-5 scored ninety-one percent"
        self.run(bars[3].animate.set_fill(INK), rt=0.6)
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
            c = card(3.7, 1.15)
            tx = serif(t, 36).move_to(c).align_to(c, LEFT).shift(RIGHT * 0.2)
            cards.add(VGroup(c, tx).move_to([0, 1.9 - 1.35 * i, 0]))
        crit = left(serif("One critique:\nno reliable edge\nover plain search", 36), -2.2)
        src = left(serif("(NeurIPS 2026)", 36, INK_SOFT), -3.1)
        self.run(FadeIn(VGroup(*[c[0] for c in cards])), rt=0.3)
        self.at(2.2)   # "The model must be a strong coder"
        self.run(FadeIn(cards[0][1]), rt=0.4)
        self.at(3.4)   # "results depend on its first plan"
        self.run(FadeIn(cards[1][1]), rt=0.4)
        self.at(4.6)   # leading "and sub-calls add up"
        self.run(FadeIn(cards[2][1]), rt=0.4)
        self.at(5.2)   # leading "One critique found no reliable edge" (keeps the midpoint frame filled)
        self.run(FadeIn(crit), FadeIn(src), rt=0.5)
        self.at(11.07)


# ── B09 — where my project fits (8.85 s) — verdict/artifact page ───────────

class B09_Project(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Where it fits.")), rt=0.3)
        c0 = np.array([0, 1.55, 0])
        ring = Circle(radius=0.8, color=INK_SOFT, stroke_width=5).move_to(c0)
        tip = Triangle(color=INK_SOFT).set_fill(INK_SOFT, opacity=1).set_stroke(width=0).scale(0.12).rotate(-PI / 2)
        tip.move_to(c0 + UP * 0.8)
        inner = serif("loop", 38).move_to(c0)
        head = left(serif("cheap tools inside", 36), 0.25)
        chips = VGroup(*[node(t, 26) for t in ("search", "grep", "note", "submit")]).arrange_in_grid(2, 2, buff=(0.3, 0.3))
        chips.move_to([0, -0.95, 0]).align_to([L, 0, 0], LEFT)
        foot = left(serif("answers carry\ntheir sources", 36, INK_SOFT), -2.55)
        self.run(Create(ring), FadeIn(tip), FadeIn(inner), rt=0.6)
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
        t1 = serif("Recursive\nLanguage\nModels", 72)
        t2 = serif("code over context", 40, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.4, 0])
        fit(title, 3.6)
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(2.99)
