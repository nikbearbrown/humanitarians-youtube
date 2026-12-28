"""scenes.py — portrait (9:16) Manim scenes for what-makes-an-ai-agent-different-from-a-chatbot/short.
Full-length short (no beats cut): all 6 Manim beats re-laid-out for portrait. The frame is
narrow in x (frame_width=4.5, safe ±1.95) and unchanged in y (frame_height=8.0, safe ±3.4),
so every layout is restacked vertically: side-by-side panels stack, long lines wrap.

DATA + TIMING come from the landscape ../scenes.py (imported, not copied): the same answers, tool
calls, tool results and tallies read from ../py/*.out at render time (with its asserts), the same
quotes, the same measured audio durations and narration-cue placement. Scene classes must be
declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
"""
from manim import *
from pathlib import Path
import importlib.util
import numpy as np

# `manim -r 2160,3840` does NOT reset the coordinate frame to portrait — without
# these two lines every scene below renders in the 16:9 default space.
config.frame_width = 4.5
config.frame_height = 8.0

# Import the landscape module for data/timing. run.sh's Gate A/W pre-flights run an
# ISOLATED COPY of this file in a temp dir, so fall back to the reel's real location.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-12-14-what-makes-an-ai-agent-different-from-a-chatbot")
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


CREAM, INK, TERRACOTTA, SEC, RULE_C, MONO = L.CREAM, L.INK, L.TERRACOTTA, L.SEC, L.RULE_C, L.MONO
PALE_TXT = L.PALE_TXT
SAFE_X = 1.9     # layout edge: 0.05 inside the ±1.95 portrait safe area (Gate B is strict at the edge)
usd = L.usd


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
    if _REAL_MANIM and m.width > w:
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


def mono(s, size, color=INK, weight="NORMAL"):
    return Text(s, color=color, font_size=size, font=MONO, weight=weight)


def receipt(fname, label, y=3.05):
    f = Text(fname, font=MONO, color=SEC, font_size=13)
    ch = Text(label, font=MONO, color=TERRACOTTA, font_size=11, weight="BOLD")
    box = SurroundingRectangle(ch, color=TERRACOTTA, stroke_width=2, buff=0.06, corner_radius=0.04)
    return fit(VGroup(f, VGroup(box, ch)).arrange(DOWN, buff=0.08).move_to([0, y, 0]))


def chip(s, size=11):
    t = Text(s, font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=2, buff=0.05, corner_radius=0.04)
    return fit(VGroup(b, t))


