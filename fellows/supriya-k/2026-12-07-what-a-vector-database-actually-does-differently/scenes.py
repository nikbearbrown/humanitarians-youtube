"""scenes.py — Manim scenes for what-a-vector-database-actually-does-differently (cli-explainer).
9 Manim beats (B01, B04, B05, B08, B09, B10, B11, B12, B13); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks the
note that answers the question (and, in B04/B12, the wrong page a letter-match picked).
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every note, every score and every embedding number on screen is read at render time
from the real outputs in `py/*.out` and `sql/*.out` (and the RAG ELI5 reel's `py/rag_v1.out` for
B12). Quotes are constants below, each traced in FACTCHECK.md. B11's dot field is a labelled
SCHEMATIC (how an index narrows the search), not data.

Every scene carries the "Supriya" corner handle (PM requirement 4 / LOGO LAW).

TIMING: DUR is read from beat_sheet.json — `actual_duration_s` once audio exists,
`estimated_duration_s` before. Narration cues are placed by the cue phrase's word
position in that beat's narration_text, scaled to DUR, so regenerated audio
re-times the scenes without hand edits. Never hand-trim an mp4.
"""
from manim import *
from pathlib import Path
import json
import random
import numpy as np
import re

# run.sh's Gate A/W pre-flights execute an ISOLATED COPY of scenes.py in a temp dir,
# so fall back to the reel's real location for those.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-12-07-what-a-vector-database-actually-does-differently")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
ELI5 = HERE.parent / "2026-10-19-what-is-rag-eli5" / "py" / "rag_v1.out"
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
MONO = "PT Mono"

# ── data: the real outputs ────────────────────────────────────────────────────


def out_text(rel):
    return (HERE / rel).read_text().strip()


# vector_search.out: every note, its closeness, its shared-word count
_vs = out_text("py/vector_search.out")
Q = re.match(r"Q: (.+)", _vs).group(1)
RANK = [(float(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4))
        for m in re.finditer(r"^(-?[\d.]+) \[(\d)\] shared words=(\d)  (.+)$", _vs, re.M)]
NOTES = {i: t for _, i, _, t in RANK}
SCORE = {i: s for s, i, _, _ in RANK}
SHARED = {i: n for _, i, n, _ in RANK}
assert Q == "What snacks does the furry pet enjoy?" and len(RANK) == 9
assert RANK[0][:3] == (0.486, 3, 0) and SCORE[9] == 0.246 and SCORE[2] == -0.014
assert "numpy agrees: True" in _vs

# sql/*.out: the two exact-match queries (sqlite3 -header -column)


def sql_rows(name):
    rows = []
    for line in out_text(f"sql/{name}").splitlines()[2:]:
        m = re.match(r"\s*(\d+)\s+(.+)$", line)
        rows.append((int(m.group(1)), m.group(2).strip()))
    return rows


Q1, Q2 = sql_rows("q1_hamster.out"), sql_rows("q2_question.out")
assert [i for i, _ in Q1] == [1, 3] and Q2 == [(9, NOTES[9])]

# peek.out: the first six numbers of three embeddings; the hand-computed closeness
_pk = out_text("py/peek.out")
VEC = {m.group(1): m.group(3).split()
       for m in re.finditer(r"^(.+)\n  (\d+) numbers: (.+?) \.\.\.$", _pk, re.M)}
N_DIM = int(re.search(r"(\d+) numbers:", _pk).group(1))
DOT = float(re.search(r"question x note 3: ([\d.]+)", _pk).group(1))
SELF = float(re.search(r"note 3 x itself: ([\d.]+)", _pk).group(1))
QV, NV = VEC[Q], VEC[NOTES[3]]
assert N_DIM == 384 and len(QV) == len(NV) == 6 and DOT == SCORE[3] and SELF == 1.0

# no_match.out: a question no note answers
_nm = out_text("py/no_match.out")
Q_TRIP = re.match(r"Q: (.+)", _nm).group(1)
SQL_TRIP = int(re.search(r"SQL rows: (\d+)", _nm).group(1))
TRIP = [(float(m.group(1)), int(m.group(2)), m.group(3))
        for m in re.finditer(r"^vector (-?[\d.]+) \[(\d)\] (.+)$", _nm, re.M)]
