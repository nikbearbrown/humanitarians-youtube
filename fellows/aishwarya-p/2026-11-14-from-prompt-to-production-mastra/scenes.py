"""
Manim scenes for from-prompt-to-production-mastra
B01_TheAgent       — new Agent({ id, name, instructions, model }); generate returns text, toolCalls, usage
B02_Tools          — createTool with Zod schemas and execute; the model chooses, your code does the work
B03_Memory         — Memory on the agent, storage on Mastra; resource + thread; four kinds of memory
B04_Workflows      — createStep, createWorkflow .then .commit; createRun, run.start; an agent can be a step
B05_Observability  — new Mastra({ agents, workflows, storage, observability }); nested traces; where they go

Layout: a code card on the left (real Mastra v1 code, per NARRATION.md), the five-layer stack top right,
and a small diagram under it. A gold band behind the code follows the narration. The code card is dark (light code on slate).
Sources: Mastra v1 docs, read 2026-12-10 (see PEDAGOGY.md / FACTCHECK.md).
lookupStatus and issueRefund stand for the viewer's own code and are labelled that way.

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
    "paper":  "#FBF7F0",
    "code_bg": "#29335C",   # dark editor card (slate)
    "code_fg": "#F3EBDD",   # code text on the dark card
    "code_kw": "#A8C686",   # API names (sage)
    "code_cm": "#B9B3C9",   # comments
}

BODY_FONT = "Menlo"
CODE_X = -2.6          # centre of the code card
CODE_W = 7.1           # code card width
RIGHT_X = 3.75         # centre of the right-hand panel
RIGHT_W = 4.5          # right-hand panel width
LAYERS = ["agent", "tools", "memory", "workflows", "observability"]


def make_title(text, font_size=26):
    t = Text(text, color=PALETTE["ink"], font_size=font_size, font=BODY_FONT)
    t.to_edge(UP, buff=0.75)
    t.move_to([0, t.get_y(), 0])
    return t


def label(text, color="ink", font_size=18, max_w=None):
    t = Text(text, color=PALETTE[color], font_size=font_size, font=BODY_FONT)
    if max_w and t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


def card(text, color, width, height=0.6, font_size=18, text_color=None, fill=0.1):
    box = RoundedRectangle(
        corner_radius=0.1, width=width, height=height,
        fill_color=PALETTE[color], fill_opacity=fill,
        stroke_color=PALETTE[color], stroke_width=2
    )
    t = Text(text, color=PALETTE[text_color or color], font_size=font_size,
             font=BODY_FONT, line_spacing=1.1)
    margin = min(0.45, width * 0.09)
    if t.width > width - margin:
        t.scale_to_fit_width(width - margin)
    if t.height > height - 0.12:
        t.scale_to_fit_height(height - 0.12)
    t.move_to(box.get_center())
    return VGroup(box, t)


def arrow(a_point, b_point, color="ink"):
    return Arrow(a_point, b_point, buff=0.08, color=PALETTE[color], stroke_width=3,
                 max_tip_length_to_length_ratio=0.35)


# --- code card -----------------------------------------------------------------
def code_card(lines, keywords=(), font_size=16, top=2.5, max_h=5.75):
    """lines: list of strings (leading spaces = indentation). Returns (group, line_mobjects)."""
    cw = Text("M" * 20, font=BODY_FONT, font_size=font_size).width / 20
    rows = VGroup()
    for i, raw in enumerate(lines):
        body = raw.lstrip(" ")
        indent = len(raw) - len(body)
        color = "code_cm" if body.startswith("//") else "code_fg"
        t2c = {k: PALETTE["code_kw"] for k in keywords if k in body and color == "code_fg"}
        t = Text(body if body else ".", font=BODY_FONT, font_size=font_size,
                 color=PALETTE[color], t2c=t2c)
        if not body:
            t.set_opacity(0)
        t.indent = indent
        rows.add(t)
    inner_w, inner_h = CODE_W - 0.5, max_h - 0.45
    widest = max(t.width + t.indent * cw for t in rows)
    s = min(1.0, inner_w / widest)
    for t in rows:
        t.scale(s)
    pitch = min(0.42, max(0.3, inner_h / max(len(rows), 1)))
    if pitch * len(rows) > inner_h:
        pitch = inner_h / len(rows)
    for k, t in enumerate(rows):
        t.move_to(ORIGIN).shift(DOWN * k * pitch)
        t.align_to([t.indent * cw * s, 0, 0], LEFT)
    box = RoundedRectangle(corner_radius=0.12, width=CODE_W, height=rows.height + 0.45,
                           fill_color=PALETTE["code_bg"], fill_opacity=1.0,
                           stroke_color=PALETTE["code_bg"], stroke_width=2)
    box.move_to([CODE_X, top - box.height / 2, 0])
    rows.move_to(box.get_center()).align_to(box.get_left() + RIGHT * 0.25, LEFT)
    rows.set_z_index(3)
    return VGroup(box, rows), rows


def band(rows, i, j=None):
    """A gold band behind code lines i..j (no stroke, so nothing strikes the text)."""
    j = i if j is None else j
    sel = VGroup(*[rows[k] for k in range(i, j + 1)])
    gap = 0.06
    r = Rectangle(width=CODE_W - 0.2, height=sel.height + 2 * gap,
                  fill_color=PALETTE["gold"], fill_opacity=0.32, stroke_width=0)
    r.move_to([CODE_X, sel.get_center()[1], 0])
    r.set_z_index(1)
    return r


# --- the five-layer stack, top right ----------------------------------------------
def layer_stack(current):
    rows = VGroup()
    idx = LAYERS.index(current)
    for i, name in enumerate(LAYERS):
        if i < idx:
            c = card(name, "sage", RIGHT_W, 0.4, font_size=17, text_color="teal", fill=0.25)
        elif i == idx:
            c = card(name, "crimson", RIGHT_W, 0.4, font_size=17, text_color="ink", fill=0.22)
        else:
            c = card(name, "slate", RIGHT_W, 0.4, font_size=17, fill=0.0)
            c[0].set_stroke(opacity=0.35)
            c[1].set_opacity(0.55)
        rows.add(c)
    rows.arrange(DOWN, buff=0.08).move_to([RIGHT_X, 1.42, 0])
    return rows


# --- pacing helpers (plain functions, so every scene stays a direct Scene subclass)
def _tick(scene, seconds):
    scene._t = getattr(scene, "_t", 0.0) + seconds


def p(scene, *anims, run_time=1.0):
    scene.play(*anims, run_time=run_time)
    _tick(scene, run_time)


def w(scene, seconds):
    scene.wait(seconds)
    _tick(scene, seconds)


def show(scene, c, run_time=0.8):
    p(scene, Create(c[0]), Write(c[1]), run_time=run_time)


def until(scene, t):
    """wait until the beat clock reaches t seconds"""
    rest = t - getattr(scene, "_t", 0.0)
    if rest > 0.05:
        w(scene, rest)


def move_band(scene, cur, new, run_time=0.5):
    if cur is None:
        p(scene, FadeIn(new), run_time=run_time)
    else:
        p(scene, ReplacementTransform(cur, new), run_time=run_time)
    return new


def finish(scene):
    rest = scene.BEAT_SECONDS - getattr(scene, "_t", 0.0)
    scene.wait(max(rest, 0.5))


def setup(scene, title_text, layer):
    scene.camera.background_color = PALETTE["bg"]
    title = make_title(title_text)
    scene.add(title)
    stack = layer_stack(layer)
    p(scene, LaggedStart(*[FadeIn(r) for r in stack], lag_ratio=0.15), run_time=1.2)
    return stack


B01_CODE = [
    "import { Agent } from '@mastra/core/agent'",
    "",
    "export const supportAgent = new Agent({",
    "  id: 'support-agent',",
    "  name: 'Support Agent',",
    "  instructions: 'You answer questions about orders.',",
    "  model: 'anthropic/claude-sonnet-5-5',",
    "})",
    "",
    "const result = await supportAgent.generate(",
    "  'Where is order 1042?')",
    "console.log(result.text)",
]


class B01_TheAgent(Scene):
    BEAT_SECONDS = 23.47

    def construct(self):
        setup(self, "Layer by layer: the agent", "agent")
        until(self, 3.2)

        # Mastra 1.0
        v1 = card("Mastra 1.0 · January 2026", "gold", RIGHT_W, 0.6, font_size=18,
                  text_color="ink", fill=0.3).move_to([RIGHT_X, -0.35, 0])
        show(self, v1, run_time=0.8)
        until(self, 6.2)

        # the Agent: id, name, instructions, model
        code, rows = code_card(B01_CODE, keywords=("Agent", "generate"), font_size=17)
        p(self, FadeIn(code[0]), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.05), run_time=1.2)
        b = move_band(self, None, band(rows, 2, 7))
        until(self, 9.0)
        for i, t in ((3, 9.0), (4, 9.9), (5, 10.8), (6, 12.2)):
            until(self, t)
            b = move_band(self, b, band(rows, i), run_time=0.4)
        until(self, 14.4)

        # generate returns text, tool calls, usage
        b = move_band(self, b, band(rows, 9, 11))
        head = label("generate() returns", "ink", 18).move_to([RIGHT_X, -1.15, 0])
        chips = VGroup(card("text", "teal", 1.35, 0.55, font_size=18),
                       card("toolCalls", "teal", 1.5, 0.55, font_size=17),
                       card("usage", "teal", 1.35, 0.55, font_size=18)
                       ).arrange(RIGHT, buff=0.1).move_to([RIGHT_X, -1.75, 0])
        p(self, Write(head), run_time=0.6)
        p(self, LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.35), run_time=1.4)
        until(self, 19.6)

        # still the raw call, with a name
        same = card("still the raw call —\nnow with a name", "crimson", RIGHT_W, 0.95, font_size=18,
                    text_color="ink").move_to([RIGHT_X, -2.75, 0])
        show(self, same, run_time=0.9)
        finish(self)


B02_CODE = [
    "import { createTool } from '@mastra/core/tools'",
    "import { z } from 'zod'",
    "",
    "export const orderStatus = createTool({",
    "  id: 'order-status',",
    "  description: 'Look up the shipping status of an order',",
    "  inputSchema: z.object({ orderId: z.string() }),",
    "  outputSchema: z.object({ status: z.string() }),",
    "  execute: async ({ orderId }) =>",
    "    ({ status: await lookupStatus(orderId) }),",
    "})",
    "",
    "// on the agent:  tools: { orderStatus }",
    "// lookupStatus = your own code",
]


class B02_Tools(Scene):
    BEAT_SECONDS = 21.23

    def construct(self):
        setup(self, "Tools: letting it act", "tools")

        # a model can't check an order on its own
        ask = card("“Where is order 1042?”", "slate", RIGHT_W, 0.55, font_size=18).move_to([RIGHT_X, -0.3, 0])
        show(self, ask, run_time=0.8)
        until(self, 3.6)

        # createTool: id, description, schemas, execute
        code, rows = code_card(B02_CODE, keywords=("createTool", "z.object"), font_size=17)
        p(self, FadeIn(code[0]), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.05), run_time=1.2)
        b = None
        for (i, j), t in (((3, 3), 5.4), ((4, 4), 6.6), ((5, 5), 7.3), ((6, 7), 8.4), ((8, 9), 10.4)):
            until(self, t)
            b = move_band(self, b, band(rows, i, j), run_time=0.4)
        until(self, 11.8)

        # the model decides, your code does the work
        model = card("model reads description + schema", "teal", RIGHT_W, 0.55, font_size=17).move_to([RIGHT_X, -1.15, 0])
        tool = card("calls order-status { orderId }", "crimson", RIGHT_W, 0.55, font_size=17,
                    text_color="ink").move_to([RIGHT_X, -2.0, 0])
        yours = card("your code does the work", "slate", RIGHT_W, 0.55, font_size=17).move_to([RIGHT_X, -2.85, 0])
        b = move_band(self, b, band(rows, 5, 7))
        show(self, model, run_time=0.7)
        p(self, GrowArrow(arrow(model.get_bottom(), tool.get_top(), "teal")), run_time=0.4)
        show(self, tool, run_time=0.7)
        until(self, 15.4)
        b = move_band(self, b, band(rows, 8, 9))
        p(self, GrowArrow(arrow(tool.get_bottom(), yours.get_top(), "crimson")), run_time=0.4)
        show(self, yours, run_time=0.7)
        until(self, 18.2)

        # attached by name
        b = move_band(self, b, band(rows, 12))
        p(self, Indicate(rows[12], color=PALETTE["crimson"], scale_factor=1.05), run_time=1.0)
        finish(self)


B03_CODE = [
    "import { Memory } from '@mastra/memory'",
    "import { LibSQLStore } from '@mastra/libsql'",
    "",
    "// on the agent",
    "memory: new Memory({ options: { lastMessages: 20 } }),",
    "",
    "// on new Mastra({ ... })",
    "storage: new LibSQLStore({",
    "  id: 'mastra-storage', url: 'file:./mastra.db' }),",
    "",
    "const agent = mastra.getAgentById('support-agent')",
    "await agent.generate('Any update?', {",
    "  memory: {",
    "    resource: 'user-123',",
    "    thread: 'order-1042',",
    "  },",
    "})",
]


class B03_Memory(Scene):
    BEAT_SECONDS = 24.55

    def construct(self):
        setup(self, "Memory: remembering across calls", "memory")

        code, rows = code_card(B03_CODE, keywords=("Memory", "LibSQLStore"), font_size=17)
        blank = card("each call starts from nothing", "slate", RIGHT_W, 0.55, font_size=17).move_to([RIGHT_X, -0.3, 0])
        show(self, blank, run_time=0.8)
        until(self, 3.4)

        # Memory on the agent, storage on Mastra
        p(self, FadeIn(code[0]), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.04), run_time=1.2)
        b = move_band(self, None, band(rows, 3, 4))
        until(self, 6.6)
        b = move_band(self, b, band(rows, 6, 8))
        until(self, 10.2)

        # resource and thread
        b = move_band(self, b, band(rows, 12, 15))
        outer = RoundedRectangle(corner_radius=0.1, width=RIGHT_W, height=1.55,
                                 fill_color=PALETTE["teal"], fill_opacity=0.08,
                                 stroke_color=PALETTE["teal"], stroke_width=2).move_to([RIGHT_X, -1.1, 0])
        o_lbl = label("resource: user-123 · the user", "teal", 16, max_w=RIGHT_W - 0.4).move_to([RIGHT_X, -0.55, 0])
        inner = card("thread: order-1042\n(the conversation)", "crimson", RIGHT_W - 0.4, 0.8, font_size=16,
                     text_color="ink").move_to([RIGHT_X, -1.42, 0])
        p(self, FadeOut(blank), Create(outer), Write(o_lbl), run_time=0.9)
        until(self, 13.4)
        show(self, inner, run_time=0.8)
        until(self, 16.2)

        # four kinds of memory
        b = move_band(self, b, band(rows, 4))
        kinds = VGroup(
            card("message history\n(default)", "sage", 2.2, 0.7, font_size=15, text_color="teal", fill=0.3),
            card("working memory", "slate", 2.2, 0.7, font_size=15),
            card("semantic recall", "slate", 2.2, 0.7, font_size=15),
            card("observational\nmemory", "slate", 2.2, 0.7, font_size=15),
        ).arrange_in_grid(rows=2, cols=2, buff=(0.1, 0.08)).move_to([RIGHT_X, -2.58, 0])
        show(self, kinds[0], run_time=0.8)
        until(self, 19.0)
        for k, t in ((1, 19.0), (2, 20.4), (3, 22.2)):
            until(self, t)
            show(self, kinds[k], run_time=0.6)
        finish(self)


B04_CODE = [
    "import { createStep, createWorkflow }",
    "  from '@mastra/core/workflows'",
    "",
    "const checkOrder = createStep({",
    "  id: 'check-order',",
    "  inputSchema: z.object({ orderId: z.string() }),",
    "  outputSchema: z.object({ status: z.string() }),",
    "  execute: async ({ inputData }) =>",
    "    ({ status: await lookupStatus(inputData.orderId) }),",
    "})",
    "",
    "export const refundFlow = createWorkflow({",
    "  id: 'refund-flow', inputSchema, outputSchema })",
    "  .then(checkOrder)",
    "  .then(issueRefund)   // your code, as a step",
    "  .commit()",
    "",
    "const run = await refundFlow.createRun()",
    "await run.start({ inputData: { orderId: '1042' } })",
]


class B04_Workflows(Scene):
    BEAT_SECONDS = 22.70

    def construct(self):
        setup(self, "Workflows: steps in a fixed order", "workflows")

        # check before paying: the order is fixed
        check = card("1  check the order", "teal", RIGHT_W, 0.55, font_size=18).move_to([RIGHT_X, -0.3, 0])
        pay = card("2  issue the refund", "crimson", RIGHT_W, 0.55, font_size=18,
                   text_color="ink").move_to([RIGHT_X, -1.3, 0])
        show(self, check, run_time=0.7)
        until(self, 3.4)
        p(self, GrowArrow(arrow(check.get_bottom(), pay.get_top(), "ink")), run_time=0.4)
        show(self, pay, run_time=0.7)
        until(self, 6.4)
        fixed = label("the order is fixed by code", "slate", 17, max_w=RIGHT_W - 0.2).move_to([RIGHT_X, -1.95, 0])
        p(self, Write(fixed), run_time=0.8)
        until(self, 7.8)

        # createStep with schemas
        code, rows = code_card(B04_CODE, keywords=("createStep", "createWorkflow"), font_size=17)
        p(self, FadeIn(code[0]), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.04), run_time=1.2)
        b = move_band(self, None, band(rows, 3, 9))
        until(self, 11.0)
        b = move_band(self, b, band(rows, 5, 6), run_time=0.4)
        until(self, 12.6)

        # createWorkflow .then .then .commit
        b = move_band(self, b, band(rows, 11, 14))
        until(self, 15.0)
        b = move_band(self, b, band(rows, 15), run_time=0.4)
        commit = card("commit: the chain is sealed", "gold", RIGHT_W, 0.5, font_size=16,
                      text_color="ink", fill=0.3).move_to([RIGHT_X, -2.5, 0])
        show(self, commit, run_time=0.6)
        until(self, 17.2)

        # createRun, run.start
        b = move_band(self, b, band(rows, 17, 18))
        p(self, Indicate(check, color=PALETTE["teal"], scale_factor=1.04), run_time=0.8)
        p(self, Indicate(pay, color=PALETTE["crimson"], scale_factor=1.04), run_time=0.8)
        until(self, 21.0)

        # an agent can be a step
        agent = card("an agent can be a step too", "slate", RIGHT_W, 0.5, font_size=16).move_to([RIGHT_X, -3.1, 0])
        show(self, agent, run_time=0.7)
        finish(self)


B05_CODE = [
    "import { Mastra } from '@mastra/core'",
    "import { Observability, MastraStorageExporter }",
    "  from '@mastra/observability'",
    "",
    "export const mastra = new Mastra({",
    "  agents: { supportAgent },",
    "  workflows: { refundFlow },",
    "  storage: new LibSQLStore({ id: 'mastra-storage',",
    "    url: 'file:./mastra.db' }),",
    "  observability: new Observability({",
    "    configs: {",
    "      default: {",
    "        serviceName: 'support',",
    "        exporters: [new MastraStorageExporter()],",
    "      },",
    "    },",
    "  }),",
    "})",
]

TRACE = [
    (0, "agent run · support-agent", "crimson", 4.3),
    (1, "model call", "teal", 2.6),
    (1, "tool · order-status", "teal", 3.3),
    (1, "memory", "teal", 2.0),
    (0, "workflow · refund-flow", "crimson", 4.3),
    (1, "step · check-order", "slate", 3.3),
    (1, "step · issue-refund", "slate", 3.3),
]


class B05_Observability(Scene):
    BEAT_SECONDS = 26.28

    def construct(self):
        setup(self, "Observability: seeing what happened", "observability")
        code, rows = code_card(B05_CODE, keywords=("Mastra", "Observability"), font_size=17)
        p(self, FadeIn(code[0]), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.03), run_time=1.0)
        why = card("wrong answer — why?", "crimson", RIGHT_W, 0.5, font_size=17,
                   text_color="ink").move_to([RIGHT_X, -0.25, 0])
        show(self, why, run_time=0.7)
        until(self, 3.6)

        # nested traces
        x_left = RIGHT_X - RIGHT_W / 2
        rows_t = VGroup()
        for k, (depth, text, color, width) in enumerate(TRACE):
            c = card(text, color, width, 0.32, font_size=14, text_color="ink", fill=0.18)
            c.move_to([x_left + depth * 0.25 + width / 2, -0.12 - 0.36 * k, 0])
            rows_t.add(c)
        p(self, FadeOut(why), run_time=0.4)
        times = (4.0, 5.2, 6.3, 7.6, 9.0, 10.4, 11.2)
        for c, t in zip(rows_t, times):
            until(self, t)
            p(self, FadeIn(c, shift=RIGHT * 0.15), run_time=0.45)
        until(self, 12.8)

        # switched on in the Mastra config, with agents and workflows registered
        b = move_band(self, None, band(rows, 9, 16))
        until(self, 16.4)
        b = move_band(self, b, band(rows, 5, 6))
        until(self, 19.6)

        # where traces go
        b = move_band(self, b, band(rows, 13))
        studio = card("Mastra Studio", "teal", 1.95, 0.6, font_size=16).move_to([RIGHT_X - 1.27, -2.88, 0])
        otel = card("OpenTelemetry-\ncompatible", "slate", 2.45, 0.6, font_size=15).move_to([RIGHT_X + 1.02, -2.88, 0])
        show(self, studio, run_time=0.7)
        until(self, 22.6)
        show(self, otel, run_time=0.7)
        finish(self)