def quote(q, src, n=30, size=14):
    """A verbatim source line (wrapped) with its source chip underneath."""
    return VGroup(VGroup(*[IText(s, size, color=INK) for s in wrap(q, n)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                  chip(src, size - 3)).arrange(DOWN, buff=0.07, aligned_edge=LEFT)


def stamp(word, size=22, angle=4, color=TERRACOTTA):
    t = Text(word, color=color, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=color, stroke_width=4, buff=0.08, corner_radius=0.05)
    return fit(VGroup(b, t).rotate(angle * DEGREES))


def card(m, color=RULE_C, pad=0.14):
    fr = RoundedRectangle(width=m.width + 2 * pad, height=m.height + 2 * pad, corner_radius=0.07,
                          stroke_color=color, stroke_width=2.5).move_to(m)
    return VGroup(fr, m)


def place(m, y, x=None):
    """Centre m at height y; left-align to the safe edge unless x is given."""
    fit(m)
    m.move_to([0, y, 0])
    if x is None:
        m.align_to([-SAFE_X, 0, 0], LEFT)
    else:
        m.move_to([x, y, 0])
    return m


def mark(ok, size=22):
    return Text("✓" if ok else "✗", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD")


def badge(n, ok=True, size=40):
    return VGroup(Text(f"{n} of 10", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD"),
                  Text("runs right", color=SEC, font_size=16, weight="BOLD")).arrange(RIGHT, buff=0.16)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_SameModel(Scene):
    def construct(self):
        c = Clock(self, "B01")
        spots = [(-1.0, 2.7, -6), (1.0, 2.1, 4), (-1.1, 1.3, 3), (1.1, -1.2, -5), (-1.0, -1.9, -3),
                 (0.9, -2.6, 5)]
        words = ["AI agent", "agentic", "agents", "agent mode", "agentic AI", "your new agent"]
        tags = VGroup(*[stamp(w, 22, a).move_to([x, y, 0]) for w, (x, y, a) in zip(words, spots)])
        c.run(LaggedStart(*[FadeIn(t, scale=1.25) for t in tags], lag_ratio=0.2), rt=2.2)
        ask = lines(["a new, smarter", "kind of AI?"], 34, INK, weight="BOLD", align=ORIGIN).move_to([0, 0.15, 0])
        bg = BackgroundRectangle(ask, color=CREAM, fill_opacity=0.96, buff=0.2)
        c.until("It sounds like")
        c.run(tags.animate.set_opacity(0.18), FadeIn(bg), FadeIn(ask), rt=0.7)
        test = stamp("let's test it", 22, -4, INK).next_to(ask, DOWN, buff=0.3)
        c.until("Let's test that")
        c.run(FadeIn(test, scale=1.1), rt=0.4)

        c.until("If I save")
        c.run(FadeOut(tags), FadeOut(bg), FadeOut(ask), FadeOut(test), rt=0.4)
        head = Text("the question", color=SEC, font_size=16, weight="BOLD")
        q = lines(wrap(f"“{L.QUESTION}”", 22), 24, INK, weight="BOLD", buff=0.05)
        top = VGroup(head, q).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        place(top, 2.15)
        self.add(head)
        c.run(*[AddTextLetterByLetter(l) for l in q], rt=2.2)
        eq = mono("23.75 × 47 =", 30, INK, "BOLD")
        val = Text(usd(L.TRUTH), color=INK, font_size=60, weight="BOLD")
        calc = VGroup(eq, val).arrange(DOWN, buff=0.25).move_to([0, -0.55, 0])
        lab = chip("a calculator (Python):", 12)
        lab2 = chip("23.75 * 47 = 1116.25", 12)
        labs = VGroup(lab, lab2).arrange(DOWN, buff=0.06).next_to(calc, DOWN, buff=0.35)
        c.until("A calculator says")
        c.run(FadeIn(eq), rt=0.5)
        c.run(FadeIn(val, shift=UP * 0.1), FadeIn(labs), rt=0.6)
        ul = Line(val.get_corner(DL) + DOWN * 0.06, val.get_corner(DR) + DOWN * 0.06, color=INK, stroke_width=4)
        c.run(Create(ul), rt=0.4)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

class B04_ChatbotGuesses(Scene):
    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("py/chatbot.out", "SAME MODEL · NO TOOLS"))
        meth = VGroup(Text("the method", color=SEC, font_size=15, weight="BOLD"),
                      VGroup(lines(wrap(f"“{L.CHAT_METHOD}”", 28), 17, INK, slant="ITALIC", buff=0.03),
                             mark(True, 22)).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
                      ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        place(meth, 2.35)
        c.run(FadeIn(meth), rt=0.6)
        eq = mono("$23.75 x 47 =", 22, INK, "BOLD")
        wrong = VGroup(Text(usd(L.CHAT_ANS), color=TERRACOTTA, font_size=52, weight="BOLD"), mark(False, 40)
                       ).arrange(RIGHT, buff=0.2)
        ans = VGroup(eq, wrong).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        place(ans, 1.15)
        c.until("Then it writes")
        c.run(FadeIn(ans, shift=UP * 0.1), rt=0.6)
        truth = VGroup(Text("true answer", color=SEC, font_size=16, weight="BOLD"),
                       Text(usd(L.TRUTH), color=INK, font_size=34, weight="BOLD")).arrange(RIGHT, buff=0.2)
        place(truth, 0.15)
        off = stamp(f"{usd(L.CHAT_ANS - L.TRUTH)} off", 24, -5).move_to([0.9, -0.65, 0])
        c.until("Two dollars off")
        c.run(FadeIn(truth), FadeIn(off, scale=1.1), rt=0.6)

        lo, hi = 1112.0, 1124.0
        x0, x1, y = -1.6, 1.6, -2.45
        X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
        axis = Line([x0, y, 0], [x1, y, 0], color=SEC, stroke_width=2.5)
        ticks = VGroup(*[VGroup(Line([X(v), y - 0.06, 0], [X(v), y + 0.06, 0], color=SEC, stroke_width=2),
                                mono(f"{v:.0f}", 11, SEC).move_to([X(v), y - 0.22, 0])) for v in range(1112, 1125, 4)])
        tline = DashedLine([X(L.TRUTH), y - 0.04, 0], [X(L.TRUTH), y + 1.0, 0], color=INK, stroke_width=3)
        tlab = Text(f"truth {usd(L.TRUTH)}", color=INK, font_size=13, weight="BOLD").next_to(tline.get_top(), RIGHT, buff=0.08)
        counts, dots = {}, VGroup()
        for v in L.SCATTER:
            k = counts.get(v, 0); counts[v] = k + 1
            dots.add(Dot([X(v), y + 0.14 + 0.19 * k, 0], radius=0.07, color=TERRACOTTA))
        lab = Text("the chatbot's answer, 10 runs", color=TERRACOTTA, font_size=14, weight="BOLD")
        place(lab, y + 1.35)
        bdg = badge(L.T1[0], ok=False, size=36)
        place(bdg, -0.65)
        c.until("Ten runs")
        c.run(FadeOut(off), Create(axis), FadeIn(ticks), Create(tline), FadeIn(tlab), FadeIn(lab), rt=0.6)
        c.run(LaggedStart(*[FadeIn(d, shift=DOWN * 0.2) for d in dots], lag_ratio=0.15), rt=1.4)
        c.run(FadeIn(bdg), rt=0.4)
        verdict = stamp("writing digits, not calculating", 19, 2)
        fit(verdict, 3.75)
        place(verdict, 2.42)
        nocheck = Text("no way to check", color=INK, font_size=20, weight="BOLD")
        nocheck.move_to([0, 1.98, 0]).align_to([SAFE_X, 0, 0], RIGHT)
        c.until("It isn't calculating")
        c.run(FadeOut(meth), FadeIn(verdict, scale=1.1), rt=0.5)
        c.until("with no way to check")
        c.run(FadeIn(nocheck), rt=0.4)
        c.pad()


# ── B07 — OUTPUT, cycle 2 ─────────────────────────────────────────────────────

class B07_AgentTrace(Scene):
    def construct(self):
        c = Clock(self, "B07")
        self.add(receipt("py/agent.out", "SAME MODEL · IN A LOOP"))

        def step(tag, who, body, frame=RULE_C):
            t = VGroup(mono(tag, 14, SEC, "BOLD"), Text(who, color=SEC, font_size=14, weight="BOLD")).arrange(RIGHT, buff=0.15)
            return card(VGroup(t, body).arrange(DOWN, buff=0.1, aligned_edge=LEFT), frame)

        s1 = place(step("[step 1]", "the model writes a request",
                        VGroup(mono("calculator(", 24, TERRACOTTA, "BOLD"),
                               mono(f'  "{L.A_CALL}")', 24, TERRACOTTA, "BOLD")).arrange(DOWN, buff=0.04, aligned_edge=LEFT),
                        TERRACOTTA), 2.05)
        c.until("instead of answering")
        c.run(FadeIn(s1, shift=DOWN * 0.15), rt=0.6)
        s2 = place(step("[step 1]", "our code runs it → result", mono(L.A_RES, 34, INK, "BOLD")), 0.45)
        c.until("Our code runs it")
        c.run(FadeIn(s2, shift=DOWN * 0.15), rt=0.6)
        words = L.A_ANS.split(" if ")
        body = VGroup(lines(wrap(words[0], 22), 19, INK, weight="BOLD", buff=0.03),
                      lines(wrap("if " + words[1], 30), 14, SEC, buff=0.02)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        s3 = place(step("[step 2]", "the model answers", VGroup(body, mark(True, 30)).arrange(RIGHT, buff=0.2)), -1.2)
        c.until("Step two")
        c.run(FadeIn(s3, shift=DOWN * 0.15), rt=0.6)
        bdg = place(badge(L.T1[1], size=40), -2.6, x=0)
        c.until("Ten runs out")
        c.run(FadeIn(bdg, scale=1.1), rt=0.5)
        c.pad()


# ── B08 — THE LOOP ────────────────────────────────────────────────────────────

class B08_WhoDoesWhat(Scene):
    def construct(self):
        c = Clock(self, "B08")

        def box(title, sub, y, color=INK):
            g = VGroup(Text(title, color=color, font_size=26, weight="BOLD"),
                       Text(sub, color=SEC, font_size=14, weight="BOLD")).arrange(DOWN, buff=0.06)
            fr = RoundedRectangle(width=2.7, height=0.95, corner_radius=0.1, stroke_color=color, stroke_width=3)
            return VGroup(fr, g.move_to(fr)).move_to([-0.55, y, 0])

        model = box("the model", "only writes text", 2.75)
        code = box("our code", "runs real programs", 0.4)
        calc = box("calculator", "a real tool", -1.25, SEC)
        c.run(FadeIn(model), rt=0.5)
        c.until("The model never touches")
        c.run(FadeIn(code), FadeIn(calc), rt=0.5)
        nope = stamp("never touches it", 16, -4).next_to(calc, DOWN, buff=0.12)
        c.run(FadeIn(nope, scale=1.1), rt=0.4)
        req = VGroup(Text("it writes a request", color=SEC, font_size=14, weight="BOLD"),
                     mono("calculator(", 19, TERRACOTTA, "BOLD"),
                     mono(f'"{L.A_CALL}")', 19, TERRACOTTA, "BOLD")).arrange(DOWN, buff=0.03)
        ax = -1.55
        a1 = Arrow([ax, model.get_bottom()[1], 0], [ax, code.get_top()[1], 0], color=TERRACOTTA, stroke_width=4, buff=0.06)
        req.move_to([0.05, (model.get_bottom()[1] + code.get_top()[1]) / 2, 0])
        req_bg = BackgroundRectangle(req, color=CREAM, fill_opacity=1, buff=0.04)
        a2 = Arrow(code.get_bottom(), calc.get_top(), color=INK, stroke_width=4, buff=0.06)
        res = mono(L.A_RES, 18, INK, "BOLD").move_to([1.38, -1.25, 0])
        up = Arrow([1.38, -1.0, 0], [1.38, 2.75, 0], color=INK, stroke_width=4, buff=0.0)
        lab = lines(["the real result goes back", "into the conversation"], 15, INK, weight="BOLD", align=ORIGIN)
        place(lab, -2.55, x=0)
        c.until("It only writes")
        c.run(GrowArrow(a1), FadeIn(req_bg), FadeIn(req), rt=0.6)
        c.until("our code does")
        c.run(GrowArrow(a2), rt=0.4)
        c.run(FadeIn(res, shift=RIGHT * 0.1), rt=0.4)
        c.run(GrowArrow(up), FadeIn(lab), rt=0.6)

        c.until("Researchers described")
        c.run(*[FadeOut(m) for m in (model, code, calc, nope, req_bg, req, a1, a2, res, up, lab)], rt=0.4)
        cx, cy, r = 0.0, 1.75, 1.05
        names = ["think", "act", "see the result", "decide again"]
        ang = [90, 0, -90, 180]
        pos = [[cx, cy + r, 0], [cx + 1.25, cy, 0], [cx, cy - r, 0], [cx - 1.15, cy, 0]]
        nodes = VGroup(*[Text(n, color=INK if i != 1 else TERRACOTTA, font_size=22, weight="BOLD").move_to(p)
                         for i, (n, p) in enumerate(zip(names, pos))])
        arcs = VGroup(*[ArcBetweenPoints([cx + r * 0.75 * np.cos((a - 25) * DEGREES), cy + r * 0.75 * np.sin((a - 25) * DEGREES), 0],
                                         [cx + r * 0.75 * np.cos((a - 65) * DEGREES), cy + r * 0.75 * np.sin((a - 65) * DEGREES), 0],
                                         angle=-TAU / 10, color=SEC, stroke_width=3).add_tip(tip_length=0.12)
                        for a in ang])
        c.run(FadeIn(nodes[0]), rt=0.3)
        for k in range(4):
            if k < 3:
                c.run(Create(arcs[k]), FadeIn(nodes[k + 1]), rt=0.45)
            else:
                c.run(Create(arcs[k]), rt=0.45)
        q1 = VGroup(Text("the research that named the loop", color=SEC, font_size=14, weight="BOLD"),
                    quote(L.REACT_Q, L.REACT_SRC, 28, 17)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        place(q1, -0.35)
        c.run(FadeIn(q1), rt=0.5)
        q2 = VGroup(Text("one widely used definition", color=SEC, font_size=14, weight="BOLD"),
                    quote(L.DEF_Q, L.DEF_SRC, 26, 18)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        place(q2, -1.95)
        c.until("One widely used")
        c.run(FadeIn(q2), rt=0.6)
        c.pad()


# ── B09 — THE LIMIT ───────────────────────────────────────────────────────────

class B09_TheLimit(Scene):
    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("py/strict.out · twostep.out · rel_q2.out", "REAL FAILURES"))
        magic = stamp("not magic", 34, 4).move_to([0, 1.6, 0])
        c.run(FadeIn(magic, scale=1.1), rt=0.4)

        def fail(title, call, res, ans_line, res_ok):
            t = lines(wrap(title, 30), 15, SEC, weight="BOLD", buff=0.02)
            r = VGroup(mono("TOOL RESULT:", 13, SEC, "BOLD"), mono(res, 16, INK if res_ok else TERRACOTTA, "BOLD"))
            if res_ok:
                r.add(mark(True, 16))
            r.arrange(RIGHT, buff=0.1)
            return card(VGroup(t, mono(f'calculator("{call}")', 13, SEC), r, ans_line).arrange(DOWN, buff=0.07, aligned_edge=LEFT))

        a1 = VGroup(mono("ANSWER:", 13, SEC, "BOLD"), Text(usd(L.S_FINAL), color=TERRACOTTA, font_size=24, weight="BOLD"),
                    mark(False, 20)).arrange(RIGHT, buff=0.1)
        f1 = place(fail("my first calculator: it choked on the “$”", L.S_CALL, L.S_RES.split(" (")[0], a1, False), 2.15)
        g1 = Text("→ back to guessing", color=TERRACOTTA, font_size=16, weight="BOLD")
        c.until("My first calculator")
        c.run(FadeOut(magic), FadeIn(f1, shift=DOWN * 0.15), rt=0.6)
        g1.next_to(f1, DOWN, buff=0.08).align_to(f1, RIGHT)
        c.until("went back to guessing")
        c.run(FadeIn(g1), rt=0.4)

        a2 = VGroup(mono("ANSWER:", 13, SEC, "BOLD"),
                    VGroup(mono(L.W_REDO, 12, SEC),
                           VGroup(Text("…  " + usd(L.W_FINAL), color=TERRACOTTA, font_size=24, weight="BOLD"),
                                  mark(False, 20)).arrange(RIGHT, buff=0.1)).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
                    ).arrange(RIGHT, buff=0.1, aligned_edge=UP)
        f2 = place(fail(f"add a bike, {usd(L.BIKE)} (true answer {usd(L.TRUTH2)})", L.W_CALL, L.W_RES, a2, True), 0.15)
        c.until("Add a bike")
        c.run(FadeIn(f2, shift=DOWN * 0.15), rt=0.6)
        ign = stamp("ignored it", 18, -3)
        ign.next_to(f2, DOWN, buff=0.1).align_to(f2, RIGHT)
        c.until("the model ignored it")
        c.run(FadeIn(ign, scale=1.1), rt=0.4)

        bdg = VGroup(badge(L.T2[1], ok=False, size=38), chip(L.PARAMS, 11),
                     Text("parameters = the numbers a model learned in training", color=SEC, font_size=11)
                     ).arrange(DOWN, buff=0.08)
        place(bdg, -1.72, x=0)
        c.until("This small")
        c.run(FadeIn(bdg), rt=0.6)
        close = VGroup(Text("real results in → it still has to use them", color=INK, font_size=16, weight="BOLD"),
                       quote(L.ERR_Q, L.DEF_SRC, 40, 13)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        place(close, -2.7)
        c.until("The loop hands")
        c.run(FadeIn(close), rt=0.6)
        c.pad()


# ── B10 — SUMMARY ─────────────────────────────────────────────────────────────

class B10_Summary(Scene):
    def construct(self):
        c = Clock(self, "B10")

        def block(title, items, color):
            t = Text(title, color=color, font_size=40, weight="BOLD")
            u = Line(t.get_corner(DL) + DOWN * 0.07, t.get_corner(DR) + DOWN * 0.07, color=color, stroke_width=3)
            ls = [Text(s, color=INK, font_size=24) for s in items]
            return VGroup(VGroup(t, u), *ls).arrange(DOWN, buff=0.14, aligned_edge=LEFT)

        a = place(block("chatbot", ["one reply", "from training only", "can't check"], INK), 2.35)
        b = place(block("agent", ["the same model", "+ real tools", "+ a loop that feeds", "real results back"], TERRACOTTA), -0.15)
        b[4].shift(RIGHT * 0.26)
        c.until("a chatbot answers")
        c.run(FadeIn(a), rt=0.6)
        c.until("An agent is")
        c.run(FadeIn(b[0]), FadeIn(b[1]), rt=0.6)
        c.until("given real tools")
        c.run(FadeIn(b[2]), rt=0.4)
        c.until("in a loop")
        c.run(FadeIn(b[3:]), rt=0.5)
        nb = Text("not a smarter brain", color=INK, font_size=24, weight="BOLD")
        wc = Text("→ a way to check", color=TERRACOTTA, font_size=34, weight="BOLD")
        bottom = VGroup(nb, wc).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        place(bottom, -2.45)
        c.until("Not a smarter")
        c.run(FadeIn(nb), rt=0.4)
        c.run(nb.animate.set_color(PALE_TXT), rt=0.4)
        c.until("A way to check")
        c.run(FadeIn(wc, shift=LEFT * 0.15), rt=0.5)
        c.pad()
