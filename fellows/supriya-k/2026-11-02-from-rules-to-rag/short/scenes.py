"""scenes.py — portrait (9:16) Manim scenes for from-rules-to-rag/short.
Full-length short (no beats cut): all 7 Manim beats re-laid-out for portrait. The frame is
narrow in x (frame_width=4.5, safe ±1.95) and unchanged in y (frame_height=8.0, safe ±3.4),
so every layout is restacked vertically: B01's timeline runs top to bottom, B11's chain is a
column, and B09's attention row becomes a column of words with a bar per word (the same real
weights; bar length instead of line thickness).

DATA + TIMING come from the landscape ../scenes.py (imported, not copied): the same numbers
read from ../py/*.out at render time, the same paper constants, the same measured audio
durations and narration-cue placement. Scene classes must be declared as plain Scene
subclasses named B0X_Name — run.sh finds them by regex.
"""
from manim import *
from pathlib import Path
import importlib.util

# `manim -r 2160,3840` does NOT reset the coordinate frame to portrait — without
# these two lines every scene below renders in the 16:9 default space.
config.frame_width = 4.5
config.frame_height = 8.0

# Import the landscape module for data/timing. run.sh's Gate A/W pre-flights run an
# ISOLATED COPY of this file in a temp dir, so fall back to the reel's real location.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-02-from-rules-to-rag")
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


CREAM, INK, TERRACOTTA, SEC, RULE_C, PALE, MONO = L.CREAM, L.INK, L.TERRACOTTA, L.SEC, L.RULE_C, L.PALE, L.MONO
itext, _w = L.itext, L._w
SAFE_X = 1.9     # layout edge: 0.05 inside the ±1.95 portrait safe area (Gate B is strict at the edge)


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


def lines(strs, size, color=INK, font=None, weight="NORMAL", buff=0.06, align=LEFT):
    kw = {"font": font} if font else {}
    return VGroup(*[Text(s, color=color, font_size=size, weight=weight, **kw) for s in strs]
                  ).arrange(DOWN, buff=buff, aligned_edge=align)


def title(t, subs):
    g = VGroup(Text(t, color=INK, font_size=30, weight="BOLD"),
               lines(subs, 13, SEC, font=MONO, buff=0.04, align=ORIGIN)).arrange(DOWN, buff=0.1)
    return fit(g).move_to([0, 3.0, 0])


def stamp(word, size=22, angle=4):
    t = Text(word, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=4, buff=0.08, corner_radius=0.05)
    return fit(VGroup(b, t).rotate(angle * DEGREES))


def receipt(fname, label, y=3.25):
    f = Text(fname, font=MONO, color=SEC, font_size=14)
    ch = Text(label, font=MONO, color=TERRACOTTA, font_size=12, weight="BOLD")
    box = SurroundingRectangle(ch, color=TERRACOTTA, stroke_width=2, buff=0.06, corner_radius=0.04)
    return fit(VGroup(f, VGroup(box, ch)).arrange(RIGHT, buff=0.16).move_to([0, y, 0]))


