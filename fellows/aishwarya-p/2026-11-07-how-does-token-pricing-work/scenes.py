"""
Manim scenes for how-does-token-pricing-work
B01_WhatIsAToken       — text splits into tokens; frequent pairs merge into vocabulary; common vs rare words; OpenAI rule of thumb
B02_InputAndOutput     — what counts as input and output; reasoning billed as output; tokenizers count differently
B03_WhyOutputCostsMore — 1 : 5 on Anthropic's current Claude models; read in one parallel pass, write one pass per token
B04_EstimatingCost     — generic units: 2,000 in + 500 out -> 2,000 + 2,500 units; output 20% of tokens, ~56% of cost; discounts

Sources (see PEDAGOGY.md / FACTCHECK.md): OpenAI help "What are tokens" (≈4 characters, ≈3/4 word, English);
Sennrich et al. 2016 (byte pair encoding); Anthropic API docs (reasoning billed as output; newer tokenizer
~1–1.35x tokens; count_tokens); Anthropic pricing page, Nov 2026 (output 5x input; batch 50%; cache reads at
a fraction); inference literature (prefill parallel, decode one token at a time).
Token splits shown are illustrative and labelled so. B04 uses generic units: no dollar prices, no model names.

Each scene is paced to its measured narration (mp3/timings.json); finish() pads to the beat length.
Scene classes subclass Scene directly, because run.sh finds scenes by matching that class pattern.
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


def make_title(text, font_size=26):
    t = Text(text, color=PALETTE["ink"], font_size=font_size, font=BODY_FONT)
    t.to_edge(UP, buff=0.75)
    t.move_to([0, t.get_y(), 0])
    return t


def card(text, color, width, height=0.8, font_size=18, text_color=None):
    box = RoundedRectangle(
        corner_radius=0.1, width=width, height=height,
        fill_color=PALETTE[color], fill_opacity=0.1,
        stroke_color=PALETTE[color], stroke_width=2
    )
    label = Text(text, color=PALETTE[text_color or color], font_size=font_size,
                 font=BODY_FONT, line_spacing=1.2).move_to(box.get_center())
    return VGroup(box, label)


def chip(text, color, font_size=22, pad=0.18):
    label = Text(text, color=PALETTE[color], font_size=font_size, font=BODY_FONT)
    box = RoundedRectangle(corner_radius=0.08, width=label.width + 2 * pad,
                           height=label.height + 2 * pad,
                           fill_color=PALETTE[color], fill_opacity=0.1,
                           stroke_color=PALETTE[color], stroke_width=2)
    label.move_to(box.get_center())
    return VGroup(box, label)


def label(text, color="ink", font_size=18):
    return Text(text, color=PALETTE[color], font_size=font_size, font=BODY_FONT)


def arrow(a_point, b_point, color="ink"):
    return Arrow(a_point, b_point, buff=0.1, color=PALETTE[color], stroke_width=3)


# --- pacing helpers (plain functions, so every scene stays a direct Scene subclass)
def _tick(scene, seconds):
    scene._t = getattr(scene, "_t", 0.0) + seconds


def p(scene, *anims, run_time=1.0):
    scene.play(*anims, run_time=run_time)
    _tick(scene, run_time)


def w(scene, seconds):
    scene.wait(seconds)
    _tick(scene, seconds)


def show(scene, c, run_time=0.9):
    p(scene, Create(c[0]), Write(c[1]), run_time=run_time)


def finish(scene):
    rest = scene.BEAT_SECONDS - getattr(scene, "_t", 0.0)
    scene.wait(max(rest, 0.5))


TOKEN_COLORS = ["teal", "slate", "crimson", "teal", "slate", "crimson", "teal"]


class B01_WhatIsAToken(Scene):
    BEAT_SECONDS = 26.56

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("What is a token?")
        self.add(title)
        w(self, 2.6)

        # State 1 — a sentence becomes chunks (illustrative split)
        words = ["Tokens", " are", " un", "believ", "ably", " useful", "."]
        chips = VGroup(*[chip(t.replace(" ", "·"), TOKEN_COLORS[i % 7], font_size=24)
                         for i, t in enumerate(words)]).arrange(RIGHT, buff=0.12).move_to([0, 2.0, 0])
        whole = label("Tokens are unbelievably useful.", "ink", 26).move_to([0, 2.0, 0])
        p(self, Write(whole), run_time=1.0)
        w(self, 0.6)
        p(self, ReplacementTransform(whole, chips), run_time=1.2)
        note = label("a word · part of a word · a space (·) · punctuation   (illustrative split)", "slate", 16)
        note.next_to(chips, DOWN, buff=0.3)
        p(self, Write(note), run_time=0.8)
        w(self, 1.4)

        # State 2 — a vocabulary built by merging frequent pairs
        head = label("vocabulary: usually built by merging", "ink", 18).move_to([-3.4, 0.2, 0])
        head2 = label("the most frequent pairs", "ink", 18).next_to(head, DOWN, buff=0.12)
        pair = VGroup(chip("t", "teal"), chip("h", "teal"), chip("e", "teal")).arrange(RIGHT, buff=0.15).move_to([-3.4, -1.0, 0])
        p(self, Write(head), Write(head2), run_time=0.8)
        p(self, LaggedStart(*[FadeIn(c) for c in pair], lag_ratio=0.3), run_time=0.8)
        first_two = VGroup(pair[0], pair[1])
        th = chip("th", "slate").move_to(first_two.get_center())
        p(self, ReplacementTransform(first_two, th), run_time=0.8)
        the = chip("the", "crimson").move_to(VGroup(th, pair[2]).get_center())
        p(self, ReplacementTransform(VGroup(th, pair[2]), the), run_time=0.8)
        w(self, 1.4)

        # State 3 — common word one token, rare word several
        common = VGroup(label("common:", "ink", 18), chip("·the", "teal")).arrange(RIGHT, buff=0.3)
        rare = VGroup(label("rare:", "ink", 18),
                      VGroup(chip("·un", "slate"), chip("believ", "crimson"), chip("ably", "teal")).arrange(RIGHT, buff=0.1)
                      ).arrange(RIGHT, buff=0.3)
        common.move_to([0.4 + common.width / 2, 0.0, 0])
        rare.move_to([0.4 + rare.width / 2, -1.0, 0])
        p(self, FadeIn(common), run_time=0.7)
        w(self, 1.0)
        p(self, FadeIn(rare), run_time=0.8)
        w(self, 1.6)

        # State 4 — OpenAI's English rule of thumb
        rule = card("English: 1 token ≈ 4 characters ≈ ¾ of a word\nOpenAI's rule of thumb (an estimate)",
                    "gold", 11.6, 1.2, font_size=20, text_color="ink").move_to([0, -2.6, 0])
        show(self, rule, run_time=1.0)
        p(self, Indicate(rule, color=PALETTE["gold"]), run_time=1.0)
        finish(self)


class B02_InputAndOutput(Scene):
    BEAT_SECONDS = 33.64

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Every request has two counts")
        self.add(title)
        w(self, 1.6)

        # State 1 — input: everything you send
        srcs = VGroup(*[card(t, "teal", 3.4, 0.6, font_size=18)
                        for t in ("system prompt", "conversation so far", "files")]
                      ).arrange(DOWN, buff=0.15).move_to([-4.4, 1.4, 0])
        incount = card("input\ntokens", "teal", 2.2, 1.3, font_size=20).move_to([-1.3, 1.4, 0])
        for s in srcs:
            show(self, s, run_time=0.6)
        p(self, *[GrowArrow(arrow(s.get_right(), incount.get_left() + UP * (0.4 - 0.4 * i))) for i, s in enumerate(srcs)],
          run_time=0.6)
        show(self, incount, run_time=0.7)
        w(self, 2.6)

        # State 2 — output: everything written back, reasoning included
        outs = VGroup(card("the reply", "crimson", 3.4, 0.6, font_size=18),
                      card("reasoning\n(if the model reasons)", "crimson", 3.4, 0.95, font_size=17)
                      ).arrange(DOWN, buff=0.15).move_to([4.4, 1.4, 0])
        outcount = card("output\ntokens", "crimson", 2.2, 1.3, font_size=20).move_to([1.3, 1.4, 0])
        show(self, outcount, run_time=0.7)
        for i, o in enumerate(outs):
            p(self, GrowArrow(arrow(o.get_left(), outcount.get_right() + UP * (0.3 - 0.6 * i), "crimson")), run_time=0.4)
            show(self, o, run_time=0.7)
        billed = label("billed as output", "crimson", 16).next_to(outs, DOWN, buff=0.15)
        p(self, Write(billed), run_time=0.6)
        w(self, 3.4)

        # State 3 — tokenizers count the same text differently
        same = card("the same\ntext", "slate", 2.6, 1.1, font_size=18).move_to([-4.6, -1.3, 0])
        tok_a = card("tokenizer A:  100 tokens", "slate", 5.0, 0.6, font_size=18).move_to([0.3, -0.85, 0])
        tok_b = card("newer tokenizer:  up to 135", "slate", 5.0, 0.6, font_size=18).move_to([0.3, -1.75, 0])
        show(self, same, run_time=0.7)
        p(self, GrowArrow(arrow(same.get_right(), tok_a.get_left())),
          GrowArrow(arrow(same.get_right(), tok_b.get_left())), run_time=0.6)
        show(self, tok_a, run_time=0.6)
        show(self, tok_b, run_time=0.6)
        src = label("Anthropic:\nup to 35% more", "crimson", 18).move_to([4.7, -1.3, 0])
        p(self, Write(src), run_time=0.7)
        w(self, 3.6)

        # State 4 — count with the model you'll use
        tip = card("count with the model you'll actually use:  tokenizer tools · counting endpoints",
                   "gold", 12.0, 0.75, font_size=18, text_color="ink").move_to([0, -2.95, 0])
        show(self, tip, run_time=1.0)
        finish(self)


class B03_WhyOutputCostsMore(Scene):
    BEAT_SECONDS = 29.99

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Why output costs more")
        self.add(title)

        # State 1 — the price ratio
        x0 = -3.6
        in_lbl = label("input", "teal", 20).move_to([x0 - 1.2, 2.0, 0])
        out_lbl = label("output", "crimson", 20).move_to([x0 - 1.2, 1.3, 0])
        in_bar = Rectangle(width=1.6, height=0.45, fill_color=PALETTE["teal"], fill_opacity=0.85,
                           stroke_width=0).move_to([x0 + 0.8, 2.0, 0])
        out_bar = Rectangle(width=8.0, height=0.45, fill_color=PALETTE["crimson"], fill_opacity=0.85,
                            stroke_width=0).move_to([x0 + 4.0, 1.3, 0])
        in_n = label("1", "ink", 20).next_to(in_bar, RIGHT, buff=0.2)
        out_n = label("5", "ink", 20).next_to(out_bar, RIGHT, buff=0.2)
        p(self, Write(in_lbl), GrowFromEdge(in_bar, LEFT), Write(in_n), run_time=0.9)
        p(self, Write(out_lbl), GrowFromEdge(out_bar, LEFT), Write(out_n), run_time=1.2)
        scope = label("per token, on Anthropic's current Claude models", "slate", 16).move_to([1.0, 0.75, 0])
        p(self, Write(scope), run_time=0.8)
        w(self, 4.4)

        # State 2 — reading: the whole prompt in one parallel pass
        read_lbl = label("read the prompt:", "teal", 20).move_to([-4.3, -0.3, 0])
        prompt = VGroup(*[chip(t, "teal", font_size=20) for t in ("Explain", "·token", "·pricing", "·in", "·one", "·line")]
                        ).arrange(RIGHT, buff=0.1).move_to([1.6, -0.3, 0])
        p(self, Write(read_lbl), run_time=0.6)
        p(self, *[FadeIn(c) for c in prompt], run_time=0.8)
        p(self, *[Indicate(c, color=PALETTE["teal"]) for c in prompt], run_time=0.9)
        one = label("one parallel pass", "teal", 18).next_to(prompt, DOWN, buff=0.2)
        p(self, Write(one), run_time=0.6)
        w(self, 1.2)

        # State 3 — writing: one token at a time, a pass for each
        write_lbl = label("write the answer:", "crimson", 20).move_to([-4.3, -1.75, 0])
        p(self, Write(write_lbl), run_time=0.6)
        words = ("You", "·pay", "·per", "·token", ".")
        x = -1.6
        passes = VGroup()
        for i, t in enumerate(words):
            c = chip(t, "crimson", font_size=20)
            c.move_to([x + c.width / 2, -1.75, 0])
            n = label(f"pass {i + 1}", "crimson", 14).next_to(c, DOWN, buff=0.15)
            p(self, FadeIn(c, shift=RIGHT * 0.2), Write(n), run_time=0.75)
            passes.add(VGroup(c, n))
            x += c.width + 0.25
        w(self, 2.0)

        # State 4 — the consequence, and the caveat
        note = card("more computing time per output token\nproviders don't publish their cost formulas",
                    "gold", 11.0, 0.9, font_size=18, text_color="ink").move_to([0, -2.9, 0])
        show(self, note, run_time=1.0)
        finish(self)


class B04_EstimatingCost(Scene):
    BEAT_SECONDS = 38.24

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Estimating the cost (in units)")
        self.add(title)

        # State 1 — the unit prices
        tag_in = card("input: 1 unit per token", "teal", 5.4, 0.7, font_size=20).move_to([-3.0, 2.15, 0])
        tag_out = card("output: 5 units per token", "crimson", 5.4, 0.7, font_size=20).move_to([3.0, 2.15, 0])
        w(self, 0.8)
        show(self, tag_in, run_time=0.8)
        show(self, tag_out, run_time=0.8)
        w(self, 2.0)

        # State 2 — tokens: 2,000 in, 500 out
        L, W = -5.6, 10.0
        t_in = Rectangle(width=W * 2000 / 2500, height=0.6, fill_color=PALETTE["teal"], fill_opacity=0.85, stroke_width=0)
        t_out = Rectangle(width=W * 500 / 2500, height=0.6, fill_color=PALETTE["crimson"], fill_opacity=0.85, stroke_width=0)
        t_in.move_to([L + t_in.width / 2, 0.75, 0])
        t_out.move_to([L + t_in.width + t_out.width / 2, 0.75, 0])
        t_cap = label("tokens:  2,000 input + 500 output", "ink", 18).move_to([L, 1.35, 0], aligned_edge=LEFT)
        t_pct = label("20%", "crimson", 20).next_to(t_out, RIGHT, buff=0.2)
        p(self, Write(t_cap), run_time=0.7)
        p(self, GrowFromEdge(t_in, LEFT), run_time=0.8)
        p(self, GrowFromEdge(t_out, LEFT), Write(t_pct), run_time=0.7)
        w(self, 2.6)

        # State 3 — cost: 2,000 + 2,500 units
        c_in = Rectangle(width=W * 2000 / 4500, height=0.6, fill_color=PALETTE["teal"], fill_opacity=0.85, stroke_width=0)
        c_out = Rectangle(width=W * 2500 / 4500, height=0.6, fill_color=PALETTE["crimson"], fill_opacity=0.85, stroke_width=0)
        c_in.move_to([L + c_in.width / 2, -0.65, 0])
        c_out.move_to([L + c_in.width + c_out.width / 2, -0.65, 0])
        c_cap = label("cost:  2,000 units + 2,500 units", "ink", 18).move_to([L, -0.05, 0], aligned_edge=LEFT)
        c_pct = label("56%", "crimson", 20).next_to(c_out, RIGHT, buff=0.2)
        p(self, Write(c_cap), run_time=0.7)
        p(self, TransformFromCopy(t_in, c_in), run_time=0.8)
        p(self, TransformFromCopy(t_out, c_out), Write(c_pct), run_time=1.0)
        w(self, 1.0)
        punch = label("a fifth of the tokens, more than half the cost", "crimson", 20).move_to([0, -1.35, 0])
        p(self, Write(punch), run_time=0.9)
        w(self, 2.4)

        # State 4 — to a real bill
        bill = card("real bill = units × your provider's price per unit × number of runs",
                    "slate", 12.0, 0.7, font_size=18).move_to([0, -2.05, 0])
        show(self, bill, run_time=0.9)
        w(self, 3.6)

        # State 5 — two discounts
        cache = card("prompt caching: a repeated prefix\nat a fraction of the input price", "sage", 5.8, 0.85,
                     font_size=17, text_color="teal").move_to([-3.1, -2.95, 0])
        batch = card("batch: half price,\nif you can wait", "gold", 5.8, 0.85,
                     font_size=17, text_color="ink").move_to([3.1, -2.95, 0])
        show(self, cache, run_time=0.9)
        w(self, 2.6)
        show(self, batch, run_time=0.9)
        finish(self)
