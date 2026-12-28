"""Manim beats for the reel `mycroft-weekly-it-arrives-still-wrong`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Subject: mycroft @ fc94c49 on branch feat/retail-anxiety-index-step2
(2026-12-15). Episode 17 -- step 2 of the recipe episode 16 started.

The discipline: step 2 carries every listing into the raw layer exactly as
received. The corpus holds 15 planted defects and the steps that catch them
(3, 4, 5) are not built yet, so anything step 2 tidies on the way through
destroys the test for the stage after it.

Verification, all read-only on the mycroft tree. Two things WERE executed, both
checked first:
  * the recipe's own self-test, which works in a temp directory outside the
    repository; 51/51, and `git status` afterwards showed the tree unchanged
    (the pre-existing .gitignore edit is not mine).
  * `snickerdoodle check retail-investor-anxiety-index`, whose only writes live
    in cmdGate -- established by reading the source in episode 15.
`npm run verify` was NOT run (conformance compiles Python and would leave
__pycache__), so its passing is attributed to the commit, not reproduced.

The transport claim was checked independently, out of git, three ways:
  * for each of the 5 readable listings, the ingested file's `records` field
    compared against the whole fixture body -- 5 of 5 identical. (A first pass
    comparing whole files showed DIFFER everywhere; the ingested file wraps the
    listing in provenance, so the comparison had to target `records`.)
  * the truncated D01 file compared by SHA-256 at both ends -- identical.
  * defect D15 confirmed: the defective wallstreetbets listing declares 8 posts
    and holds 7, carried as written, with recount_performed false.

B09 carries one counting convention and one NON-finding:
  * the commit says six deliberate breaks for this step; the source numbers
    five, because Break 4 is asserted two ways. Six is right counted as
    assertions, and this is the second week the commit has counted that way --
    a convention, not a slip.
  * the step implements --input and --output, which the recipe does not list. I
    expected `check` to report built-not-documented and it does not: both are in
    the checker's explicit PLUMBING exemption set. A defect I went looking for
    and found to be a deliberate decision.

NO LaTeX anywhere (dvisvgm absent).

Layout, per the rule this series converged on. GATE V scores `cover` as the ink
BOUNDING BOX over the safe area, so:
  * the fitted body must FILL its band -- fit_src() centres the group in a
    4.2-unit band, and a group much wider than ~2.9:1 comes back height-starved.
  * the citation strip is the lowest element on the frame, so it lands by ~45%
    of each beat or the midpoint QC frame reads as half-empty.
  * faint ink drags the contrast metric down; one accent colour, the rest INK.
  * compose every label INTO the fitted group before fitting.
"""
import glob
import os

import manimpango
from manim import (
    DOWN, LEFT, RIGHT, UP, Create, FadeIn, Line, RoundedRectangle, Scene, Text,
    VGroup,
)

_TOOLKIT_FONTS = os.environ.get(
    "ART_FONT_DIR",
    "D:/Projects/brutalist.art/.claude/worktrees/video-creation-setup-4c85fe/runtime/fonts",
)
for _ttf in glob.glob(os.path.join(_TOOLKIT_FONTS, "**", "*.ttf"), recursive=True):
    manimpango.register_font(os.path.abspath(_ttf))

_FAMS = set(manimpango.list_fonts())
SERIF = "EB Garamond" if "EB Garamond" in _FAMS else "Georgia"
SANS = "Inter 28pt" if "Inter 28pt" in _FAMS else "Segoe UI"
MONO = "Consolas" if "Consolas" in _FAMS else "Courier New"

CREAM = "#FAF9F5"
INK = "#3D3929"
INK_SOFT = "#6B6559"
TERRA = "#D97757"

BODY_TOP = 2.25
BODY_BOTTOM = -2.45
BODY_W = 12.0
BODY_H = BODY_TOP - BODY_BOTTOM
SRC_BOTTOM = -1.95


def page(scene):
    scene.camera.background_color = CREAM


def kicker(text, sub=None):
    k = Text(text, font=SANS, font_size=22, color=INK_SOFT).to_edge(UP, buff=0.72)
    k.to_edge(LEFT, buff=0.9)
    rule = Line(k.get_left() + DOWN * 0.28, k.get_left() + RIGHT * 12.0 + DOWN * 0.28,
                stroke_width=1.4, color=INK_SOFT)
    grp = VGroup(k, rule)
    if sub:
        s = Text(sub, font=MONO, font_size=19, color=INK_SOFT)
        s.next_to(rule, DOWN, buff=0.20).align_to(k, LEFT)
        grp.add(s)
    return grp