def bar(value, vmax, width, color, h=0.22):
    return Rectangle(width=max(0.03, width * value / vmax), height=h, stroke_width=0,
                     fill_color=color, fill_opacity=1)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_SixAnswers(Scene):
    def construct(self):
        c = Clock(self, "B01")
        q = lines(["What should the", "machine say next?"], 34, INK, weight="BOLD", align=ORIGIN).move_to([0, 2.65, 0])
        c.run(Write(q), rt=1.2)
        AX = -0.9
        YS = [1.25 - k * 0.68 for k in range(6)]
        axis = Line([AX, YS[0] + 0.25, 0], [AX, YS[-1] - 0.25, 0], color=INK, stroke_width=4)
        stops = VGroup()
        for y, (yr, mech) in zip(YS, L.ERAS):
            d = Dot([AX, y, 0], radius=0.07, color=TERRACOTTA)
            t = VGroup(Text(yr, color=INK, font_size=24, weight="BOLD"),
                       Text(mech, color=SEC, font_size=22)).arrange(RIGHT, buff=0.18)
            t.next_to(d, RIGHT, buff=0.2)
            stops.add(VGroup(d, t))
        c.run(Create(axis), rt=0.4)
        c.run(LaggedStart(*[FadeIn(s, shift=LEFT * 0.1) for s in stops], lag_ratio=0.25), rt=2.2)

        c.until("Each answer failed")
        arcs = VGroup(*[CurvedArrow([AX - 0.15, YS[i] - 0.08, 0], [AX - 0.15, YS[i + 1] + 0.08, 0],
                                    angle=0.9, color=TERRACOTTA, stroke_width=4, tip_length=0.12)
                        for i in range(5)])
        cap = VGroup(itext("each failure is", 20, SEC), itext("the next one's reason", 20, SEC)
                     ).arrange(DOWN, buff=0.04, aligned_edge=LEFT).move_to([-SAFE_X, -2.85, 0], aligned_edge=LEFT)
        c.run(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.2), FadeIn(cap), rt=1.6)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

class B04_RuleBreaks(Scene):
    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("eliza_rule.out", "ONE RULE, REBUILT"))
        src = lines(["Weizenbaum's rule (Comm. ACM, 1966):", "(0 YOU 0 ME) →",
                     "(WHAT MAKES YOU THINK I 3 YOU)"], 12, SEC, font=MONO, buff=0.04)
        src.move_to([-SAFE_X, 2.7, 0], aligned_edge=LEFT)
        self.add(src)
        YS = [1.75, 0.35, -1.05]
        rows = []
        for (inp, rep), y in zip(L.ELIZA, YS):
            t = Text(inp, color=INK, font_size=24)
            parts, i = [], 0
            for tok in inp.split():
                parts.append((t[i:i + len(tok)], tok)); i += len(tok)
            t.move_to([-SAFE_X, y, 0], aligned_edge=LEFT)
            r = fit(lines(wrap("→ " + rep, 26), 14, INK, font=MONO, buff=0.04), 3.6)
            r.next_to(t, DOWN, buff=0.12).align_to(t, LEFT).shift(RIGHT * 0.1)
            rows.append((t, parts, r))

        def show(k):
            t, parts, r = rows[k]
            keys = [m for m, w in parts if _w(w) in ("you", "me")]
            c.run(FadeIn(t, shift=RIGHT * 0.05), rt=0.5)
            if keys:
                c.run(*[m.animate.set_color(TERRACOTTA) for m in keys], rt=0.4)
            if len(keys) == 2:
                n = [_w(w) for _, w in parts]
                i = n.index("you"); j = n.index("me", i)
                box = SurroundingRectangle(VGroup(*[m for m, _ in parts[i + 1:j]]), color=INK,
                                           stroke_width=2, buff=0.04, corner_radius=0.03)
                c.run(Create(box), rt=0.4)
            c.run(FadeIn(r, shift=RIGHT * 0.05), rt=0.5)

        c.until("On his own example")
        show(0)
        c.until("But You are not")
        show(1)
        st1 = stamp("no grammar", 20, 4).next_to(rows[1][2], DOWN, buff=0.08).align_to([SAFE_X - 0.05, 0, 0], RIGHT)
        c.run(FadeIn(st1, scale=1.3), rt=0.4)
        c.until("And I feel hated")
        show(2)
        st2 = stamp("no meaning", 20, -4).next_to(rows[2][2], DOWN, buff=0.08).align_to([SAFE_X - 0.05, 0, 0], RIGHT)
        c.run(FadeIn(st2, scale=1.3), rt=0.4)
        c.until("It never knew")
        cap = Text("pattern ≠ meaning", color=INK, font_size=28, weight="BOLD").move_to([0, -2.6, 0])
        c.run(Write(cap), rt=0.8)
        c.pad()


# ── B07 — OUTPUT, cycle 2 ─────────────────────────────────────────────────────

