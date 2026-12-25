"""scenes.py — Manim scenes for what-makes-an-ai-agent-different-from-a-chatbot (cli-explainer).
6 Manim beats (B01, B04, B07, B08, B09, B10); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks what the
model WROTE that was wrong (and the agent's request crossing to our code).
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every answer, tool call, tool result and tally on screen is read at render time from the
real outputs in `py/*.out` (llama3.2 via Ollama; see FACTCHECK.md). The true answers are computed here
from the question's own numbers. Quotes are constants below, each traced in FACTCHECK.md (S1, S2, S4).

Every scene carries the "Supriya" corner handle (PM requirement 4 / LOGO LAW).

TIMING: DUR is read from beat_sheet.json — `actual_duration_s` once audio exists,
`estimated_duration_s` before. Narration cues are placed by the cue phrase's word
position in that beat's narration_text, scaled to DUR, so regenerated audio
re-times the scenes without hand edits. Never hand-trim an mp4.
"""
from manim import *
from pathlib import Path
import json
import numpy as np
import re

# run.sh's Gate A/W pre-flights execute an ISOLATED COPY of scenes.py in a temp dir,
# so fall back to the reel's real location for those.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-12-14-what-makes-an-ai-agent-different-from-a-chatbot")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
PALE_TXT = "#857D70"   # dimmed text, still >3:1 on cream
MONO = "PT Mono"

# ── data: the real outputs ────────────────────────────────────────────────────


def out_text(rel):
    return (HERE / rel).read_text().strip()


def money(s):
    return float(s.replace(",", ""))


QUESTION = "If I save $23.75 every week for 47 weeks, how much will I have saved?"
WEEKLY, WEEKS, BIKE = 23.75, 47, 389.99
TRUTH = round(WEEKLY * WEEKS, 2)               # 1116.25
TRUTH2 = round(WEEKLY * WEEKS - BIKE, 2)       # 726.26

# chatbot.out — one call, no tools
_cb = out_text("py/chatbot.out")
CHAT_METHOD = re.search(r"(multiply the weekly savings by the number of weeks)", _cb).group(1)
CHAT_LINE = re.search(r"^(\$23\.75 \(weekly savings\) x 47 \(number of weeks\) = \$([\d.,]+))$", _cb, re.M)
CHAT_ANS = money(CHAT_LINE.group(2))
assert CHAT_ANS == 1118.25 and TRUTH == 1116.25

# scatter.out — the chatbot's final figure on 10 default-sampling runs
SCATTER = [money(m) for m in re.findall(r"seed \d: \$([\d.,]+)", out_text("py/scatter.out"))]
assert len(SCATTER) == 10 and TRUTH not in SCATTER


def tally(rel):
    m = re.search(r"chatbot right (\d+)/10 \| agent right (\d+)/10 \| agent called the tool (\d+)/10", out_text(rel))
    return tuple(int(g) for g in m.groups())


T1, T2 = tally("py/rel_q1.out"), tally("py/rel_q2.out")
assert T1 == (0, 10, 10) and T2 == (0, 2, 10)


def trace(rel):
    """[step N] LABEL: text — returns (call expression, result, answer text)."""
    s = out_text(rel)
    call = re.search(r'TOOL CALL: calculator\(\{"expression": "(.+?)"\}\)', s).group(1)
    res = re.search(r"TOOL RESULT: (.+)", s).group(1)
    ans = re.search(r"ANSWER: (.+)", s, re.S).group(1)
    return call, res, ans


A_CALL, A_RES, A_ANS = trace("py/agent.out")
A_FINAL = money(re.findall(r"\$([\d,]+\.\d\d)", A_ANS)[0])
assert A_CALL == "$23.75 * 47" and float(A_RES) == TRUTH and A_FINAL == TRUTH

S_CALL, S_RES, S_ANS = trace("py/strict.out")
S_FINAL = money(re.findall(r"\$([\d,]+\.\d\d)", S_ANS)[-1])
assert S_RES.startswith("Error: invalid syntax") and S_FINAL == CHAT_ANS

