"""
Manim scenes for patent-agent-video13-phase4-prompt
B01_FunctionalRuleAndSplit — the functional-language rule; 30/20 split by patent
B02_TuningRuns             — tuning set: 0.67 -> 0.90 broken down; kappa -0.05; v3 dropped
B03_HeldOutResult          — held-out, run once: 0.65 -> 0.75, kappa 0.08 -> -0.14
B04_KeepThePrompt          — production prompt unchanged; the test set is the limit

Every number on screen is from this session's real runs:
  baseline (Video 12): 11 broad/offensive predictions, 10 labeled narrow.
  split by patent: tune 30 claims / 10 patents / 2 broad; held-out 20 / 6 / 2.
  tuning: breadth acc 0.67 -> 0.90, kappa 0.08 -> -0.05, always-narrow 0.93;
  +5 functional-wording fixes, +3 US-11766760-B2 answered (was refusal), -1
  broken (US-11674378-B2#14); broad found 0 of 2. v3: breadth identical 30/30.
  held-out (frozen v2, sha 88a56f594a30, run once): breadth acc 0.65 -> 0.75,
  kappa 0.08 -> -0.14, always-narrow 0.90; narrow-called-broad 6 -> 3;
  broad found 0 of 4 across both sets. Commit 43aa5cc; claim_classifier.py
  unchanged.

Timed to the measured Kokoro audio: B01 36.22s, B02 37.41s, B03 26.58s,
B04 23.49s.
"""
from manim import *

PALETTE = {
    "bg":     "#F3EBDD",
    "ink":    "#2F2A26",
    "teal":   "#1F4E5F",
    "crimson": "#E4572E",
    "slate":  "#29335C",
    "gold":   "#F3A712",
    "sage":   "#A8C686",
}

BODY_FONT = "Menlo"


def make_title(line1, line2, font_size=22):
    t1 = Text(line1, color=PALETTE["ink"], font_size=font_size, font=BODY_FONT)
    if line2:
        t2 = Text(line2, color=PALETTE["ink"], font_size=font_size, font=BODY_FONT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.15)
    else:
        title = VGroup(t1)
    title.to_edge(UP, buff=0.7)
    title.move_to([0, title.get_y(), 0])
    return title


def card(text, color, width, height=0.8, font_size=15, text_color=None):
    box = RoundedRectangle(
        corner_radius=0.1, width=width, height=height,
        fill_color=PALETTE[color], fill_opacity=0.08,
        stroke_color=PALETTE[color], stroke_width=1.5
    )
    label = Text(text, color=PALETTE[text_color or color], font_size=font_size,
                 font=BODY_FONT, line_spacing=1.2).move_to(box.get_center())
    return VGroup(box, label)


def bar_row(label, value, max_value, color, width=5.0, value_text=None):
    name = Text(label, color=PALETTE["ink"], font_size=14, font=BODY_FONT)
    bar = Rectangle(width=max(width * value / max_value, 0.04), height=0.42,
                    fill_color=PALETTE[color], fill_opacity=0.7,
                    stroke_color=PALETTE[color], stroke_width=1)
    num = Text(value_text or f"{value:.2f}", color=PALETTE["ink"], font_size=14, font=BODY_FONT)
    return name, bar, num


def layout_bars(rows, top):
    for i, row in enumerate(rows):
        name, bar, num = row
        y = top - i * 0.65
        name.move_to([-3.9 + name.width / 2, y, 0])
        bar.move_to([-1.2 + bar.width / 2, y, 0])
        num.next_to(bar, RIGHT, buff=0.2)


def claim_grid(n, broad, color, cols=10):
    cells = VGroup(*[
        Square(side_length=0.18, stroke_width=1,
               stroke_color=PALETTE["gold" if i < broad else color],
               fill_color=PALETTE["gold" if i < broad else color], fill_opacity=0.7)
        for i in range(n)
    ])
    cells.arrange_in_grid(cols=cols, buff=0.08)
    return cells