class B07_CountsBreak(Scene):
    def construct(self):
        c = Clock(self, "B07")
        self.add(receipt("bigram.out", "REAL TEXT · WSJ SAMPLE"))
        c.until("After new")
        head = Text("after “new”, what came next?", color=INK, font_size=22, weight="BOLD")
        fit(head).move_to([0, 2.75, 0])
        bars = VGroup()
        top = L.NEW_TOP[0][1]
        for k, (w, n) in enumerate(L.NEW_TOP):
            y = 2.25 - k * 0.38
            lab = Text(w, color=INK, font_size=20).move_to([-0.7, y, 0], aligned_edge=RIGHT)
            b = bar(n, top, 2.0, TERRACOTTA if k == 0 else RULE_C).move_to([-0.55, y, 0], aligned_edge=LEFT)
            num = Text(str(n), color=INK, font_size=18, weight="BOLD").next_to(b, RIGHT, buff=0.08)
            bars.add(VGroup(lab, b, num))
        tot = Text(f"of {L.NEW_TOTAL} times “new” appeared", color=SEC, font_size=16).move_to([0, 0.75, 0])
        c.run(FadeIn(head), rt=0.4)
        c.run(GrowFromEdge(bars[0][1], LEFT), FadeIn(bars[0][0]), FadeIn(bars[0][2]), rt=0.6)
        c.run(*[GrowFromEdge(b[1], LEFT) for b in bars[1:]], *[FadeIn(b[0]) for b in bars[1:]],
              *[FadeIn(b[2]) for b in bars[1:]], FadeIn(tot), rt=0.7)

        c.until("But about half")
        big = Text(f"{L.UNSEEN:.1f}%", color=TERRACOTTA, font_size=64, weight="BOLD").move_to([0, 0.05, 0])
        bl = lines(["of word pairs in held-out text", "never appeared in the counts"], 16, INK, align=ORIGIN)
        bl.next_to(big, DOWN, buff=0.1)
        c.run(FadeIn(big, scale=1.15), FadeIn(bl), rt=0.7)

        c.until("It saw stock fell")
        r1 = VGroup(Text("stock fell", color=INK, font_size=22, weight="BOLD"),
                    Text(f"seen {L.FELL['stock']}×", color=INK, font_size=20)).arrange(RIGHT, buff=0.3)
        r2 = VGroup(Text("shares fell", color=INK, font_size=22, weight="BOLD"),
                    Text(f"seen {L.FELL['shares']}×", color=TERRACOTTA, font_size=20, weight="BOLD")
                    ).arrange(RIGHT, buff=0.3)
        VGroup(r1, r2).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([0, -1.3, 0])
        c.run(FadeIn(r1, shift=UP * 0.05), rt=0.5)
        c.run(FadeIn(r2, shift=UP * 0.05), rt=0.5)

        c.until("To a counter")
        st = stamp("stock ≠ shares", 24, -4).move_to([0, -2.05, 0])
        q = lines(["“n-gram models are linguistically", "simpleminded” — Brown et al. 1990"], 12, SEC)
        q.move_to([-SAFE_X, -2.7, 0], aligned_edge=LEFT)
        c.run(FadeIn(st, scale=1.3), FadeIn(q), rt=0.6)
        c.pad()


# ── B08 — era 3 ───────────────────────────────────────────────────────────────