def spark(text):
    return Text(text, font=SERIF, font_size=37, color=TERRA).to_edge(DOWN, buff=0.62)


def source_line(text):
    return Text(text, font=MONO, font_size=16, color=INK_SOFT).to_edge(DOWN, buff=1.55)


def _fit(group, w, h, centre_y, grow=1.9):
    if group.width <= 0 or group.height <= 0:
        return group
    k = min(w / group.width, h / group.height)
    k = min(k, grow) if k > 1 else k
    group.scale(k)
    group.move_to([0, centre_y, 0])
    return group


def fit(group, w=BODY_W, h=BODY_H):
    return _fit(group, w, h, (BODY_TOP + BODY_BOTTOM) / 2)


def fit_src(group, w=BODY_W):
    return _fit(group, w, BODY_TOP - SRC_BOTTOM, (BODY_TOP + SRC_BOTTOM) / 2)


def tick(color=INK):
    return VGroup(
        Line([-0.10, 0.02, 0], [-0.02, -0.09, 0], stroke_width=3.2, color=color),
        Line([-0.02, -0.09, 0], [0.13, 0.13, 0], stroke_width=3.2, color=color),
    )


def crossmark(color=TERRA):
    """Sits BESIDE or BETWEEN. Never drawn through text."""
    return VGroup(
        Line([-0.10, 0.10, 0], [0.10, -0.10, 0], stroke_width=3.2, color=color),
        Line([-0.10, -0.10, 0], [0.10, 0.10, 0], stroke_width=3.2, color=color),
    )


def hollow(size=0.24, color=INK_SOFT, stroke=1.8):
    return RoundedRectangle(width=size, height=size, corner_radius=0.04,
                            stroke_width=stroke, stroke_color=color, fill_opacity=0)


def chip(label, color, font_size=19, pad=0.32, height=0.36):
    t = Text(label, font=MONO, font_size=font_size, color=color)
    box = RoundedRectangle(width=t.width + pad, height=height, corner_radius=0.07,
                           stroke_width=1.5, stroke_color=color, fill_opacity=0)
    box.move_to(t.get_center())
    return VGroup(box, t)


def panel(title, lines, accent=INK_SOFT, min_w=4.4, fs=20, title_fs=24):
    lines = [l for l in lines if l.strip()]
    t = Text(title, font=SANS, font_size=title_fs, color=accent)
    body = VGroup(*[Text(l, font=MONO, font_size=fs, color=INK) for l in lines])
    body.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    inner = VGroup(t, body).arrange(DOWN, buff=0.30, aligned_edge=LEFT)
    box = RoundedRectangle(width=max(min_w, inner.width + 0.8),
                           height=inner.height + 0.8, corner_radius=0.12,
                           stroke_width=1.8, stroke_color=accent, fill_opacity=0)
    box.move_to(inner.get_center())
    return VGroup(box, inner)


def stat(figure, caption_lines, accent=INK, fig_fs=50, cap_fs=18, min_w=3.8):
    f = Text(figure, font=SERIF, font_size=fig_fs, color=accent)
    caps = VGroup(*[Text(c, font=MONO, font_size=cap_fs, color=INK_SOFT)
                    for c in caption_lines])
    caps.arrange(DOWN, buff=0.14)
    inner = VGroup(f, caps).arrange(DOWN, buff=0.22)
    box = RoundedRectangle(width=max(min_w, inner.width + 0.6),
                           height=inner.height + 0.56, corner_radius=0.12,
                           stroke_width=1.8, stroke_color=accent, fill_opacity=0)
    box.move_to(inner.get_center())
    return VGroup(box, inner)




def tickrow(text, color=INK, fs=20):
    return VGroup(tick(color), Text(text, font=MONO, font_size=fs, color=INK)).arrange(
        RIGHT, buff=0.26)


def connector(height=0.32):
    return Line([0, 0, 0], [0, -height, 0], stroke_width=1.6, color=INK_SOFT)


def boxed(rows, accent=INK, pad_x=0.8, pad_y=0.7):
    box = RoundedRectangle(width=rows.width + pad_x, height=rows.height + pad_y,
                           corner_radius=0.12, stroke_width=1.8,
                           stroke_color=accent, fill_opacity=0)
    box.move_to(rows.get_center())
    return VGroup(box, rows)