assert Q_TRIP == "What time is the field trip?" and SQL_TRIP == 0 and TRIP[0][:2] == (0.286, 8)

# callback.out + the ELI5 reel's word count (rag_v1.out)
_cb = out_text("py/callback.out")
Q_HAM = re.match(r"Q: (.+)", _cb).group(1)
CB = [(float(m.group(1)), int(m.group(2)), m.group(3))
      for m in re.finditer(r"^([\d.]+) \[(\d)\] (.+)$", _cb, re.M)]
_v1 = ELI5.read_text().splitlines()
V1 = [(int(l.split(" ", 1)[0]), l.split(" ", 1)[1]) for l in _v1 if re.match(r"^\d+ ", l)]
V1_BEST = max(V1)
assert Q_HAM == "What does the hamster eat?" and CB[0][:2] == (0.697, 3)
assert V1_BEST == (4, NOTES[2]) and V1_BEST[1].lower().split().count("the") == 4

# quotes (FACTCHECK.md S1, S4, S5, S6, S7)
LIKE_Q = "“%” matches any sequence of zero or more characters"
CARD_Q = "“maps sentences & paragraphs to a 384 dimensional dense vector space”"
PAIRS_Q = "fine-tuned “on a 1B sentence pairs dataset”"
TOPK_Q = "top_k: “Retrieve top k matching entries”"
BRUTE_Q = "ORDER BY … “a brute-force KNN query”"
PGV_Q = "“approximate nearest neighbor search, which trades some recall for speed”"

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


def bar(value, vmax, width, color, h=0.3):
    return Rectangle(width=max(0.04, width * abs(value) / vmax), height=h, stroke_width=0,
                     fill_color=color, fill_opacity=1)


LX = -6.0   # left text edge


def left(m, y, x=LX):
    """Place m with its left edge at x and its centre at height y."""
    return m.move_to([0, y, 0]).align_to([x, 0, 0], LEFT)


def qline(q, size=34):
    """The question, as the viewer would type it."""
    return Text(f"“{q}”", color=INK, font_size=size, weight="BOLD")


def row(i, text, size=24, color=INK):
    """One table row: id, then text."""
    return VGroup(Text(str(i), color=SEC, font_size=size, font=MONO, weight="BOLD"),
                  stext(text, size, color)).arrange(RIGHT, buff=0.35)


def nums(vals, size=24, color=INK):
    return Text("  ".join(v.replace("-", "−") for v in vals) + "  …", color=color, font_size=size, font=MONO)


def mark(ok, size=34):
    return Text("✓" if ok else "✗", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD")


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_NoSharedWords(Scene):
    """PROBLEM — nine notes, one question; the answer (note 3) shares no words with it."""

    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("pages.db · table pages", "9 SCHOOL NOTES · ONE SQLITE TABLE"))
        rows = VGroup(*[row(i, NOTES[i], 23) for i in range(1, 10)]).arrange(DOWN, buff=0.17, aligned_edge=LEFT)
        left(rows, -0.55)
        c.run(FadeIn(rows, lag_ratio=0.08), rt=1.2)
        q = left(qline(Q, 32), 2.25)
        c.until("The question")
        c.run(FadeIn(q, shift=DOWN * 0.1), rt=0.6)
        r3 = rows[2]
        box = SurroundingRectangle(r3, color=TERRACOTTA, stroke_width=4, buff=0.1, corner_radius=0.06)
        c.until("in note three")
        c.run(Create(box), r3[1].animate.set_color(TERRACOTTA), rt=0.6)
        zero = VGroup(Text("words in common", color=SEC, font_size=24, weight="BOLD"),
                      Text(str(SHARED[3]), color=TERRACOTTA, font_size=110, weight="BOLD")
                      ).arrange(DOWN, buff=0.1)
        frame = SurroundingRectangle(zero, color=TERRACOTTA, stroke_width=4, buff=0.3, corner_radius=0.1)
        g = VGroup(frame, zero).move_to([4.4, -0.4, 0])
        c.until("But they don't share")
        c.run(Create(frame), FadeIn(zero), rt=0.6)
        c.pad()


# ── B04 — OUTPUT, cycle 1: letters, not meaning ───────────────────────────────