class B08_WordVectors(Scene):
    def construct(self):
        c = Clock(self, "B08")
        t = title("word2vec · 2013", ["Mikolov et al. · trained to", "predict each word's neighbors"])
        c.run(FadeIn(t, shift=DOWN * 0.1), rt=0.6)

        c.until("Every word gets")
        w = Text("stock", color=INK, font_size=30, weight="BOLD").move_to([0, 2.05, 0])
        nums = "[ " + ", ".join(f"{x:.2f}" for x in L.STOCK5) + ", … ]"
        v = fit(Text(nums, color=INK, font_size=16, font=MONO)).next_to(w, DOWN, buff=0.15)
        n50 = itext("50 numbers per word (the real first five)", 16, SEC).next_to(v, DOWN, buff=0.08)
        c.run(Write(w), rt=0.5)
        c.run(FadeIn(v, shift=DOWN * 0.1), FadeIn(n50), rt=0.9)

        c.until("Words in similar company")
        sc = lines(["similar company →", "similar lists"], 24, INK, weight="BOLD", align=ORIGIN).move_to([0, 0.8, 0])
        c.run(FadeIn(sc, shift=UP * 0.05), rt=0.6)

        c.until("In real vectors")
        pairs = [("stock", "shares"), ("stock", "banana"), ("cat", "dog"), ("cat", "car")]
        rows = VGroup()
        for k, p in enumerate(pairs):
            y = 0.0 - k * 0.38 - (0.12 if k >= 2 else 0)
            s = L.SIM[p]
            grp = pairs[0:2] if k < 2 else pairs[2:4]
            hi = s == max(L.SIM[q] for q in grp)
            lab = Text(f"{p[0]} · {p[1]}", color=INK, font_size=18).move_to([-0.15, y, 0], aligned_edge=RIGHT)
            b = bar(s, 1.0, 1.35, TERRACOTTA if hi else RULE_C).move_to([0.0, y, 0], aligned_edge=LEFT)
            num = Text(f"{s:.3f}", color=INK, font_size=16, weight="BOLD").next_to(b, RIGHT, buff=0.06)
            rows.add(VGroup(lab, b, num))
        src = lines(["real vectors: GloVe (2014), a close", "follow-up · similarity 0–1"], 12, SEC, font=MONO)
        src.move_to([0, -1.8, 0])
        c.run(FadeIn(src), *[FadeIn(r[0]) for r in rows], rt=0.4)
        c.run(*[GrowFromEdge(r[1], LEFT) for r in rows[:2]], *[FadeIn(r[2]) for r in rows[:2]], rt=0.6)
        c.run(*[GrowFromEdge(r[1], LEFT) for r in rows[2:]], *[FadeIn(r[2]) for r in rows[2:]], rt=0.6)

        c.until("The catch")
        st = VGroup(stamp("one fixed list per word,", 20, 2), stamp("whatever the sentence", 20, 2)
                    ).arrange(DOWN, buff=0.06).move_to([-0.35, -2.68, 0])
        c.run(FadeIn(st, scale=1.15), rt=0.6)
        c.pad()


# ── B09 — era 4 ───────────────────────────────────────────────────────────────