class B01_TransportVersusRepair(Scene):
    """PROBLEM: the step's job is to refuse to help. 23.66s."""

    def construct(self):
        page(self)
        head = kicker("THE JOB IS TO NOT HELP",
                      "fc94c49 · feat/retail-anxiety-index-step2")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        good = panel("transport", [
            "carried exactly as received",
            "defects arrive still broken",
            "nothing recounted, nothing fixed",
        ], accent=INK, min_w=5.4, fs=20, title_fs=23)
        x = crossmark(TERRA)
        bad = panel("repair", [
            "cleaned on the way in",
            "counts corrected",
            "bad rows quietly dropped",
        ], accent=INK_SOFT, min_w=5.4, fs=20, title_fs=23)
        pair = VGroup(good, x, bad).arrange(RIGHT, buff=0.34)

        note = chip("a stage that repairs its input destroys the test for the stage after it",
                    TERRA, font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(pair, note).arrange(DOWN, buff=0.40))
        src = source_line("15 planted defects · steps 3, 4 and 5 are not built yet")

        self.play(Create(good[0]), FadeIn(good[1]), run_time=2.2)
        self.play(Create(x), FadeIn(bad[0]), FadeIn(bad[1]), run_time=2.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(note[0]), FadeIn(note[1]), run_time=2.2)
        self.wait(7.9)

        point = spark("Carry it, do not correct it")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before the evidence. 16.62s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS FOR ANY STAGE THAT MOVES DATA",
                      "ask these of your own loader")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  DOES IT FIX WHAT\n   IT CARRIES?", ["and can you prove", "that it does not"],
                  accent=TERRA),
            panel("2  WHAT DID IT RECORD\n   ABOUT WHAT IT\n   CANNOT DO?", ["the calls, the writes,",
                                                                            "the credentials"],
                  accent=INK_SOFT),
            panel("3  SAME BYTES\n   TWICE?", ["a stage you cannot", "replay cannot be",
                                               "audited"], accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=2.0)
            self.wait(1.2)

        point = spark("Prove it did not help")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(4.12)


class B05_TransportEvidence(Scene):
    """HERO: the transport checked three ways, out of git. 33.08s."""

    def construct(self):
        page(self)
        head = kicker("CHECKED THREE WAYS, OUT OF GIT",
                      "fixture against ingested file, both ends")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        p1 = panel("1 · the five readable listings", [
            "ingested `records` vs the whole fixture body",
            "5 of 5 identical",
        ], accent=INK, min_w=8.6, fs=19, title_fs=22)
        p2 = panel("2 · the truncated file, D01", [
            "fixture   sha256  05008244baefcc10…",
            "ingested  sha256  05008244baefcc10…",
        ], accent=INK, min_w=8.6, fs=19, title_fs=22)
        p3 = panel("3 · defect D15, carried as written", [
            "source_declared_record_count   8",
            "children actually present      7",
            "recount_performed          false",
        ], accent=TERRA, min_w=8.6, fs=19, title_fs=22)

        body = fit_src(VGroup(p1, p2, p3).arrange(DOWN, buff=0.26))
        src = source_line("compared with git show at both ends · see FACTCHECK.md")

        self.play(Create(p1[0]), FadeIn(p1[1]), run_time=2.2)
        self.wait(1.8)
        self.play(Create(p2[0]), FadeIn(p2[1]), run_time=2.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.2)
        self.play(Create(p3[0]), FadeIn(p3[1]), run_time=2.6)
        self.wait(14.9)

        point = spark("Carried, not corrected")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.08)


class B06_TheLedger(Scene):
    """the ledger of what the step is not allowed to do. 27.88s."""

    def construct(self):
        page(self)
        head = kicker("EVERY OUTSIDE CONNECTION, WRITTEN DOWN",
                      "seven of them · three stand in, four are blocked")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        ledger = panel("source-check.json", [
            "Fetch WSB            available   (fixture)",
            "Fetch Investing      available   (fixture)",
            "Fetch Stocks         available   (fixture)",
            "Claude 1-5           approval-required",
            "Insert to Supabase   approval-required",
            "Quickchart URLs      approval-required",
            "Webhook replies      approval-required",
        ], accent=INK, min_w=8.4, fs=19, title_fs=22)

        cred = chip("credential_values_read: false — only whether the variable is set",
                    TERRA, font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(ledger, cred).arrange(DOWN, buff=0.40))
        src = source_line("runs/sample-001-defective/source-check.json")

        self.play(Create(ledger[0]), FadeIn(ledger[1]), run_time=3.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(Create(cred[0]), FadeIn(cred[1]), run_time=2.2)
        self.wait(13.3)

        point = spark("Whether it is set. Never what it is.")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.08)