class B01_FunctionalRuleAndSplit(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("One Rule,", "One Split")
        self.add(title)

        # State 1 — what Video 12 found
        found = card("baseline: 10 narrow claims\ncalled broad", "crimson", 3.8, 1.0).move_to([-2.1, 1.2, 0])
        why = card('model: "configured to"\n-> broad', "crimson", 3.8, 1.0).move_to([2.1, 1.2, 0])
        self.play(Create(found[0]), Write(found[1]), run_time=1.0)
        self.wait(2.0)
        self.play(Create(why[0]), Write(why[1]), run_time=1.0)
        self.wait(2.5)

        # State 2 — the one rule added to the prompt
        rule = card("rule: a functional limitation narrows a claim,\nthe same as a structural one",
                    "teal", 8.0, 1.0, font_size=15).move_to([0, -0.2, 0])
        self.play(Create(rule[0]), Write(rule[1]), run_time=1.2)
        self.wait(2.5)
        tag = card("my labeling convention, not patent law", "gold", 6.0, 0.6,
                   font_size=14, text_color="ink").move_to([0, -1.2, 0])
        self.play(Create(tag[0]), Write(tag[1]), run_time=1.0)
        self.play(Indicate(rule, color=PALETTE["gold"]), run_time=1.0)
        self.wait(3.0)

        # State 3 — the split, made before any run
        self.play(FadeOut(found), FadeOut(why), FadeOut(rule), FadeOut(tag), run_time=0.6)
        tune = card("tune\n30 claims · 10 patents", "teal", 3.6, 1.0).move_to([-2.3, 1.1, 0])
        held = card("held out\n20 claims · 6 patents", "slate", 3.6, 1.0).move_to([2.3, 1.1, 0])
        self.play(Create(tune[0]), Write(tune[1]), run_time=1.0)
        self.play(Create(held[0]), Write(held[1]), run_time=1.0)
        self.wait(3.0)
        tune_grid = claim_grid(30, 2, "teal").move_to([-2.3, -0.2, 0])
        held_grid = claim_grid(20, 2, "slate").move_to([2.3, -0.1, 0])
        self.play(LaggedStart(*[Create(c) for c in tune_grid], lag_ratio=0.05), run_time=1.5)
        self.play(LaggedStart(*[Create(c) for c in held_grid], lag_ratio=0.05), run_time=1.5)
        self.wait(2.5)
        note = card("split by patent: near-duplicate claims stay on one side",
                    "slate", 8.0, 0.65, font_size=14).move_to([0, -1.4, 0])
        self.play(Create(note[0]), Write(note[1]), run_time=1.0)
        self.wait(3.0)

        bottom = Text("gold = broad label  ·  2 of the 4 in each set",
                      color=PALETTE["slate"], font_size=15, font=BODY_FONT).to_edge(DOWN, buff=0.7)
        self.play(Write(bottom), run_time=1.0)
        self.wait(4.92)


class B02_TuningRuns(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Tuning:", "30 Claims")
        self.add(title)

        # State 1 — accuracy next to the always-narrow baseline
        rows = []
        for lbl, val, color in [("baseline", 0.67, "teal"),
                                ("v2 (the rule)", 0.90, "teal"),
                                ("always 'narrow'", 0.93, "crimson")]:
            rows.append(bar_row(lbl, val, 1.0, color))
        layout_bars(rows, top=1.4)
        for name, bar, num in rows:
            self.play(Write(name), run_time=0.5)
            self.play(Create(bar), Write(num), run_time=0.8)
        self.wait(3.5)

        # State 2 — where the extra correct claims came from
        parts = VGroup(
            card("+5\nrule fixed", "teal", 2.55, 0.95, font_size=13),
            card("+3\nrefusal patent\nanswered", "gold", 2.55, 0.95, font_size=13, text_color="ink"),
            card("-1\nbroad claim\nbroken", "crimson", 2.55, 0.95, font_size=13),
        ).arrange(RIGHT, buff=0.25).move_to([0, -1.2, 0])
        self.play(Create(parts[0][0]), Write(parts[0][1]), run_time=0.8)
        self.wait(2.5)
        self.play(Create(parts[1][0]), Write(parts[1][1]), run_time=0.8)
        self.wait(3.0)
        self.play(Create(parts[2][0]), Write(parts[2][1]), run_time=0.8)
        self.wait(2.0)

        # State 3 — kappa fell; no broad claim found
        self.play(*[FadeOut(VGroup(*r)) for r in rows], FadeOut(parts), run_time=0.6)
        kappa = VGroup(
            card("kappa  0.08 -> -0.05", "crimson", 3.8, 0.9, font_size=16),
            card("broad found: 0 of 2", "crimson", 3.8, 0.9, font_size=16),
        ).arrange(RIGHT, buff=0.4).move_to([0, 0.8, 0])
        for k in kappa:
            self.play(Create(k[0]), Write(k[1]), run_time=1.0)
        self.wait(3.0)

        # State 4 — v3: one more sentence, no change
        v3 = card("v3: + one sentence (short, general claims stay broad)",
                  "slate", 8.0, 0.7, font_size=14).move_to([0, -0.5, 0])
        self.play(Create(v3[0]), Write(v3[1]), run_time=1.0)
        self.wait(2.5)
        result = card("breadth identical on 30 / 30  ->  dropped", "gold", 6.4, 0.7,
                      font_size=15, text_color="ink").move_to([0, -1.4, 0])
        self.play(Create(result[0]), Write(result[1]), run_time=1.0)
        self.play(Indicate(result, color=PALETTE["gold"]), run_time=1.0)
        self.wait(3.0)

        bottom = Text("v2 frozen for the held-out run",
                      color=PALETTE["slate"], font_size=15, font=BODY_FONT).to_edge(DOWN, buff=0.7)
        self.play(Write(bottom), run_time=1.0)
        self.wait(5.01)


class B03_HeldOutResult(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Held Out:", "20 Claims, Run Once")
        self.add(title)

        # State 1 — the frozen prompt, one run
        frozen = card("frozen v2  ·  sha 88a56f594a30  ·  run once", "slate", 7.0, 0.65,
                      font_size=14).move_to([0, 1.6, 0])
        self.play(Create(frozen[0]), Write(frozen[1]), run_time=1.0)
        self.wait(1.5)

        # State 2 — accuracy rose, still below always-narrow
        rows = []
        for lbl, val, color in [("baseline", 0.65, "teal"),
                                ("v2", 0.75, "teal"),
                                ("always 'narrow'", 0.90, "crimson")]:
            rows.append(bar_row(lbl, val, 1.0, color))
        layout_bars(rows, top=0.7)
        for name, bar, num in rows:
            self.play(Write(name), run_time=0.5)
            self.play(Create(bar), Write(num), run_time=0.8)
        self.wait(3.0)

        # State 3 — kappa fell
        self.play(*[FadeOut(VGroup(*r)) for r in rows], run_time=0.6)
        kappa = card("kappa  0.08 -> -0.14", "crimson", 4.6, 0.9, font_size=18).move_to([0, 0.6, 0])
        self.play(Create(kappa[0]), Write(kappa[1]), run_time=1.0)
        self.play(Indicate(kappa, color=PALETTE["gold"]), run_time=1.0)
        self.wait(2.5)

        # State 4 — what the rule did, and what it didn't
        fixed = card("functional-wording errors\n6 -> 3", "teal", 3.8, 1.0, font_size=15).move_to([-2.1, -0.8, 0])
        broad = card("broad claims found\n0 of 4 (both sets)", "crimson", 3.8, 1.0, font_size=15).move_to([2.1, -0.8, 0])
        self.play(Create(fixed[0]), Write(fixed[1]), run_time=1.0)
        self.wait(2.5)
        self.play(Create(broad[0]), Write(broad[1]), run_time=1.0)
        self.play(Indicate(broad, color=PALETTE["gold"]), run_time=1.0)

        bottom = Text("accuracy up  ·  kappa down  ·  still below always-narrow",
                      color=PALETTE["slate"], font_size=15, font=BODY_FONT).to_edge(DOWN, buff=0.7)
        self.play(Write(bottom), run_time=1.0)
        self.wait(5.58)


class B04_KeepThePrompt(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Keep the", "Current Prompt")
        self.add(title)

        # State 1 — the decision
        v2 = card("v2\naccuracy up, kappa down", "crimson", 3.8, 1.0).move_to([-2.1, 1.2, 0])
        prod = card("claim_classifier.py\nprompt unchanged", "teal", 3.8, 1.0).move_to([2.1, 1.2, 0])
        self.play(Create(v2[0]), Write(v2[1]), run_time=1.0)
        self.wait(2.5)
        self.play(Create(prod[0]), Write(prod[1]), run_time=1.0)
        self.wait(2.5)

        # State 2 — the experiment is kept as a record
        record = card("committed as a record: 43aa5cc\nsplit · prompts v2 + v3 · 3 run reports",
                      "slate", 8.0, 0.95, font_size=14).move_to([0, -0.2, 0])
        self.play(Create(record[0]), Write(record[1]), run_time=1.0)
        self.wait(2.0)

        # State 3 — the real limit
        limit = card("the real limit: 4 broad labels in 50", "gold", 6.4, 0.7,
                     font_size=15, text_color="ink").move_to([0, -1.3, 0])
        self.play(Create(limit[0]), Write(limit[1]), run_time=1.0)
        self.play(Indicate(limit, color=PALETTE["gold"]), run_time=1.0)
        self.wait(4.0)

        bottom = Text("next: label more broad + offensive claims",
                      color=PALETTE["slate"], font_size=15, font=BODY_FONT).to_edge(DOWN, buff=0.7)
        self.play(Write(bottom), run_time=1.0)
        self.wait(3.0)
        self.play(Indicate(bottom, color=PALETTE["gold"]), run_time=1.0)
        self.wait(2.49)