W_CALL, W_RES, W_ANS = trace("py/twostep.out")
W_FINAL = money(re.findall(r"\$([\d,]+\.\d\d)", W_ANS)[-1])
W_REDO = re.search(r"(\$23\.75 x 47 = \$1118\.25)", W_ANS).group(1)
assert float(W_RES) == TRUTH2 and W_FINAL == 728.26

# quotes (FACTCHECK.md S1, S2, S4)
REACT_Q = "“multiple thought-action-observation steps”"
REACT_SRC = "ReAct · Yao et al. 2022"
DEF_Q = "“LLMs using tools based on environmental feedback in a loop”"
DEF_SRC = "Anthropic · Building effective agents"
ERR_Q = "“the potential for compounding errors”"
PARAMS = "llama3.2 · 3.2B parameters"

# ── timing: from the beat sheet ───────────────────────────────────────────────

BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}


def dur(bid):
    b = BEATS[bid]
    return float(b.get("actual_duration_s") or b["estimated_duration_s"])


def _w(s):
    return s.strip(".,:;?!\"'").lower()


def cue(bid, phrase):
    """Seconds into the beat where `phrase` starts, by word position in the narration."""
    words = BEATS[bid]["narration_text"].split()
    target = phrase.split()
    for i in range(len(words) - len(target) + 1):
        if [_w(w) for w in words[i:i + len(target)]] == [_w(t) for t in target]:
            return dur(bid) * i / len(words)
    raise ValueError(f"{bid}: cue phrase not in narration: {phrase!r}")


class Clock:
    """A beat's running clock. Scenes stay plain `(Scene)` subclasses — run.sh finds them
    by regex on the class line — and each opens with `c = Clock(self, "B0X")`."""

    def __init__(self, scene, bid):
        self.s, self.bid, self.t = scene, bid, 0.0
        self.DUR = dur(bid)
        scene.camera.background_color = CREAM
        handle(scene)

    def run(self, *anims, rt=0.6):
        self.s.play(*anims, run_time=rt); self.t += rt

    def until(self, phrase):
        at = cue(self.bid, phrase)
        if at > self.t:
            self.s.wait(at - self.t); self.t = at

    def pad(self):
        self.s.wait(max(0.4, self.DUR - self.t - 0.2))


def handle(scene):
    """Visible author handle, lower-right inside the safe area, on from frame 0."""
    h = Text("Supriya", color=SEC, font_size=26, weight="BOLD").set_opacity(0.8)
    h.to_corner(DR, buff=0.9)
    scene.add(h)
    return h


# ── shared visuals ────────────────────────────────────────────────────────────

_REAL_MANIM = getattr(Text, "__module__", "").startswith("manim.mobject")


def stext(s, size, color=SEC, **kw):
    """Small upright Text built at 3× and scaled down (Pango mis-spaces small Text at 4K).
    Gate A's stand-in Manim has a no-op scale(), so it gets the true size directly."""
    if not _REAL_MANIM:
        return Text(s, color=color, font_size=size, **kw)
    return Text(s, color=color, font_size=size * 3, **kw).scale(1 / 3)


def itext(s, size, color=SEC):
    """Italic Text built at 3× and scaled down (same Pango issue, italics worst)."""
    if not _REAL_MANIM:
        return Text(s, color=color, font_size=size, slant="ITALIC")
    return Text(s, color=color, font_size=size * 3, slant="ITALIC").scale(1 / 3)


def mono(s, size, color=INK, weight="NORMAL"):
    return stext(s, size, color, font=MONO, weight=weight)


def fit(m, maxw):
    if _REAL_MANIM and m.width > maxw:
        m.scale_to_fit_width(maxw)
    return m


def stamp(word, size=36, angle=5, color=TERRACOTTA):
    t = Text(word, color=color, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=color, stroke_width=5, buff=0.13, corner_radius=0.08)
    return VGroup(b, t).rotate(angle * DEGREES)


def chip(s, size=20):
    t = stext(s, size, TERRACOTTA, font=MONO, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=3, buff=0.1, corner_radius=0.06)
    return VGroup(b, t)


def quote(q, src, size=20):
    """A verbatim source line with its source chip underneath."""
    return VGroup(itext(q, size, INK), chip(src, size - 2)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)


