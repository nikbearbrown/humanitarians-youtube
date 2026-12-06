"""scenes.py — portrait (9:16) Manim scenes for why-ai-cant-count-letters/short.
Full-length short (no beats cut): all 8 Manim beats re-laid-out for portrait. The frame is
narrow in x (frame_width=4.5, safe ±1.95) and unchanged in y (frame_height=8.0, safe ±3.4),
so every layout is restacked vertically: rows become columns, side-by-side panels stack, and
the token tiles shrink to fit the width.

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
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-09-why-ai-cant-count-letters")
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




def chip(s, size=12):
    t = Text(s, font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=2, buff=0.06, corner_radius=0.04)
    return fit(VGroup(b, t))


def tile(s, size=20, pad=0.07, minw=0.3):
    t = Text(s, color=INK, font_size=size, font=MONO, weight="BOLD")
    ref = Text("bdy", font_size=size, font=MONO, weight="BOLD").height
    b = RoundedRectangle(width=max(t.width + 2 * pad, minw), height=ref + 2 * pad + 0.06,
                         corner_radius=0.05, stroke_color=INK, stroke_width=2,
                         fill_color=PALE, fill_opacity=0)
    t.move_to(b)
    return VGroup(b, t)


def tiles(parts, size=20, buff=0.06):
    return fit(VGroup(*[tile(p.replace(" ", "␣"), size) for p in parts]).arrange(RIGHT, buff=buff))


def word(s, size, color=INK):
    return Text(s, color=color, font_size=size, font=MONO, weight="BOLD")


def light_rs(t, s):
    return VGroup(*[t[i] for i, ch in enumerate(s) if ch in "rR"])


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_SaysTwo(Scene):
    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("strawberry.out", "LLAMA3.2 · LAPTOP · TEMP 0"))
        q = lines(wrap(L.ASK_Q, 30), 14, INK, font=MONO, buff=0.05).move_to([0, 2.55, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        c.run(FadeIn(q), rt=0.8)

        c.until("It said two")
        lab = Text("llama3.2:", color=SEC, font_size=20, font=MONO)
        ans = Text(L.ASK_A, color=TERRACOTTA, font_size=80, weight="BOLD")
        row = VGroup(lab, ans).arrange(RIGHT, buff=0.2).move_to([0, 1.3, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        c.run(FadeIn(lab), FadeIn(ans, scale=1.3), rt=0.5)

        c.until("There are three")
        w = word("strawberry", 44).move_to([0, 0.05, 0])
        rs = light_rs(w, "strawberry")
        c.run(FadeIn(w), rt=0.4)
        c.run(rs.animate.set_color(TERRACOTTA), rt=0.4)
        true = Text(f"true: {L.PY_COUNT}", color=INK, font_size=26, weight="BOLD").next_to(w, DOWN, buff=0.2)
        st = stamp("wrong", 22, -5).next_to(row, RIGHT, buff=0.3)
        c.run(FadeIn(true), FadeIn(st, scale=1.3), rt=0.5)

        c.until("Yet ask it")
        sq = fit(Text(L.QA[3][0], color=SEC, font_size=13, font=MONO)).move_to([0, -1.55, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        sp = fit(Text(L.SPELLED, color=INK, font_size=26, font=MONO, weight="BOLD")).move_to([0, -2.1, 0])
        c.run(FadeIn(sq), rt=0.4)
        c.run(AddTextLetterByLetter(sp), rt=1.2)
        ok = Text("✓ perfect", color=INK, font_size=24, weight="BOLD").move_to([0, -2.65, 0])
        c.run(FadeIn(ok), rt=0.3)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

class B04_WhatItSees(Scene):
    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("tokens.out", "THE MODEL'S OWN TOKENIZER"))
        w = word("strawberry", 52).move_to([0, 2.35, 0])
        fit(w)
        c.run(FadeIn(w), rt=0.5)

        c.until("arrives as three tokens")
        tl = tiles([t for t, _ in L.INQ_QUOTED], 36, buff=0.25).move_to([0, 1.05, 0])
        arr = Arrow([0, 1.95, 0], [0, 1.55, 0], color=INK, stroke_width=4, buff=0, tip_length=0.14)
        c.run(GrowArrow(arr), rt=0.3)
        c.run(LaggedStart(*[FadeIn(t, shift=DOWN * 0.1) for t in tl], lag_ratio=0.35), rt=1.2)
        lab = Text("3 tokens", color=SEC, font_size=16).next_to(tl, DOWN, buff=0.12)
        c.run(FadeIn(lab), rt=0.3)

        c.until("Each one becomes")
        nums = VGroup()
        for t, (_, i) in zip(tl, L.INQ_QUOTED):
            n = Text(str(i), color=TERRACOTTA, font_size=30, font=MONO, weight="BOLD")
            n.move_to([t.get_x(), -0.45, 0])
            a = Arrow([t.get_x(), 0.3, 0], [t.get_x(), -0.2, 0], color=INK, stroke_width=3, buff=0, tip_length=0.12)
            nums.add(VGroup(a, n))
        c.run(LaggedStart(*[FadeIn(n, shift=DOWN * 0.1) for n in nums], lag_ratio=0.3), rt=1.0)

        c.until("The model never receives")
        box = SurroundingRectangle(VGroup(*[n[1] for n in nums]), color=INK, stroke_width=3,
                                   buff=0.15, corner_radius=0.06)
        bl = Text("all the model receives", color=INK, font_size=18, weight="BOLD").next_to(box, DOWN, buff=0.12)
        c.run(w.animate.set_opacity(0.25), tl.animate.set_opacity(0.25), lab.animate.set_opacity(0.25),
              Create(box), FadeIn(bl), rt=0.7)

        c.until("There's no r")
        rs = light_rs(w, "strawberry")
        c.run(rs.animate.set_fill(TERRACOTTA, opacity=1), rt=0.4)
        st = stamp("no r to count", 24, -4).move_to([0, -2.1, 0])
        c.run(FadeIn(st, scale=1.3), rt=0.4)
        c.pad()


# ── B05 — why chunks ──────────────────────────────────────────────────────────

class B05_WhyChunks(Scene):
    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("tokens.out", f"VOCABULARY: {L.VOCAB:,} TOKENS"))
        lab = VGroup(Text("illustration", color=TERRACOTTA, font_size=18, weight="BOLD"),
                     lines(["merge the most common", "neighbours, again and again"], 14, SEC, buff=0.04),
                     lines(["(byte pair encoding ·", "Sennrich et al. 2016)"], 12, SEC, font=MONO, buff=0.04)
                     ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([0, 2.45, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        rows = [tiles(m, 22).move_to([0, 1.25, 0]) for m in L.MERGES]
        c.run(FadeIn(lab), FadeIn(rows[0]), rt=0.6)
        c.until("so frequent words")
        prev = rows[0]
        for k, r in enumerate(rows[1:], 1):
            for tl, part in zip(r, L.MERGES[k]):
                if part not in L.MERGES[k - 1]:
                    tl[0].set_stroke(TERRACOTTA, width=4)
            c.run(FadeOut(prev), rt=0.25)
            c.run(FadeIn(r), rt=0.35)
            prev = r
        cnt = Text(f"{len(L.MERGES[0])} pieces → {len(L.MERGES[-1])} tokens", color=INK, font_size=18,
                   weight="BOLD").move_to([0, 0.7, 0])
        c.until("and text gets shorter")
        c.run(FadeIn(cnt), rt=0.4)

        c.until("Drop the quote marks")
        q1 = Text('"strawberry"', color=INK, font_size=18, font=MONO).move_to([0, -0.05, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        t1 = tiles([t for t, _ in L.INQ_QUOTED], 20).move_to([0, -0.5, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        n1 = Text("3 tokens", color=SEC, font_size=14).next_to(t1, RIGHT, buff=0.15)
        q2 = Text("strawberry", color=INK, font_size=18, font=MONO).move_to([0, -1.2, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        t2 = tiles([t for t, _ in L.INQ_BARE], 20).move_to([0, -1.65, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        n2 = Text(f"1 token ({L.INQ_BARE[0][1]})", color=SEC, font_size=14).next_to(t2, RIGHT, buff=0.15)
        leg = Text("␣ = a space, part of the token", color=SEC, font_size=13).move_to([0, -2.75, 0])
        c.run(FadeIn(q1), FadeIn(t1), FadeIn(n1), rt=0.5)
        c.run(FadeIn(q2), FadeIn(t2), FadeIn(n2), FadeIn(leg), rt=0.5)

        c.until("Still, two")
        a1 = Text(f"→ {L.ASK_A}", color=TERRACOTTA, font_size=30, weight="BOLD").next_to(q1, RIGHT).align_to([SAFE_X, 0, 0], RIGHT)
        a2 = Text(f"→ {L.BARE_A}", color=TERRACOTTA, font_size=30, weight="BOLD").next_to(q2, RIGHT).align_to([SAFE_X, 0, 0], RIGHT)
        c.run(FadeIn(a1, scale=1.2), FadeIn(a2, scale=1.2), rt=0.5)
        c.pad()


# ── B06 — how it spells ───────────────────────────────────────────────────────

class B06_HowItSpells(Scene):
    def construct(self):
        c = Clock(self, "B06")
        berry = next((t, i) for t, i in L.INQ_QUOTED if t == "berry")
        box = RoundedRectangle(width=2.4, height=1.4, corner_radius=0.1, stroke_color=INK,
                               stroke_width=4, fill_color=PALE, fill_opacity=0).move_to([0, 2.2, 0])
        idn = Text(str(berry[1]), color=INK, font_size=40, font=MONO, weight="BOLD").move_to(box)
        cap = Text("token “berry”, as the model gets it", color=SEC, font_size=14).next_to(box, DOWN, buff=0.15)
        c.run(FadeIn(box), FadeIn(idn), FadeIn(cap), rt=0.6)

        c.until("Studies find")
        arr = Arrow([0, 1.05, 0], [0, 0.6, 0], color=SEC, stroke_width=3, buff=0, tip_length=0.12)
        note = VGroup(Text("learned about it:", color=SEC, font_size=16),
                      fit(Text("b · e · r · r · y", color=INK, font_size=24, font=MONO, weight="BOLD"), 3.6)
                      ).arrange(DOWN, buff=0.12).move_to([0, 0.15, 0])
        src = VGroup(lines(["learned indirectly, from", "patterns in training text"], 15, INK, align=ORIGIN),
                     chip("Kaushal & Mahowald, NAACL 2022")).arrange(DOWN, buff=0.12).move_to([0, -0.95, 0])
        c.run(GrowArrow(arr), FadeIn(note), rt=0.7)
        c.run(FadeIn(src), rt=0.5)

        c.until("It can recall")
        r1 = Text("recall a spelling  ✓", color=INK, font_size=24, weight="BOLD").move_to([0, -2.05, 0])
        r2 = Text("look at the letters  ✗", color=TERRACOTTA, font_size=24, weight="BOLD").move_to([0, -2.6, 0])
        c.run(FadeIn(r1, shift=UP * 0.1), rt=0.5)
        c.until("It never looks")
        c.run(FadeIn(r2, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B09 — OUTPUT, cycle 2 ─────────────────────────────────────────────────────

class B09_ThreeWays(Scene):
    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("count38.out", f"{L.N38} WORDS · 3 WAYS"))
        disc = lines(["38 common words with repeated", "letters (hard case)"], 13, SEC, buff=0.04)
        disc.move_to([0, -2.7, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        self.add(disc)
        W = 2.9
        spec = [("plain", "plain question", 2.45), ("spaced", "s t r a w …", 0.45),
                ("steps", "letter by letter", -0.85)]
        made = {}
        for k, name, y in spec:
            lab = Text(name, color=INK, font_size=20, weight="BOLD").move_to([0, y, 0]).align_to([-SAFE_X, 0, 0], LEFT)
            track = Rectangle(width=W, height=0.3, stroke_color=RULE_C, stroke_width=2).move_to([0, y - 0.42, 0]).align_to([-SAFE_X, 0, 0], LEFT)
            b = bar(L.RIGHT38[k], L.N38, W, TERRACOTTA if k == "steps" else INK, h=0.3).move_to([0, y - 0.42, 0]).align_to([-SAFE_X, 0, 0], LEFT)
            num = Text(f"{L.RIGHT38[k]}/{L.N38}", color=INK, font_size=20, weight="BOLD").next_to(track, RIGHT, buff=0.12)
            made[k] = (lab, track, b, num)

        def grow(k):
            lab, track, b, num = made[k]
            c.run(FadeIn(lab), FadeIn(track), rt=0.3)
            c.run(GrowFromEdge(b, LEFT), FadeIn(num), rt=0.6)

        grow("plain")
        c.until("It said two")
        n1 = lines([f"answered “2” for {L.SAID2} of {L.N38}", f"{L.HITS2} of its {L.RIGHT38['plain']} hits were a 2"],
                   14, INK, buff=0.04).move_to([0, 1.5, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        c.run(FadeIn(n1), rt=0.4)
        c.until("A letter three")
        n2 = Text(f"letter 3+ times: {L.THREE_UP[0]} of {L.THREE_UP[1]}", color=TERRACOTTA, font_size=15,
                  weight="BOLD").move_to([0, 1.05, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        c.run(FadeIn(n2), rt=0.4)
        c.until("Spaced: five")
        grow("spaced")
        c.until("Worse")
        st = stamp("worse", 18, -5).next_to(made["spaced"][0], RIGHT, buff=0.3)
        c.run(FadeIn(st, scale=1.3), rt=0.3)
        c.until("Letter by letter")
        grow("steps")
        c.pad()


# ── B10 — the twist ───────────────────────────────────────────────────────────

class B10_TheTwist(Scene):
    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("count38.out", "SPACED LETTERS"))
        sp = tiles([t for t, _ in L.SPACED_TOKS], 20, buff=0.04).move_to([0, 2.45, 0])
        sl = Text("10 tokens · one letter each · ␣ = a space", color=SEC, font_size=13).next_to(sp, DOWN, buff=0.12)
        fit(sl)
        c.run(LaggedStart(*[FadeIn(t) for t in sp[:5]], lag_ratio=0.15), rt=0.45)
        c.run(LaggedStart(*[FadeIn(t) for t in sp[5:]], lag_ratio=0.15), FadeIn(sl), rt=0.45)
        rs = VGroup(*[t for t, (s, _) in zip(sp, L.SPACED_TOKS) if s.strip() == "r"])
        c.run(*[r[0].animate.set_fill(TERRACOTTA, 0.35) for r in rs], rt=0.4)

        c.until("with spaces, strawberry became")
        a = Text(f"→ {L.SPACED_SB}", color=TERRACOTTA, font_size=56, weight="BOLD")
        t = Text(f"true: {L.PY_COUNT}", color=INK, font_size=22, weight="BOLD")
        VGroup(a, t).arrange(RIGHT, buff=0.4).move_to([0, 1.25, 0])
        c.run(FadeIn(a, scale=1.3), FadeIn(t), rt=0.5)

        c.until("A study of many")
        q = VGroup(*[itext(s, 20, INK) for s in wrap("“" + L.FU_QUOTE + "”", 24)]
                   ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([0, -0.1, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        src = chip("Fu et al. 2024 · many models").next_to(q, DOWN, buff=0.18).align_to(q, LEFT)
        c.run(FadeIn(q), FadeIn(src), rt=0.7)

        c.until("especially letters")
        h = lines(["hardest: letters that", "appear more than twice"], 20, TERRACOTTA, weight="BOLD",
                  buff=0.04).move_to([0, -2.35, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        c.run(FadeIn(h, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B11 — what helped ─────────────────────────────────────────────────────────

class B11_SlowDown(Scene):
    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("letters.out", "ITS REAL ANSWER"))
        rows = VGroup(*[Text(f"{n:>2}. {l}", color=INK, font_size=18, font=MONO) for n, l in L.STEP_LINES])
        rows.arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([0, 0.35, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        tot = Text(f"Total: {L.STEP_TOTAL}", color=INK, font_size=24, font=MONO, weight="BOLD")
        tot.next_to(rows, DOWN, buff=0.18).align_to(rows, LEFT)

        c.until("A model rereads")
        rd = VGroup(lines(["a model reads back", "everything it has written"], 15, INK, buff=0.04),
                    chip("Vaswani et al. 2017")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        rd.move_to([0, 2.6, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        c.run(FadeIn(rd), rt=0.4)
        c.run(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.05) for r in rows], lag_ratio=0.25), rt=2.0)

        c.until("becomes a token")
        rr = [r for r, (_, l) in zip(rows, L.STEP_LINES) if l == "R"]
        tags = VGroup()
        for r in rr:
            r[-1].set_color(TERRACOTTA)
            tags.add(Text(f"token {L.R_ID}", color=TERRACOTTA, font_size=14, font=MONO, weight="BOLD").next_to(r, RIGHT, buff=0.2))
        c.run(*[FadeIn(t) for t in tags], rt=0.5)

        c.until("Then it counts three")
        ch = chip("writing steps out first · Wei et al. 2022").next_to(tot, DOWN, buff=0.18).align_to(tot, LEFT)
        c.run(FadeIn(tot, shift=UP * 0.1), FadeIn(ch), rt=0.5)

        c.until("Still, seven")
        big = Text(f"{L.RIGHT38['steps']}/{L.N38}", color=INK, font_size=40, weight="BOLD")
        st = stamp(f"{L.N38 - L.RIGHT38['steps']} still wrong", 18, -4)
        VGroup(big, st).arrange(RIGHT, buff=0.25).move_to([0, -2.75, 0])
        c.run(FadeIn(big), FadeIn(st, scale=1.3), rt=0.6)
        c.pad()


# ── B12 — SUMMARY ─────────────────────────────────────────────────────────────

class B12_UseATool(Scene):
    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("strawberry.out", "PYTHON"))
        code = fit(Text('"strawberry".count("r")', color=INK, font_size=26, font=MONO)).move_to([0, 2.45, 0])
        c.run(AddTextLetterByLetter(code), rt=1.0)
        c.until("Python says three")
        res = Text(f"→ {L.PY_COUNT}", color=TERRACOTTA, font_size=48, weight="BOLD").move_to([0, 1.65, 0])
        ev = Text("every letter, every time", color=SEC, font_size=16).move_to([0, 1.05, 0])
        c.run(FadeIn(res, scale=1.3), FadeIn(ev), rt=0.5)

        c.until("The model reads chunks")
        steps = ["reads chunks", "recalls spellings", "often miscounts"]
        YS = [0.25, -0.55, -1.35]
        ch = VGroup(*[Text(s, color=TERRACOTTA if k == 2 else INK, font_size=26, weight="BOLD").move_to([0, y, 0])
                      for k, (s, y) in enumerate(zip(steps, YS))])
        arrows = VGroup(*[Arrow([0, YS[i] - 0.2, 0], [0, YS[i + 1] + 0.2, 0], color=SEC, stroke_width=3,
                                buff=0, tip_length=0.12) for i in range(2)])
        c.run(FadeIn(ch[0]), rt=0.3)
        c.run(GrowArrow(arrows[0]), FadeIn(ch[1]), rt=0.4)
        c.until("so it often")
        c.run(GrowArrow(arrows[1]), FadeIn(ch[2]), rt=0.4)
        best = Text(f"best method here: {L.RIGHT38['steps']}/{L.N38}", color=SEC, font_size=16).move_to([0, -1.85, 0])
        c.run(FadeIn(best), rt=0.3)

        c.until("For an exact count")
        t = lines(["exact count", "→ use a tool"], 30, INK, weight="BOLD", align=ORIGIN).move_to([0, -2.65, 0])
        c.run(Write(t), rt=0.8)
        c.pad()