class B09_Attention(Scene):
    def construct(self):
        c = Clock(self, "B09")
        t = title("the Transformer · 2017", ["Vaswani et al. · attention: 2014", "attention-only: 2017"])
        c.run(FadeIn(t, shift=DOWN * 0.1), rt=0.6)

        toks = [tok for tok, _ in L.ATT_WORDS]
        half = len(toks) // 2
        r1 = VGroup(*[Text(x, color=INK, font_size=20) for x in toks[:half]]).arrange(RIGHT, buff=0.14)
        r2 = VGroup(*[Text(x, color=INK, font_size=20) for x in toks[half:]]).arrange(RIGHT, buff=0.14)
        sent = VGroup(fit(r1), fit(r2)).arrange(DOWN, buff=0.18).move_to([0, 0.4, 0])
        words = list(r1) + list(r2)

        c.until("Older models read")
        box = RoundedRectangle(corner_radius=0.1, width=1.6, height=0.6, color=INK, stroke_width=3).move_to([0, 1.75, 0])
        mem = Text("one running memory", color=SEC, font_size=16).next_to(box, UP, buff=0.08)
        c.run(Create(box), FadeIn(mem), rt=0.5)
        feed = [Arrow(w.get_top(), box.get_bottom(), color=SEC, stroke_width=2, buff=0.06,
                      max_tip_length_to_length_ratio=0.06) for w in words]
        c.run(LaggedStart(*[AnimationGroup(FadeIn(w), GrowArrow(a)) for w, a in zip(words, feed)],
                          lag_ratio=0.35), rt=2.4)

        c.until("A Transformer sees")
        c.run(FadeOut(VGroup(box, mem, *feed, sent)), rt=0.4)
        i = toks.index("it")
        wmax = max(x for _, x in L.ATT_WORDS)
        head = Text("attention from “it” (real weights)", color=INK, font_size=18, weight="BOLD").move_to([0, 2.05, 0])
        col = VGroup()
        for k, (tok, x) in enumerate(L.ATT_WORDS):
            y = 1.7 - k * 0.235
            is_src = k == i
            lab = Text(tok, color=TERRACOTTA if is_src else INK, font_size=16,
                       weight="BOLD" if is_src else "NORMAL").move_to([-0.55, y, 0], aligned_edge=RIGHT)
            top = tok == L.TOP_WORD[0]
            b = bar(x, wmax, 1.6, TERRACOTTA if top else RULE_C, h=0.15).move_to([-0.4, y, 0], aligned_edge=LEFT)
            col.add(VGroup(lab, b))
        c.run(FadeIn(head), *[FadeIn(r[0]) for r in col], rt=0.6)

        c.until("For each word")
        c.run(*[GrowFromEdge(r[1], LEFT) for r in col], rt=1.2)

        c.until("That's attention")
        lab = lines(["score every word →", "rebuild as a weighted mix"], 20, INK, weight="BOLD", align=ORIGIN)
        lab.move_to([0, -1.95, 0])
        c.run(FadeIn(lab, shift=UP * 0.05), rt=0.5)

        c.until("In a real one")
        k = toks.index(L.TOP_WORD[0])
        ring = SurroundingRectangle(col[k], color=TERRACOTTA, stroke_width=3, buff=0.04, corner_radius=0.04)
        val = Text(f"{L.TOP_WORD[1]:.3f}", color=TERRACOTTA, font_size=16, weight="BOLD").next_to(col[k][1], RIGHT, buff=0.08)
        disc = lines(["BERT base (2018) · average of 12", "layers · not proof it understands"], 12, SEC, font=MONO)
        disc.move_to([-SAFE_X, -2.75, 0], aligned_edge=LEFT)
        c.run(Create(ring), FadeIn(val), FadeIn(disc), rt=0.6)
        c.pad()


# ── B10 — era 5 ───────────────────────────────────────────────────────────────