class B04_LettersNotMeaning(Scene):
    """OUTPUT, cycle 1 — 'hamster' finds both hamster notes; the question's words find the wrong note."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("sql/q1_hamster.out · sql/q2_question.out", "REAL SQLITE OUTPUT"))
        h1 = left(Text("WHERE text LIKE '%hamster%'", color=SEC, font_size=26, font=MONO, weight="BOLD"), 2.2)
        r1 = VGroup(*[row(i, t, 24) for i, t in Q1]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        left(r1, 1.35, LX + 0.4)
        ok = mark(True).next_to(r1, RIGHT, buff=0.6)
        rule1 = Line([LX, 1.88, 0], [5.9, 1.88, 0], color=RULE_C, stroke_width=2)
        c.run(FadeIn(h1), Create(rule1), rt=0.5)
        c.run(FadeIn(r1, lag_ratio=0.2), FadeIn(ok), rt=0.7)

        h2 = left(Text("WHERE … '%snack%' · '%furry%' · '%pet%' · '%enjoy%'", color=SEC, font_size=26,
                       font=MONO, weight="BOLD"), 0.2)
        i9, t9 = Q2[0]
        r2 = VGroup(Text(str(i9), color=SEC, font_size=30, font=MONO, weight="BOLD"),
                    stext(t9, 30, INK, t2c={"pet": TERRACOTTA})).arrange(RIGHT, buff=0.35)
        left(r2, -0.6, LX + 0.4)
        bad = mark(False, 40).next_to(r2, RIGHT, buff=0.6)
        rule2 = Line([LX, -0.12, 0], [5.9, -0.12, 0], color=RULE_C, stroke_width=2)
        c.until("Search the question's words")
        c.run(FadeIn(h2), Create(rule2), rt=0.5)
        c.until("no pets are allowed")
        c.run(FadeIn(r2), rt=0.6)
        c.run(FadeIn(bad), rt=0.3)

        word = r2[1]
        u = Line(word.get_left() + RIGHT * 0.53 + DOWN * 0.22, word.get_left() + RIGHT * 1.06 + DOWN * 0.22,
                 color=TERRACOTTA, stroke_width=5)
        note = left(VGroup(Text("p · e · t", color=TERRACOTTA, font_size=30, font=MONO, weight="BOLD"),
                           stext("sits inside “pets” — that's all LIKE checks", 24, INK)
                           ).arrange(RIGHT, buff=0.4), -1.45, LX + 0.4)
        c.until("The letters P, E, T")
        c.run(Create(u), FadeIn(note), rt=0.6)
        end = left(VGroup(Text("letters, not meaning", color=INK, font_size=40, weight="BOLD"),
                          quote(LIKE_Q, "SQLite docs, LIKE")).arrange(RIGHT, buff=0.8), -2.55)
        c.until("SQL matches letters")
        c.run(FadeIn(end), rt=0.6)
        c.pad()


# ── B05 — EMBEDDING ───────────────────────────────────────────────────────────

class B05_Embedding(Scene):
    """An embedding: 384 numbers per note, made by a model, stored in the same row as the text."""

    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("py/peek.out · py/build_db.py", "REAL NUMBERS · ALL-MINILM-L6-V2"))
        r3 = row(3, NOTES[3], 28)
        left(r3, 2.15, LX + 0.1)
        c.run(FadeIn(r3), rt=0.6)

        tag = Text("embedding", color=TERRACOTTA, font_size=26, font=MONO, weight="BOLD")
        e3 = nums(NV, 20, INK)
        left(tag, 1.45, LX + 0.1)
        left(e3, 1.45, tag.get_right()[0] + 0.4)
        lab = stext(f"{N_DIM} numbers in all", 24, TERRACOTTA, weight="BOLD").next_to(e3, DOWN, buff=0.14).align_to(e3, LEFT)
        c.until("an embedding")
        c.run(FadeIn(tag), rt=0.3)
        c.until("a list of three hundred")
        c.run(FadeIn(e3, shift=RIGHT * 0.2), rt=0.7)
        c.run(FadeIn(lab), rt=0.3)

        qa = left(stext("the question", 24, SEC, weight="BOLD"), 0.15, LX + 0.1)
        qt = left(stext(Q, 26, INK), -0.3, LX + 0.75)
        qtag = left(Text("embedding", color=TERRACOTTA, font_size=26, font=MONO, weight="BOLD"), -0.85, LX + 0.1)
        qn = left(nums(QV, 20, INK), -0.85, qtag.get_right()[0] + 0.4)
        c.until("made by a model")
        c.run(FadeIn(qa), FadeIn(qt), FadeIn(qtag), FadeIn(qn, shift=RIGHT * 0.2), rt=0.7)

        q = left(VGroup(quote(CARD_Q, "model card, all-MiniLM-L6-v2", 19),
                        quote(PAIRS_Q, "model card", 19)).arrange(DOWN, buff=0.18, aligned_edge=LEFT), -2.35)
        c.until("The model learned")
        c.run(FadeIn(q), rt=0.6)
        c.pad()


# ── B08 — OUTPUT, cycle 2: the real ranking ───────────────────────────────────

class B08_Ranking(Scene):
    """OUTPUT, cycle 2 — all nine notes ranked by closeness to the question (real scores)."""

    def construct(self):
        c = Clock(self, "B08")
        self.add(receipt("py/vector_search.out", "SAME TABLE · SAME QUESTION · NO WHERE"))
        X0, W, VMAX = 1.5, 3.4, 0.5
        hdr = VGroup(left(stext("note", 22, SEC, weight="BOLD"), 2.35),
                     left(stext("closeness", 22, SEC, weight="BOLD"), 2.35, X0))
        lines = VGroup()
        for k, (s, i, n, t) in enumerate(RANK):
            y = 1.85 - k * 0.52
            col = TERRACOTTA if k == 0 else INK
            lab = left(row(i, t, 21, col), y)
            b = bar(s, VMAX, W, col, h=0.28)
            if s >= 0:
                b.move_to([0, y, 0]).align_to([X0, 0, 0], LEFT)
            else:
                b.move_to([0, y, 0]).align_to([X0, 0, 0], RIGHT)
            v = Text(f"{s:.3f}".replace("-", "−"), color=col, font_size=24, font=MONO, weight="BOLD")
            v.next_to(b, RIGHT, buff=0.15) if s >= 0 else v.next_to([X0, y, 0], RIGHT, buff=0.15)
            lines.add(VGroup(lab, b, v))
        c.run(FadeIn(hdr), rt=0.4)
        c.run(*[FadeIn(g[0]) for g in lines], rt=0.6)
        c.run(*[GrowFromEdge(g[1], LEFT) for g in lines[:4]], rt=0.5)
        c.run(*[GrowFromEdge(g[1], LEFT) for g in lines[4:]], rt=0.4)
        c.run(*[FadeIn(g[2]) for g in lines], rt=0.4)
        top = lines[0]
        z = left(Text(f"note 3 and the question: {SHARED[3]} words in common", color=TERRACOTTA, font_size=28,
                      weight="BOLD"), -2.95)
        c.until("Top of the list")
        c.run(Indicate(top[1], color=TERRACOTTA, scale_factor=1.05), rt=0.6)
        c.until("with zero words")
        c.run(FadeIn(z), rt=0.4)
        k9 = [k for k, r in enumerate(RANK) if r[1] == 9][0]
        k2 = [k for k, r in enumerate(RANK) if r[1] == 2][0]
        c.until("The no pets note")
        c.run(Create(SurroundingRectangle(lines[k9], color=TERRACOTTA, stroke_width=3, buff=0.06, corner_radius=0.05)), rt=0.6)
        c.until("The bus note")
        c.run(Create(SurroundingRectangle(lines[k2], color=SEC, stroke_width=3, buff=0.06, corner_radius=0.05)), rt=0.6)
        c.pad()


# ── B09 — CLOSENESS ───────────────────────────────────────────────────────────

class B09_Closeness(Scene):
    """What the score is: multiply the two lists number by number, add it all up (real values)."""

    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("py/peek.out", "THE SCORE, COMPUTED BY HAND"))
        head = left(Text("closeness", color=INK, font_size=40, weight="BOLD"), 2.2)
        c.run(FadeIn(head), rt=0.5)
        X = [-3.7 + k * 1.6 for k in range(6)]

        def line_of(vals, y, color):
            g = VGroup(*[Text(v.replace("-", "−"), color=color, font_size=24, font=MONO, weight="BOLD").move_to([x, y, 0])
                         for v, x in zip(vals, X)])
            g.add(Text("…", color=color, font_size=24, font=MONO).move_to([X[-1] + 1.0, y, 0]))
            return g

        la = left(stext("question", 22, SEC, weight="BOLD"), 1.15)
        lb = left(stext("note 3", 22, SEC, weight="BOLD"), -0.15)
        a = line_of(QV, 1.15, INK)
        b = line_of(NV, -0.15, TERRACOTTA)
        times = VGroup(*[Text("×", color=SEC, font_size=30, weight="BOLD").move_to([x, 0.5, 0]) for x in X])
        c.until("Multiply the two lists")
        c.run(FadeIn(la), FadeIn(a), FadeIn(lb), FadeIn(b), rt=0.6)
        c.run(LaggedStart(*[FadeIn(t) for t in times], lag_ratio=0.12), rt=0.8)
        total = left(VGroup(Text(f"add up all {N_DIM} products  =", color=INK, font_size=32, weight="BOLD"),
                            Text(f"{DOT:.3f}", color=TERRACOTTA, font_size=56, font=MONO, weight="BOLD")
                            ).arrange(RIGHT, buff=0.4), -1.0)
        c.until("and add it all")
        c.run(FadeIn(total[0]), rt=0.4)
        c.run(FadeIn(total[1], scale=1.2), rt=0.5)
        s1 = left(VGroup(stext("note 3 × itself", 26, INK, weight="BOLD"),
                         Text(f"{SELF:.3f}", color=INK, font_size=34, font=MONO, weight="BOLD")).arrange(RIGHT, buff=0.35), -2.05)
        c.until("A note against itself")
        c.run(FadeIn(s1), rt=0.5)
        lo = [r for r in RANK if r[1] in (7, 2)]
        s2 = VGroup(*[VGroup(stext(t, 22, SEC), Text(f"{s:.3f}".replace("-", "−"), color=SEC, font_size=26, font=MONO,
                                                      weight="BOLD")).arrange(RIGHT, buff=0.25) for s, i, n, t in lo]
                    ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        s2 = left(VGroup(stext("unrelated, here:", 22, SEC, weight="BOLD"), s2).arrange(RIGHT, buff=0.3, aligned_edge=UP),
                  -2.75)
        c.until("unrelated notes here")
        c.run(FadeIn(s2), rt=0.5)
        c.pad()


# ── B10 — THE LIMIT ───────────────────────────────────────────────────────────

class B10_TheLimit(Scene):
    """Closest isn't right: a question no note answers — SQL returns nothing, vector search returns something."""

    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("py/no_match.out", "A QUESTION NO NOTE ANSWERS"))
        q = left(qline(Q_TRIP, 34), 2.2)
        c.until("Ask")
        c.run(FadeIn(q, shift=DOWN * 0.1), rt=0.6)

        def panel(title, body, x, w=5.6, h=2.6):
            fr = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=RULE_C, stroke_width=3)
            t = Text(title, color=SEC, font_size=26, weight="BOLD")
            g = VGroup(t, body).arrange(DOWN, buff=0.3)
            return VGroup(fr, g.move_to(fr)).move_to([x, 0.15, 0])

        sql = panel("regular database (SQL)", VGroup(Text(str(SQL_TRIP), color=INK, font_size=96, weight="BOLD"),
                                                     stext("rows", 26, INK)).arrange(RIGHT, buff=0.3), -3.2)
        s0, i0, t0 = TRIP[0]
        vec = panel("vector database", VGroup(Text(f"{s0:.3f}", color=TERRACOTTA, font_size=64, font=MONO, weight="BOLD"),
                                              stext(t0, 24, INK)).arrange(DOWN, buff=0.2), 3.0)
        c.until("SQL returns nothing")
        c.run(FadeIn(sql), rt=0.6)
        c.until("The vector search still")
        c.run(FadeIn(vec), rt=0.6)
        st = stamp("closest ≠ right", 30, -4).move_to([3.0, -1.62, 0])
        c.run(FadeIn(st, scale=1.1), rt=0.4)
        top = left(VGroup(stext("so: return the top few, with their scores", 24, INK, weight="BOLD"),
                          quote(TOPK_Q, "sentence-transformers, util.semantic_search", 19)).arrange(DOWN, buff=0.12,
                                                                                                    aligned_edge=LEFT),
                   -2.55)
        c.until("That's why it returns")
        c.run(FadeIn(top), rt=0.6)
        c.pad()