class B07_TheFinding(Scene):
    """the credential finding, reported without being escalated. 33.66s."""

    def construct(self):
        page(self)
        head = kicker("AND IT FOUND SOMETHING",
                      "in the original workflow, confirmed there")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        node = panel("\"Insert to Supabase\" · the original's headers", [
            "apikey          YOUR_SUPABASE_ANON_KEY",
            "Authorization   Bearer YOUR_SUPABASE_ANON_KEY",
        ], accent=TERRA, min_w=8.6, fs=19, title_fs=22)

        rule = VGroup(hollow(), Text("the recipe's stop condition: stop if credentials",
                                     font=MONO, font_size=19, color=INK),
                      ).arrange(RIGHT, buff=0.26)
        rule2 = VGroup(hollow(), Text("are hardcoded instead of read from the environment",
                                      font=MONO, font_size=19, color=INK),
                       ).arrange(RIGHT, buff=0.26)
        why = chip("applies_now: false — a placeholder, and the node never runs in sample mode",
                   TERRA, font_size=20, pad=0.38, height=0.50)

        body = fit_src(VGroup(node, VGroup(rule, rule2).arrange(DOWN, buff=0.20, aligned_edge=LEFT),
                              why).arrange(DOWN, buff=0.34))
        src = source_line("reported as a finding · the reason recorded beside it")

        self.play(Create(node[0]), FadeIn(node[1]), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(Create(rule[0]), FadeIn(rule[1]), Create(rule2[0]), FadeIn(rule2[1]), run_time=2.2)
        self.wait(2.6)
        self.play(Create(why[0]), FadeIn(why[1]), run_time=2.4)
        self.wait(14.5)

        point = spark("Report it. Say why it is not a stop.")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B08_SameBytesTwice(Scene):
    """third question: determinism, and the frozen clock. 28.24s."""

    def construct(self):
        page(self)
        head = kicker("RUN IT TWICE",
                      "the cheapest of the three questions to get right")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("51 of 51 checks — run here, not quoted"),
            tickrow("every listing transported unchanged"),
            tickrow("a rerun produces byte-identical files"),
            tickrow("the repository was untouched afterwards"),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        box = boxed(rows, accent=INK)

        clock = chip("fetched_at 2026-12-08T12:00:00Z — the envelope's frozen clock, not today",
                     TERRA, font_size=20, pad=0.38, height=0.50)
        body = fit_src(VGroup(box, clock).arrange(DOWN, buff=0.40))
        src = source_line("nothing in the output comes from the wall clock")

        self.play(Create(box[0]), run_time=1.0)
        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.2)
            self.wait(0.9)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        self.play(Create(clock[0]), FadeIn(clock[1]), run_time=2.2)
        self.wait(8.1)

        point = spark("That is why a rerun matches")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B09_TheRecount(Scene):
    """FALSIFIABILITY: a convention, and a defect that was not one. 39.44s."""

    def construct(self):
        page(self)
        head = kicker("THE RECOUNT",
                      "one correction, and one defect that turned out not to be")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        left = panel("the commit says six breaks", [
            "the source numbers five",
            "Break 4 is asserted two ways",
            "six is right, counted as assertions",
            "second week counted this way —",
            "a convention, not a slip",
        ], accent=TERRA, min_w=5.6, fs=19, title_fs=22)

        right = panel("the defect I went looking for", [
            "the step implements --input and",
            "--output; the recipe lists neither",
            "I expected built-not-documented",
            "PLUMBING = {--input, --output, --help}",
            "exempt by design. not a defect.",
        ], accent=INK, min_w=5.6, fs=19, title_fs=22)

        pair = VGroup(left, right).arrange(RIGHT, buff=0.42, aligned_edge=UP)
        closing = Text("I looked for a bug and found a decision",
                       font=SANS, font_size=25, color=INK)
        body = fit_src(VGroup(pair, closing).arrange(DOWN, buff=0.38))
        src = source_line("PLUMBING is in the checker's own source, line 555")

        self.play(Create(left[0]), run_time=1.4)
        self.play(FadeIn(left[1]), run_time=2.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(5.0)
        self.play(Create(right[0]), run_time=1.4)
        self.play(FadeIn(right[1]), run_time=2.4)
        self.wait(8.0)
        self.play(FadeIn(closing), run_time=2.0)
        self.wait(10.9)

        point = spark("Check before you call it a bug")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)