def receipt(fname, label):
    f = stext(fname, 24, SEC, font=MONO)
    return VGroup(f, chip(label)).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.9)


def card(m, color=RULE_C, pad=0.28):
    fr = RoundedRectangle(width=m.width + 2 * pad, height=m.height + 2 * pad, corner_radius=0.1,
                          stroke_color=color, stroke_width=3).move_to(m)
    return VGroup(fr, m)


LX = -6.0   # left text edge


def left(m, y, x=LX):
    """Place m with its left edge at x and its centre at height y."""
    return m.move_to([0, y, 0]).align_to([x, 0, 0], LEFT)


def mark(ok, size=34):
    return Text("✓" if ok else "✗", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD")


def usd(x):
    return f"${x:,.2f}"


def tally_badge(n, of=10, ok=True, size=60):
    big = Text(f"{n} of {of}", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD")
    small = stext("runs right", 26, SEC, weight="BOLD")
    return VGroup(big, small).arrange(DOWN, buff=0.12)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_SameModel(Scene):
    """PROBLEM — 'agent' is everywhere: a new kind of AI? Test it on one question with a known answer."""

    def construct(self):
        c = Clock(self, "B01")
        spots = [(-4.6, 1.9, -6), (-0.6, 2.5, 4), (3.6, 1.7, -3), (-3.4, -1.3, 3), (2.4, -2.6, -5),
                 (4.6, -1.1, 6), (-4.6, -2.6, -4), (-0.4, -1.9, 2)]
        words = ["AI agent", "agents", "agentic", "your new agent", "agent", "agentic AI", "agent mode", "agents"]
        tags = VGroup(*[stamp(w, 34 if i % 3 else 42, a).move_to([x, y, 0])
                        for i, (w, (x, y, a)) in enumerate(zip(words, spots))])
        c.run(LaggedStart(*[FadeIn(t, scale=1.25) for t in tags], lag_ratio=0.18), rt=2.4)
        ask = Text("a new, smarter kind of AI?", color=INK, font_size=56, weight="BOLD")
        bg = BackgroundRectangle(ask, color=CREAM, fill_opacity=0.96, buff=0.3)
        c.until("It sounds like")
        c.run(tags.animate.set_opacity(0.18), FadeIn(bg), FadeIn(ask), rt=0.7)
        test = stamp("let's test it", 30, -4, INK).next_to(ask, DOWN, buff=0.45)
        c.until("Let's test that")
        c.run(FadeIn(test, scale=1.1), rt=0.4)

        c.until("If I save")
        c.run(FadeOut(tags), FadeOut(bg), FadeOut(ask), FadeOut(test), rt=0.4)
        head = left(stext("the question", 26, SEC, weight="BOLD"), 2.4)
        q = left(fit(Text(f"“{QUESTION}”", color=INK, font_size=38, weight="BOLD"), 12.2), 1.7)
        self.add(head)
        c.run(AddTextLetterByLetter(q), rt=2.2)
        calc = VGroup(mono("23.75 × 47  =", 64, INK, "BOLD"),
                      Text(usd(TRUTH), color=INK, font_size=96, weight="BOLD")).arrange(RIGHT, buff=0.5)
        calc.move_to([0, -0.6, 0])
        lab = chip("a calculator (Python): 23.75 * 47 = 1116.25", 20).next_to(calc, DOWN, buff=0.5)
        c.until("A calculator says")
        c.run(FadeIn(calc[0]), rt=0.5)
        c.run(FadeIn(calc[1], shift=UP * 0.15), FadeIn(lab), rt=0.6)
        ul = Line(calc[1].get_corner(DL) + DOWN * 0.08, calc[1].get_corner(DR) + DOWN * 0.08, color=INK, stroke_width=5)
        c.run(Create(ul), rt=0.4)
        c.pad()


# ── B04 — OUTPUT, cycle 1: the chatbot guesses ────────────────────────────────

class B04_ChatbotGuesses(Scene):
    """OUTPUT, cycle 1 — right method, wrong digits; ten runs, ten wrong answers around the truth."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("py/chatbot.out", "SAME MODEL · NO TOOLS"))
        meth = left(VGroup(stext("the method", 24, SEC, weight="BOLD"),
                           VGroup(itext(f"“{CHAT_METHOD}”", 30, INK), mark(True, 34)).arrange(RIGHT, buff=0.35)
                           ).arrange(DOWN, buff=0.12, aligned_edge=LEFT), 2.05)
        c.run(FadeIn(meth), rt=0.6)
        ans = VGroup(mono("$23.75 x 47 =", 40, INK, "BOLD"),
                     Text(usd(CHAT_ANS), color=TERRACOTTA, font_size=68, weight="BOLD"),
                     mark(False, 56)).arrange(RIGHT, buff=0.35)
        left(ans, 0.65)
        c.until("Then it writes")
        c.run(FadeIn(ans[:2], shift=UP * 0.1), rt=0.6)
        c.run(FadeIn(ans[2]), rt=0.3)
        truth = VGroup(stext("true answer", 24, SEC, weight="BOLD"),
                       Text(usd(TRUTH), color=INK, font_size=52, weight="BOLD")).arrange(DOWN, buff=0.08)
        truth.move_to([4.75, 0.7, 0])
        off = stamp(f"{usd(CHAT_ANS - TRUTH)} off", 30, -5).move_to([4.75, -0.65, 0])
        c.until("Two dollars off")
        c.run(FadeIn(truth), FadeIn(off, scale=1.1), rt=0.6)

        # ten runs on a number line (left two-thirds); the tally on the right
        lo, hi = 1112.0, 1124.0
        x0, x1, y = -6.0, 2.4, -2.55
        X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
        axis = Line([x0, y, 0], [x1, y, 0], color=SEC, stroke_width=3)
        ticks = VGroup(*[VGroup(Line([X(v), y - 0.08, 0], [X(v), y + 0.08, 0], color=SEC, stroke_width=2),
                                mono(f"{v:.0f}", 18, SEC).move_to([X(v), y - 0.32, 0])) for v in range(1112, 1125, 2)])
        tline = DashedLine([X(TRUTH), y - 0.05, 0], [X(TRUTH), y + 1.2, 0], color=INK, stroke_width=4)
        tlab = stext(f"truth {usd(TRUTH)}", 20, INK, weight="BOLD").next_to(tline.get_top(), RIGHT, buff=0.12)
        counts = {}
        dots = VGroup()
        for v in SCATTER:
            k = counts.get(v, 0); counts[v] = k + 1
            dots.add(Dot([X(v), y + 0.22 + 0.27 * k, 0], radius=0.1, color=TERRACOTTA))
        lab = stext("the chatbot's answer, 10 runs (scatter.out)", 20, TERRACOTTA, weight="BOLD")
        left(lab, y + 1.75)
        c.until("Ten runs")
        c.run(FadeOut(off), Create(axis), FadeIn(ticks), Create(tline), FadeIn(tlab), FadeIn(lab), rt=0.6)
        c.run(LaggedStart(*[FadeIn(d, shift=DOWN * 0.3) for d in dots], lag_ratio=0.15), rt=1.4)
        badge = tally_badge(T1[0], ok=False, size=52).move_to([4.75, -1.85, 0])
        c.run(FadeIn(badge), rt=0.4)
        verdict = VGroup(stamp("writing digits, not calculating", 28, 2),
                         stext("no way to check", 28, INK, weight="BOLD")).arrange(RIGHT, buff=0.5)
        left(verdict, 2.05)
        c.until("It isn't calculating")
        c.run(FadeOut(meth), FadeIn(verdict[0], scale=1.1), rt=0.5)
        c.until("with no way to check")
        c.run(FadeIn(verdict[1]), rt=0.4)
        c.pad()


# ── B07 — OUTPUT, cycle 2: the agent's real trace ─────────────────────────────

class B07_AgentTrace(Scene):
    """OUTPUT, cycle 2 — the real trace: request → our code runs it → exact number → right answer."""

    def construct(self):
        c = Clock(self, "B07")
        self.add(receipt("py/agent.out", "SAME MODEL · IN A LOOP"))

        def step(tag, who, body, y, color=INK, frame=RULE_C):
            t = VGroup(mono(tag, 22, SEC, "BOLD"), stext(who, 22, SEC, weight="BOLD")).arrange(RIGHT, buff=0.3)
            g = VGroup(t, body).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            return left(card(g, frame), y)

        s1 = step("[step 1]", "the model writes a request",
                  mono(f'calculator("{A_CALL}")', 40, TERRACOTTA, "BOLD"), 1.75, frame=TERRACOTTA)
        c.until("instead of answering")
        c.run(FadeIn(s1, shift=RIGHT * 0.2), rt=0.6)
        s2 = step("[step 1]", "our code runs it → the tool result",
                  mono(A_RES, 48, INK, "BOLD"), 0.0)
        c.until("Our code runs it")
        c.run(FadeIn(s2, shift=RIGHT * 0.2), rt=0.6)
        words = A_ANS.split(" if ")
        body = VGroup(stext(words[0], 30, INK, weight="BOLD"), stext("if " + words[1], 24, SEC)
                      ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        s3 = step("[step 2]", "the model answers", VGroup(body, mark(True, 44)).arrange(RIGHT, buff=0.4), -1.95)
        c.until("Step two")
        c.run(FadeIn(s3, shift=RIGHT * 0.2), rt=0.6)
        badge = tally_badge(T1[1], size=56).move_to([4.6, 0.0, 0])
        c.until("Ten runs out")
        c.run(FadeIn(badge, scale=1.1), rt=0.5)
        c.pad()


# ── B08 — THE LOOP: who does what ─────────────────────────────────────────────

class B08_WhoDoesWhat(Scene):
    """The model only writes a request; our code runs the tool. Then: think → act → observe → repeat."""

    def construct(self):
        c = Clock(self, "B08")

        def lane(title, sub, x, color):
            t = Text(title, color=color, font_size=40, weight="BOLD")
            s = stext(sub, 24, SEC, weight="BOLD")
            g = VGroup(t, s).arrange(DOWN, buff=0.15)
            box = RoundedRectangle(width=3.8, height=1.9, corner_radius=0.14, stroke_color=color, stroke_width=4).move_to(g)
            return VGroup(box, g).move_to([x, 0.9, 0])

        model = lane("the model", "only writes text", -4.5, INK)
        code = lane("our code", "runs real programs", 0.0, INK)
        calc = lane("calculator", "a real tool", 4.5, SEC)
        c.run(FadeIn(model), rt=0.5)
        c.until("The model never touches")
        c.run(FadeIn(code), FadeIn(calc), rt=0.5)
        nope = stamp("never touches it", 26, -4).move_to([2.25, 2.55, 0])
        c.run(FadeIn(nope, scale=1.1), rt=0.4)
        req = card(VGroup(stext("it writes a request", 22, SEC, weight="BOLD"),
                          mono(f'calculator("{A_CALL}")', 28, TERRACOTTA, "BOLD")).arrange(DOWN, buff=0.1),
                   TERRACOTTA).move_to([-3.4, -1.05, 0])
        a1 = Arrow(req.get_right(), code.get_bottom(), color=TERRACOTTA, stroke_width=5, buff=0.12)
        a2 = Arrow(code.get_right(), calc.get_left(), color=INK, stroke_width=5, buff=0.12)
        res = card(VGroup(stext("the tool returns", 22, SEC, weight="BOLD"),
                          mono(A_RES, 34, INK, "BOLD")).arrange(DOWN, buff=0.1)).move_to([4.5, -1.05, 0])
        a3 = Arrow(calc.get_bottom(), res.get_top(), color=INK, stroke_width=5, buff=0.1)
        back = CurvedArrow(res.get_bottom() + DOWN * 0.05, model.get_bottom() + DOWN * 1.9 + LEFT * 1.0,
                           angle=-TAU / 12, color=INK, stroke_width=4)
        lab = stext("the real result goes back into the conversation", 22, INK, weight="BOLD").move_to([0.4, -2.75, 0])
        c.until("It only writes")
        c.run(FadeIn(req, shift=DOWN * 0.1), rt=0.5)
        c.run(GrowArrow(a1), rt=0.4)
        c.until("our code does")
        c.run(GrowArrow(a2), rt=0.4)
        c.run(GrowArrow(a3), FadeIn(res), rt=0.5)
        c.run(Create(back), FadeIn(lab), rt=0.6)

        c.until("Researchers described")
        c.run(*[FadeOut(m) for m in (model, code, calc, nope, req, a1, a2, a3, res, back, lab)], rt=0.4)
        cx, cy, r = -3.0, 0.1, 1.75
        names = ["think", "act", "see the result", "decide again"]
        ang = [90, 0, -90, 180]
        nodes = VGroup(*[Text(n, color=INK if i != 1 else TERRACOTTA, font_size=34, weight="BOLD")
                         .move_to([cx + r * np.cos(a * DEGREES) * 1.0, cy + r * np.sin(a * DEGREES), 0])
                         for i, (n, a) in enumerate(zip(names, ang))])
        arcs = VGroup(*[ArcBetweenPoints([cx + r * 0.8 * np.cos((a - 25) * DEGREES), cy + r * 0.8 * np.sin((a - 25) * DEGREES), 0],
                                         [cx + r * 0.8 * np.cos((a - 65) * DEGREES), cy + r * 0.8 * np.sin((a - 65) * DEGREES), 0],
                                         angle=-TAU / 10, color=SEC, stroke_width=4).add_tip(tip_length=0.18)
                        for a in ang])
        c.run(FadeIn(nodes[0]), rt=0.3)
        for k in range(4):
            if k < 3:
                c.run(Create(arcs[k]), FadeIn(nodes[k + 1]), rt=0.45)
            else:
                c.run(Create(arcs[k]), rt=0.45)
        q1 = VGroup(stext("the research that named the loop", 22, SEC, weight="BOLD"),
                    quote(REACT_Q, REACT_SRC, 26)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left(fit(q1, 6.0), 1.35, x=0.2)
        c.run(FadeIn(q1), rt=0.5)
        dlab = stext("one widely used definition", 22, SEC, weight="BOLD")
        dq = VGroup(itext("“LLMs using tools based on", 30, INK), itext("environmental feedback in a loop”", 30, INK)
                    ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        q2 = VGroup(dlab, dq, chip(DEF_SRC, 20)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        left(fit(q2, 6.0), -1.0, x=0.2)
        c.until("One widely used")
        c.run(FadeIn(q2), rt=0.6)
        c.pad()


# ── B09 — THE LIMIT ───────────────────────────────────────────────────────────

class B09_TheLimit(Scene):
    """Real failures: a tool error → back to guessing; a correct tool result ignored; 2 in 10."""

    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("py/strict.out · py/twostep.out · py/rel_q2.out", "REAL FAILURES"))
        magic = stamp("not magic", 32, 4).move_to([4.5, 2.05, 0])
        c.run(FadeIn(magic, scale=1.1), rt=0.4)

        def fail(title, call, res, ans, y, res_ok):
            t = stext(title, 24, SEC, weight="BOLD")
            l1 = VGroup(mono("TOOL RESULT:", 22, SEC, "BOLD"), mono(res, 26, INK if res_ok else TERRACOTTA, "BOLD"))
            if res_ok:
                l1.add(mark(True, 26))
            l1.arrange(RIGHT, buff=0.2)
            l2 = VGroup(mono("ANSWER:", 22, SEC, "BOLD"), ans, mark(False, 30)).arrange(RIGHT, buff=0.2)
            g = VGroup(t, mono(f'calculator("{call}")', 22, SEC), l1, l2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            return left(card(g), y)

        f1 = fail("my first calculator: it choked on the “$”", S_CALL, S_RES.split(" (")[0],
                  Text(usd(S_FINAL), color=TERRACOTTA, font_size=34, weight="BOLD"), 1.35, False)
        c.until("My first calculator")
        c.run(FadeIn(f1, shift=RIGHT * 0.2), rt=0.6)
        g1 = stext("→ back to guessing", 24, TERRACOTTA, weight="BOLD").next_to(f1, RIGHT, buff=0.4)
        c.until("went back to guessing")
        c.run(FadeIn(g1), rt=0.4)

        ans2 = VGroup(mono(W_REDO, 20, SEC), Text("…  " + usd(W_FINAL), color=TERRACOTTA,
                                                                   font_size=34, weight="BOLD")).arrange(RIGHT, buff=0.2)
        f2 = fail(f"add a bike, {usd(BIKE)}  (true answer {usd(TRUTH2)})", W_CALL, W_RES, ans2, -0.9, True)
        c.until("Add a bike")
        c.run(FadeIn(f2, shift=RIGHT * 0.2), rt=0.6)
        ign = stamp("ignored it", 26, -4).next_to(f2, RIGHT, buff=0.3)
        c.until("the model ignored it")
        c.run(FadeIn(ign, scale=1.1), rt=0.4)

        badge = VGroup(tally_badge(T2[1], ok=False, size=56), chip(PARAMS, 16),
                       stext("parameters = the numbers", 18, SEC), stext("a model learned in training", 18, SEC)
                       ).arrange(DOWN, buff=0.1)
        badge.move_to([4.3, 0.1, 0])
        c.until("This small")
        c.run(FadeOut(g1), FadeOut(magic), FadeOut(ign), FadeIn(badge), rt=0.6)
        close = VGroup(stext("real results in  →  it still has to use them", 26, INK, weight="BOLD"),
                       quote(ERR_Q, DEF_SRC, 18)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left(close, -2.85)
        c.until("The loop hands")
        c.run(FadeIn(close), rt=0.6)
        c.pad()


# ── B10 — SUMMARY ─────────────────────────────────────────────────────────────

class B10_Summary(Scene):
    """Chatbot: one reply from memory. Agent: the same model + real tools + a loop. A way to check."""

    def construct(self):
        c = Clock(self, "B10")

        def col(title, lines, x, color):
            t = Text(title, color=color, font_size=46, weight="BOLD")
            ls = [stext(s, 34, INK) for s in lines]
            g = VGroup(t, *ls).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
            g.align_to([x, 0, 0], LEFT)
            return g.align_to([0, 2.0, 0], UP)

        a = col("chatbot", ["one reply", "from training only", "can't check"], -5.6, INK)
        b = col("agent", ["the same model", "+ real tools", "+ a loop that feeds", "real results back"], 0.9, TERRACOTTA)
        b[4].shift(RIGHT * 0.38)
        div = Line([0.3, 2.2, 0], [0.3, -1.6, 0], color=RULE_C, stroke_width=3)
        c.run(Create(div), rt=0.4)
        ua = Line(a[0].get_corner(DL) + DOWN * 0.1, a[0].get_corner(DR) + DOWN * 0.1, color=INK, stroke_width=4)
        ub = Line(b[0].get_corner(DL) + DOWN * 0.1, b[0].get_corner(DR) + DOWN * 0.1, color=TERRACOTTA, stroke_width=4)
        c.until("a chatbot answers")
        c.run(FadeIn(a[0]), Create(ua), FadeIn(a[1:]), rt=0.6)
        c.until("An agent is")
        c.run(FadeIn(b[0]), Create(ub), FadeIn(b[1]), rt=0.6)
        c.until("given real tools")
        c.run(FadeIn(b[2]), rt=0.4)
        c.until("in a loop")
        c.run(FadeIn(b[3:]), rt=0.5)
        nb = Text("not a smarter brain", color=INK, font_size=40, weight="BOLD")
        wc = Text("a way to check", color=TERRACOTTA, font_size=52, weight="BOLD")
        bottom = VGroup(nb, Text("→", color=SEC, font_size=46), wc).arrange(RIGHT, buff=0.45)
        bottom.move_to([-0.9, -2.4, 0])
        c.until("Not a smarter")
        c.run(FadeIn(nb), rt=0.4)
        c.run(nb.animate.set_color(PALE_TXT), rt=0.4)
        c.until("A way to check")
        c.run(FadeIn(bottom[1]), FadeIn(wc, shift=LEFT * 0.2), rt=0.5)
        c.pad()