# ── B11 — SCALE ───────────────────────────────────────────────────────────────

class B11_Scale(Scene):
    """Nine notes: check every one. Millions: an index checks only a neighbourhood (schematic)."""

    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("py/vector_search.py", "HOW IT SCALES"))
        # left: the real nine notes, every one checked
        qd = Dot([-4.2, -0.2, 0], radius=0.11, color=TERRACOTTA)
        ang = [k * TAU / 9 + 0.3 for k in range(9)]
        notes = VGroup(*[Dot(qd.get_center() + 1.3 * np.array([np.cos(a), np.sin(a), 0]), radius=0.09, color=INK)
                         for a in ang])
        spokes = VGroup(*[Line(qd.get_center(), d.get_center(), color=SEC, stroke_width=2) for d in notes])
        lab1 = Text("9 notes: every one checked", color=INK, font_size=28, weight="BOLD").move_to([-4.2, 2.3, 0])
        ql = VGroup(Dot(radius=0.08, color=TERRACOTTA), stext("= the question", 20, TERRACOTTA, weight="BOLD")
                    ).arrange(RIGHT, buff=0.12).move_to([-4.2, 1.85, 0])
        c.run(FadeIn(lab1), FadeIn(qd), FadeIn(ql), FadeIn(notes), rt=0.6)
        c.run(LaggedStart(*[Create(s) for s in spokes], lag_ratio=0.1), rt=1.0)
        q1 = quote(BRUTE_Q, "sqlite-vec docs", 18).move_to([-3.95, -2.1, 0])
        c.run(FadeIn(q1), rt=0.4)

        # right: schematic — many points, an index searches only a nearby neighbourhood
        rng = random.Random(7)
        pts = [(rng.uniform(0.6, 5.9), rng.uniform(-1.6, 1.3)) for _ in range(400)]
        field = VGroup(*[Dot([x, y, 0], radius=0.025, color=SEC) for x, y in pts])
        lab2 = Text("millions: an index", color=INK, font_size=28, weight="BOLD").move_to([3.3, 2.3, 0])
        sch = stext("SCHEMATIC — NOT REAL DATA", 16, SEC, font=MONO, weight="BOLD").move_to([3.3, -1.95, 0])
        c.until("With millions")
        c.run(FadeIn(lab2), FadeIn(field, lag_ratio=0.002), FadeIn(sch), rt=0.9)
        qc = np.array([3.2, -0.15, 0])
        q2 = Dot(qc, radius=0.11, color=TERRACOTTA)
        hood = Circle(radius=0.75, color=TERRACOTTA, stroke_width=4).move_to(qc)
        inside = VGroup(*[d for d in field if np.linalg.norm(d.get_center() - qc) < 0.75])
        c.until("checks only a nearby")
        c.run(FadeIn(q2), Create(hood), inside.animate.set_color(INK), rt=0.8)
        miss = Dot(qc + np.array([0.55, 0.6, 0]), radius=0.07, color=TERRACOTTA)
        ml = stext("the very closest, missed", 20, TERRACOTTA, weight="BOLD").move_to([3.75, 1.7, 0])
        c.until("much faster")
        c.run(Flash(hood, color=TERRACOTTA, line_length=0.2), rt=0.5)
        c.until("at the cost")
        c.run(FadeIn(miss), FadeIn(ml), rt=0.5)
        q3 = quote(PGV_Q, "pgvector README", 17).move_to([2.35, -2.7, 0])
        c.run(FadeIn(q3), rt=0.4)
        c.pad()