class B10_Scale(Scene):
    def construct(self):
        c = Clock(self, "B10")
        t = title("GPT-3 · 2020", ["Brown et al. · same task:", "predict the next word"])
        c.run(FadeIn(t, shift=DOWN * 0.1), rt=0.6)

        c.until("but with 175")
        big = Text(L.GPT3_PARAMS, color=TERRACOTTA, font_size=44, weight="BOLD").move_to([0, 2.0, 0])
        sub = Text("adjustable numbers", color=INK, font_size=22).next_to(big, DOWN, buff=0.06)
        c.run(FadeIn(big, scale=1.15), FadeIn(sub), rt=0.7)

        c.until("Error falls")
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 10, 1], x_length=3.0, y_length=1.5,
                  axis_config={"color": INK, "stroke_width": 3, "include_ticks": False,
                               "tip_length": 0.12}).move_to([0.2, 0.4, 0])
        curve = ax.plot(lambda x: 8.6 / (1 + 0.9 * x) ** 0.8 + 0.6, x_range=[0.05, 9.6],
                        color=TERRACOTTA, stroke_width=5)
        xl = Text("size, data, compute →", color=SEC, font_size=14).next_to(ax, DOWN, buff=0.06)
        yl = Text("error", color=SEC, font_size=14).next_to(ax, LEFT, buff=0.06).shift(UP * 0.45)
        kp = lines(["Kaplan et al. 2020 · a power law", "(shape only, no data points)"], 11, SEC, font=MONO, align=ORIGIN)
        fit(kp, 3.4).next_to(xl, DOWN, buff=0.06)
        c.run(Create(ax), FadeIn(xl), FadeIn(yl), rt=0.6)
        c.run(Create(curve), FadeIn(kp), rt=1.2)

        c.until("And it learned")
        g = VGroup(Text("a task + a few examples", color=INK, font_size=17, weight="BOLD"),
                   Text("+ the new case", color=INK, font_size=17, weight="BOLD"),
                   itext("“specified purely via text interaction”", 13, SEC),
                   itext("“without any gradient updates", 13, SEC),
                   itext("or fine-tuning”", 13, SEC)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        g.move_to([0, -1.8, 0])
        card = RoundedRectangle(corner_radius=0.1, width=g.width + 0.35, height=g.height + 0.25, color=INK,
                                stroke_width=2, fill_color=WHITE, fill_opacity=1).move_to(g)
        c.run(FadeIn(card), FadeIn(g, shift=UP * 0.05), rt=0.7)

        c.until("But its knowledge")
        st = stamp("knowledge frozen at training", 18, 3).move_to([-0.25, -2.88, 0])
        c.run(FadeIn(st, scale=1.2), rt=0.5)
        c.pad()


# ── B11 — SUMMARY ─────────────────────────────────────────────────────────────

class B11_TheChain(Scene):
    def construct(self):
        c = Clock(self, "B11")
        t = title("RAG · 2020", ["Lewis et al. · look things up", "when the question arrives"])
        c.run(FadeIn(t, shift=DOWN * 0.1), rt=0.6)

        c.until("In my last video")
        r1 = VGroup(Text("no page:", color=SEC, font_size=16, font=MONO),
                    Text("López Obrador", color=INK, font_size=22, weight="BOLD"),
                    Text("✗", color=TERRACOTTA, font_size=22, weight="BOLD")).arrange(RIGHT, buff=0.15)
        r2 = VGroup(Text("one page:", color=SEC, font_size=16, font=MONO),
                    Text(L.PREV_PAGE.rstrip("."), color=TERRACOTTA, font_size=22, weight="BOLD"),
                    Text("✓", color=TERRACOTTA, font_size=22, weight="BOLD")).arrange(RIGHT, buff=0.15)
        rr = VGroup(fit(r1), fit(r2)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([0, 2.0, 0])
        note = lines(["same model · last reel's", "real outputs"], 12, SEC, font=MONO, align=ORIGIN).next_to(rr, DOWN, buff=0.1)
        c.run(FadeIn(r1, shift=UP * 0.05), rt=0.5)
        c.run(FadeIn(r2, shift=UP * 0.05), FadeIn(note), rt=0.5)

        c.until("Rules counts vectors")
        YS = [0.75 - k * 0.56 for k in range(6)]
        boxes = VGroup()
        for y, (yr, mech) in zip(YS, L.ERAS):
            r = RoundedRectangle(corner_radius=0.08, width=2.5, height=0.4, color=INK, stroke_width=2).move_to([0, y, 0])
            g = VGroup(Text(mech, color=INK, font_size=18, weight="BOLD"),
                       Text(yr, color=SEC, font_size=14, font=MONO)).arrange(RIGHT, buff=0.15).move_to(r)
            boxes.add(VGroup(r, g))
        arrows = VGroup(*[Arrow(boxes[i].get_bottom(), boxes[i + 1].get_top(), buff=0.02, color=TERRACOTTA,
                                stroke_width=4, max_tip_length_to_length_ratio=0.5) for i in range(5)])
        c.run(LaggedStart(*[FadeIn(b, shift=UP * 0.05) for b in boxes], lag_ratio=0.2), rt=1.6)
        c.run(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), rt=1.0)
        cap = VGroup(itext("each step fixed what the", 18, SEC), itext("last one couldn't do", 18, SEC)
                     ).arrange(DOWN, buff=0.04, aligned_edge=LEFT).move_to([-SAFE_X, -2.75, 0], aligned_edge=LEFT)
        c.run(FadeIn(cap), rt=0.5)
        c.pad()
