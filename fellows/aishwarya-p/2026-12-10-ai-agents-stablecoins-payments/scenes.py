"""
Manim scenes for ai-agents-stablecoins-payments
B01_BankRailsVsAgent   — bank payments are built around a person: two proofs, a business day; card fees vs sub-cent payments
B02_WhatIsAStablecoin  — a dollar token; Circle's reserves (cash + equivalents, mostly short-term Treasuries); monthly check; GENIUS Act
B03_WhyAgentsPreferThem — programmable, fast, auditable; the catch: final, no chargeback
B04_RealExamples       — x402 (Coinbase, May 2025, Circle a launch partner, mostly USDC); XRP Ledger (XRP or RLUSD); t54 Labs' figures
B05_WhoIsLiable        — rules written for people; often no chargeback; the ledger proves what, not who should have stopped it

Sources (see PEDAGOGY.md / FACTCHECK.md): Circle GENIUS Act page (reserves, monthly Big Four
assurances); Gibson Dunn / EY July 2025 GENIUS Act briefings; Cointelegraph and PaymentExpert,
May 2025 (x402 launch, Circle); Decrypt / The Block (402 flow, USDC); xrpl.org x402 docs (XRP or
RLUSD, T54 facilitator); Bitcoin.com 30 Nov 2026 quoting t54 Labs (16.4M payments, over $125,000);
Venable Dec 2026 and Fenwick (authorization and liability unresolved).
No fee, price or rate figure appears on screen that is not in those sources.

Each scene is paced to its measured narration (mp3/timings.json); `finish()` pads to the beat length.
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


def make_title(line1, line2=None, font_size=22):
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


def label(text, color="ink", font_size=14):
    return Text(text, color=PALETTE[color], font_size=font_size, font=BODY_FONT)


# Pacing helpers: each scene keeps a running clock so its last wait lands on the
# measured narration length (BEAT_SECONDS). Plain functions, so every scene class
# stays a direct `(Scene)` subclass — run.sh discovers scenes by that pattern.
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


class B01_BankRailsVsAgent(Scene):
    BEAT_SECONDS = 19.78

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Bank payments are built", "around a person")
        self.add(title)

        # State 1 — the agent at the start of a payment path
        agent = card("AI agent", "slate", 2.0, 0.8, font_size=16).move_to([-5.0, 0.9, 0])
        show(self, agent, run_time=0.8)
        w(self, 3.2)

        # State 2 — gate 1: two proofs (EU card payments)
        gate1 = card("EU card payment\ntwo proofs:\npassword + phone", "teal", 3.1, 1.3, font_size=14).move_to([-1.4, 0.9, 0])
        a1 = Arrow(agent.get_right(), gate1.get_left(), buff=0.1, color=PALETTE["ink"], stroke_width=2)
        p(self, GrowArrow(a1), run_time=0.4)
        show(self, gate1, run_time=0.9)
        w(self, 3.6)

        # State 3 — gate 2: settlement time (US bank transfer)
        gate2 = card("US bank transfer\nsettles in\na business day", "teal", 3.1, 1.3, font_size=14).move_to([2.6, 0.9, 0])
        a2 = Arrow(gate1.get_right(), gate2.get_left(), buff=0.1, color=PALETTE["ink"], stroke_width=2)
        p(self, GrowArrow(a2), run_time=0.4)
        show(self, gate2, run_time=0.9)
        w(self, 1.5)

        # State 4 — the agent stalls: no phone, can't wait
        no_phone = label("no phone", "crimson", 15).next_to(gate1, DOWN, buff=0.2)
        no_wait = label("can't wait", "crimson", 15).next_to(gate2, DOWN, buff=0.2)
        p(self, Write(no_phone), Indicate(gate1, color=PALETTE["crimson"]), run_time=0.8)
        p(self, Write(no_wait), Indicate(gate2, color=PALETTE["crimson"]), run_time=0.8)
        w(self, 0.8)

        # State 5 — card fee vs a fraction-of-a-cent payment
        fee_bar = Rectangle(width=5.0, height=0.45, fill_color=PALETTE["crimson"],
                            fill_opacity=0.85, stroke_width=0).move_to([0.7, -1.7, 0])
        pay_bar = Rectangle(width=0.06, height=0.45, fill_color=PALETTE["teal"],
                            fill_opacity=0.95, stroke_width=0).move_to([-1.77, -2.5, 0])
        fee_lbl = label("card fee", "ink", 14).next_to(fee_bar, LEFT, buff=0.3)
        pay_lbl = label("payment: a fraction of a cent", "ink", 14).next_to(pay_bar, RIGHT, buff=0.3)
        p(self, GrowFromEdge(fee_bar, LEFT), Write(fee_lbl), run_time=0.9)
        p(self, FadeIn(pay_bar), Write(pay_lbl), run_time=0.8)
        verdict = label("impractical", "crimson", 16).next_to(fee_bar, RIGHT, buff=0.3)
        p(self, Write(verdict), run_time=0.6)
        finish(self)


class B02_WhatIsAStablecoin(Scene):
    BEAT_SECONDS = 28.05

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("What is a", "stablecoin?")
        self.add(title)

        # State 1 — a token on a blockchain, pegged to one dollar
        token = Circle(radius=0.85, color=PALETTE["teal"], stroke_width=3,
                       fill_color=PALETTE["teal"], fill_opacity=0.1).move_to([-3.6, 0.7, 0])
        tok_txt = label("1 token", "teal", 16).move_to(token.get_center())
        chain = VGroup(*[
            Square(side_length=0.5, color=PALETTE["slate"], stroke_width=1.5) for _ in range(5)
        ]).arrange(RIGHT, buff=0.15).move_to([-3.6, -1.0, 0])
        chain_lbl = label("on a blockchain", "slate", 13).next_to(chain, DOWN, buff=0.15)
        p(self, Create(token), Write(tok_txt), run_time=0.9)
        p(self, LaggedStart(*[Create(s) for s in chain], lag_ratio=0.2), Write(chain_lbl), run_time=1.0)
        peg = label("= $1", "ink", 22).next_to(token, RIGHT, buff=0.3)
        p(self, Write(peg), run_time=0.6)
        w(self, 3.0)

        # State 2 — USDC, issued by Circle
        usdc = label("USDC · issued by Circle", "teal", 15).next_to(token, UP, buff=0.25)
        p(self, Transform(tok_txt, label("1 USDC", "teal", 16).move_to(token.get_center())),
               Write(usdc), run_time=0.9)
        w(self, 2.2)

        # State 3 — what Circle says backs it
        says = label("Circle says USDC is backed by:", "ink", 14).move_to([2.6, 2.0, 0])
        cash = card("cash", "sage", 4.6, 0.6, font_size=15, text_color="teal").move_to([2.6, 1.3, 0])
        equiv = card("cash equivalents\nmostly short-term US Treasuries", "slate", 4.6, 0.95, font_size=14).move_to([2.6, 0.35, 0])
        link = Arrow(peg.get_right(), equiv.get_left(), buff=0.15, color=PALETTE["ink"], stroke_width=2)
        p(self, Write(says), run_time=0.6)
        show(self, cash, run_time=0.7)
        show(self, equiv, run_time=0.9)
        p(self, GrowArrow(link), run_time=0.5)
        w(self, 2.4)

        # State 4 — checked every month
        check = card("checked every month\nby a Big Four accounting firm", "teal", 4.6, 0.95, font_size=14).move_to([2.6, -0.85, 0])
        show(self, check, run_time=0.9)
        w(self, 3.0)

        # State 5 — the law: fully backed
        law = card("GENIUS Act · US federal law · July 2025\npayment stablecoins must be fully backed",
                   "gold", 9.0, 1.0, font_size=15, text_color="ink").move_to([0, -2.4, 0])
        show(self, law, run_time=1.0)
        p(self, Indicate(law, color=PALETTE["gold"]), run_time=1.0)
        finish(self)


class B03_WhyAgentsPreferThem(Scene):
    BEAT_SECONDS = 33.85

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Why agents", "prefer them")
        self.add(title)

        xs = [-4.1, 0.0, 4.1]
        heads = [label(t, "teal", 18) for t in ("programmable", "fast", "auditable")]
        for h, x in zip(heads, xs):
            h.move_to([x, 1.9, 0])
        w(self, 2.0)

        # State 1 — programmable: a key, and a rule in code
        p(self, Write(heads[0]), run_time=0.6)
        key = card("wallet key\nheld by the agent", "slate", 3.5, 0.9, font_size=14).move_to([xs[0], 0.95, 0])
        rule = card("rule (code):\nmax per payment\nno person needed", "teal", 3.5, 1.2, font_size=14).move_to([xs[0], -0.3, 0])
        show(self, key, run_time=0.8)
        p(self, GrowArrow(Arrow(key.get_bottom(), rule.get_top(), buff=0.05, color=PALETTE["ink"], stroke_width=2)), run_time=0.4)
        show(self, rule, run_time=0.8)
        w(self, 6.4)

        # State 2 — fast: seconds, any time, tiny fee
        p(self, Write(heads[1]), run_time=0.6)
        clock = Circle(radius=0.5, color=PALETTE["teal"], stroke_width=2.5).move_to([xs[1], 0.85, 0])
        hand = Line(clock.get_center(), clock.get_center() + UP * 0.4, color=PALETTE["teal"], stroke_width=3)
        p(self, Create(clock), Create(hand), run_time=0.6)
        p(self, Rotate(hand, angle=-PI, about_point=clock.get_center()), run_time=1.0)
        fast = card("settles in seconds\nany time of day\nfee: can be a\nfraction of a cent", "teal", 3.5, 1.5, font_size=14).move_to([xs[1], -0.55, 0])
        show(self, fast, run_time=0.9)
        w(self, 4.0)

        # State 3 — auditable: rows land on a public ledger
        p(self, Write(heads[2]), run_time=0.6)
        rows = VGroup(*[
            card(t, "slate", 3.5, 0.45, font_size=13)
            for t in ("agent -> service · paid", "agent -> service · paid", "agent -> service · paid")
        ]).arrange(DOWN, buff=0.1).move_to([xs[2], 0.5, 0])
        for r in rows:
            show(self, r, run_time=0.45)
        pub = label("public ledger: anyone can check", "slate", 13).next_to(rows, DOWN, buff=0.2)
        p(self, Write(pub), run_time=0.6)
        w(self, 2.6)

        # State 4 — the catch: final, no chargeback
        catch = card("the catch: a confirmed payment is final\nno chargeback button",
                     "crimson", 8.4, 1.0, font_size=16).move_to([-0.6, -2.4, 0])
        show(self, catch, run_time=1.0)
        undo = card("undo", "slate", 1.4, 0.5, font_size=14).next_to(catch, RIGHT, buff=0.25)
        p(self, FadeIn(undo), run_time=0.4)
        p(self, undo.animate.set_opacity(0.25), run_time=0.6)
        finish(self)


class B04_RealExamples(Scene):
    BEAT_SECONDS = 26.18

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Real examples")
        self.add(title)

        # State 1 — x402: the handshake from the cold open
        x402 = card("x402\nCoinbase · May 2025", "teal", 4.6, 1.0, font_size=16).move_to([-3.1, 1.6, 0])
        show(self, x402, run_time=0.9)
        hs = VGroup(
            label("request   -> 402 Payment Required", "ink", 13),
            label("+ payment -> 200 OK", "ink", 13),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-3.1, 0.55, 0])
        p(self, Write(hs[0]), run_time=0.7)
        p(self, Write(hs[1]), run_time=0.6)
        partner = card("launch partner: Circle", "slate", 4.6, 0.55, font_size=14).move_to([-3.1, -0.35, 0])
        show(self, partner, run_time=0.7)
        w(self, 1.6)
        usdc = card("agents pay mostly in USDC", "sage", 4.6, 0.55, font_size=14, text_color="teal").move_to([-3.1, -1.05, 0])
        show(self, usdc, run_time=0.7)
        w(self, 1.2)

        # State 2 — the XRP Ledger
        divider = DashedLine([0, 2.2, 0], [0, -1.4, 0], color=PALETTE["slate"], stroke_width=1.5)
        xrpl = card("XRP Ledger\nXRP or RLUSD", "slate", 4.6, 1.0, font_size=16).move_to([3.1, 1.6, 0])
        rl = label("RLUSD: Ripple's stablecoin", "slate", 13).next_to(xrpl, DOWN, buff=0.2)
        p(self, Create(divider), run_time=0.4)
        show(self, xrpl, run_time=0.9)
        p(self, Write(rl), run_time=0.6)
        w(self, 1.8)

        # State 3 — t54 Labs' count, then the average
        count = label("1M payments", "teal", 22).move_to([3.1, 0.0, 0])
        p(self, FadeIn(count), run_time=0.4)
        for t in ("4M payments", "9M payments", "16M+ payments"):
            p(self, Transform(count, label(t, "teal", 22).move_to([3.1, 0.0, 0])), run_time=0.45)
        total = label("≈ $125K in total", "ink", 18).move_to([3.1, -0.7, 0])
        p(self, Write(total), run_time=0.7)
        w(self, 1.6)
        each = card("under 1¢ each, on average", "gold", 9.0, 0.8, font_size=17, text_color="ink").move_to([0, -2.2, 0])
        show(self, each, run_time=0.9)
        p(self, Indicate(each, color=PALETTE["gold"]), run_time=0.8)
        foot = label("t54 Labs' own figures (Nov 2026)", "slate", 13).next_to(each, DOWN, buff=0.2)
        p(self, Write(foot), run_time=0.6)
        finish(self)


class B05_WhoIsLiable(Scene):
    BEAT_SECONDS = 21.29

    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = make_title("Who is", "responsible?")
        self.add(title)

        # State 1 — a payment to the wrong party
        agent = card("agent", "slate", 1.8, 0.7, font_size=15).move_to([-4.4, 1.3, 0])
        wrong = card("wrong party", "crimson", 2.6, 0.7, font_size=15).move_to([-0.6, 1.3, 0])
        show(self, agent, run_time=0.6)
        p(self, GrowArrow(Arrow(agent.get_right(), wrong.get_left(), buff=0.1, color=PALETTE["crimson"], stroke_width=3)), run_time=0.5)
        show(self, wrong, run_time=0.6)
        w(self, 1.0)

        # State 2 — rules written for people; authorization unresolved
        rules = card("unauthorized-transfer rules:\nwritten for people", "teal", 4.6, 0.9, font_size=14).move_to([3.6, 1.3, 0])
        show(self, rules, run_time=0.8)
        q = card("agent has your credentials = authorized?  unresolved",
                 "slate", 9.6, 0.6, font_size=14).move_to([0, 0.25, 0])
        show(self, q, run_time=0.9)
        w(self, 2.6)

        # State 3 — often no chargeback; the ledger proves what was paid
        nocb = card("stablecoin: often no chargeback", "crimson", 4.6, 0.6, font_size=14).move_to([-2.5, -0.6, 0])
        proof = card("ledger: what was paid  proven", "teal", 4.6, 0.6, font_size=14).move_to([2.5, -0.6, 0])
        show(self, nocb, run_time=0.8)
        w(self, 1.0)
        show(self, proof, run_time=0.8)
        w(self, 1.2)

        # State 4 — three candidates, none settled
        cands = VGroup(*[
            card(t + "\n?", "slate", 3.0, 0.9, font_size=14)
            for t in ("you", "the agent's builder", "the service paid")
        ]).arrange(RIGHT, buff=0.35).move_to([0, -1.75, 0])
        ask = label("who should have stopped it?", "ink", 15).next_to(cands, DOWN, buff=0.25)
        p(self, Write(ask), run_time=0.7)
        for c in cands:
            show(self, c, run_time=0.5)
        opn = label("still open", "crimson", 16).next_to(ask, RIGHT, buff=0.4)
        p(self, Write(opn), run_time=0.6)
        finish(self)