# ── B12 — RAG ─────────────────────────────────────────────────────────────────

class B12_Rag(Scene):
    """This is RAG's find-the-page step: word-counting picked the bus page; closeness picks the food page."""

    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("py/callback.out", "THE RAG REEL'S QUESTION"))
        rag = left(VGroup(Text("RAG  =", color=INK, font_size=40, weight="BOLD"),
                          Text("find the page", color=TERRACOTTA, font_size=40, weight="BOLD"),
                          Text("→  answer from it", color=SEC, font_size=40, weight="BOLD")).arrange(RIGHT, buff=0.3), 2.2)
        ul = Line(rag[1].get_corner(DL) + DOWN * 0.1, rag[1].get_corner(DR) + DOWN * 0.1, color=TERRACOTTA, stroke_width=5)
        c.run(FadeIn(rag), rt=0.6)
        c.until("find-the-page step")
        c.run(Create(ul), rt=0.5)
        q = left(qline(Q_HAM, 32), 1.0)
        c.until("Remember our hamster")
        c.run(FadeIn(q), rt=0.5)
        n, t = V1_BEST
        a = left(VGroup(stext("counting shared words  (RAG ELI5 reel, rag_v1.out)", 24, SEC, weight="BOLD"),
                        VGroup(stext(t, 26, INK), mark(False)).arrange(RIGHT, buff=0.4),
                        stext(f"shared words: {n}  (“the” × 4)", 22, TERRACOTTA)).arrange(DOWN, buff=0.1, aligned_edge=LEFT),
                 -0.35)
        fa = RoundedRectangle(width=a.width + 0.3, height=a.height + 0.3, corner_radius=0.08, stroke_color=RULE_C, stroke_width=3).move_to(a)
        c.until("Counting shared words")
        c.run(FadeIn(a), Create(fa), rt=0.6)
        s, i, t2 = CB[0]
        b = left(VGroup(stext("closeness", 24, SEC, weight="BOLD"),
                        VGroup(Text(f"{s:.3f}", color=TERRACOTTA, font_size=34, font=MONO, weight="BOLD"),
                               stext(t2, 26, INK), mark(True)).arrange(RIGHT, buff=0.35)).arrange(DOWN, buff=0.1,
                                                                                               aligned_edge=LEFT),
                 -2.0)
        fb = RoundedRectangle(width=b.width + 0.3, height=b.height + 0.3, corner_radius=0.08, stroke_color=TERRACOTTA, stroke_width=3).move_to(b)
        c.until("Searching by closeness")
        c.run(FadeIn(b), Create(fb), rt=0.6)
        c.pad()


# ── B13 — SUMMARY ─────────────────────────────────────────────────────────────

class B13_Summary(Scene):
    """Regular database: rows where a condition is exactly true. Vector database: the closest rows."""

    def construct(self):
        c = Clock(self, "B13")

        def col(title, lines, x, color):
            t = Text(title, color=color, font_size=42, weight="BOLD")
            ls = [stext(s, 32, INK) for s in lines]
            g = VGroup(t, *ls).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
            g.align_to([x, 0, 0], LEFT)
            return g.align_to([0, 1.7, 0], UP)

        a = col("regular database", ["rows where a condition", "is exactly true", "right for names,", "dates and prices"],
                -5.6, INK)
        b = col("vector database", ["rows whose embeddings", "sit closest", "always an answer · ranked", "never a guarantee"],
                0.9, TERRACOTTA)
        div = Line([0.3, 2.0, 0], [0.3, -2.6, 0], color=RULE_C, stroke_width=3)
        head = left(Text("what's actually different", color=SEC, font_size=28, weight="BOLD"), 2.4)
        c.run(FadeIn(head), Create(div), rt=0.5)
        ua = Line(a[0].get_corner(DL) + DOWN * 0.1, a[0].get_corner(DR) + DOWN * 0.1, color=INK, stroke_width=4)
        ub = Line(b[0].get_corner(DL) + DOWN * 0.1, b[0].get_corner(DR) + DOWN * 0.1, color=TERRACOTTA, stroke_width=4)
        c.until("a regular database returns")
        c.run(FadeIn(a[0]), Create(ua), FadeIn(a[1:3]), rt=0.6)
        c.until("Right for names")
        c.run(FadeIn(a[3:]), rt=0.5)
        c.until("A vector database returns")
        c.run(FadeIn(b[0]), Create(ub), FadeIn(b[1:3]), rt=0.6)
        c.until("Always an answer")
        c.run(FadeIn(b[3]), rt=0.4)
        c.until("never a guarantee")
        c.run(FadeIn(b[4]), rt=0.4)
        c.pad()
