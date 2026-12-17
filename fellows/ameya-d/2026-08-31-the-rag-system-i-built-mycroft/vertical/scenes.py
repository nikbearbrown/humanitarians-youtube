"""
PORTRAIT (9:16) Manim scenes — mobile-UX rebuild: portrait coordinate frame,
big type, one centered column scaled to fill the tall safe area, no overlap.
Claude palette.
"""
from manim import *

# Force a portrait coordinate frame (9:16). Without this Manim keeps the 14.2-unit
# landscape frame and squishes content into the center (the "small/overlapping" bug).
config.frame_width = 4.5
config.frame_height = 8.0

BG = "#FAF9F5"; INK = "#3D3929"; ACCENT = "#D97757"; MUTE = "#8A8578"
TAG = 'THIS WEEK · RAG SYSTEM'
SAFE_W = 3.7


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= n:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def para(text, n, **kw):
    return Paragraph(*wrap(text, n), alignment="center", line_spacing=0.9, **kw)


def _fit(m, max_w=SAFE_W):
    if m.width > max_w:
        m.scale(max_w / m.width)
    return m


def _tag(scene):
    t = _fit(Text(TAG, color=ACCENT, font_size=30, weight="BOLD"), SAFE_W)
    t.move_to([0, 3.15, 0])
    rule = Line([-0.9, 2.78, 0], [0.9, 2.78, 0], color=ACCENT, stroke_width=4)
    scene.play(FadeIn(t, shift=DOWN * 0.1), GrowFromCenter(rule), run_time=0.6)
    return 0.6


def _chip(label, fs, h, wrap_n, fill=ACCENT, op=0.16, tcol=INK):
    box = RoundedRectangle(width=SAFE_W, height=h, corner_radius=0.2, fill_color=fill,
                           fill_opacity=op, stroke_color=fill, stroke_width=3)
    t = para(label, wrap_n, color=tcol, weight=BOLD, font_size=fs).move_to(box.get_center())
    return VGroup(box, t)


class BeatScene916(Scene):
    spec = {}

    def construct(self):
        self.camera.background_color = BG
        spec = self.spec; target = float(spec["dur"]); elapsed = _tag(self)
        kind = spec["kind"]; copy = spec.get("copy", ""); sub = spec.get("sub", "")
        TOP, BOT = 2.45, (-2.55 if spec.get("handle") else -3.25)
        region = TOP - BOT
        anims = []

        if kind == "credit":
            head = _fit(para(spec["name"], 12, color=INK, weight=BOLD, font_size=64), SAFE_W)
            parts = [head]; anims = [Write(head)]
            if spec.get("role"):
                r = _fit(Text(spec["role"], color=ACCENT, font_size=40, weight=BOLD), SAFE_W)
                parts.append(r); anims.append(FadeIn(r, shift=UP * 0.1))
            for lbl, url in spec.get("links", []):
                ll = Text(lbl, color=ACCENT, font_size=34, weight=BOLD)
                uu = _fit(Text(url, color=INK, font_size=30, font="monospace"), SAFE_W)
                grp = VGroup(ll, uu).arrange(DOWN, buff=0.14)
                parts.append(grp); anims.append(FadeIn(grp, shift=UP * 0.1))
            col = VGroup(*parts).arrange(DOWN, buff=0.7)
        elif kind in ("title", "statement"):
            head = _fit(para(copy, 11, color=INK, weight=BOLD, font_size=74), SAFE_W)
            if sub:
                st = _fit(para(sub, 18, color=INK, weight=BOLD, font_size=50), SAFE_W)
                buff = max(1.0, region - head.height - st.height)
                col = VGroup(head, st).arrange(DOWN, buff=buff)
                anims = [Write(head), FadeIn(st, shift=UP * 0.2)]
            else:
                col = VGroup(head); anims = [Write(head)]
        else:  # list
            items = spec["items"]; n = len(items)
            head = _fit(para(copy, 13, color=INK, weight=BOLD, font_size=60), SAFE_W)
            ch_h = {1: 1.8, 2: 1.7, 3: 1.55, 4: 1.2, 5: 1.0}.get(n, 0.9)
            fs = 42 if n <= 3 else 34
            wrap_n = 15 if n <= 3 else 20
            chips = VGroup(*[_chip(it, fs, ch_h, wrap_n) for it in items]).arrange(DOWN, buff=0.5)
            widest = max(c[1].width for c in chips)
            if widest > SAFE_W - 0.5:
                for c in chips:
                    c[1].scale((SAFE_W - 0.5) / widest)
            parts = [head, chips]
            foot = spec.get("foot", "")
            if foot:
                parts.append(_fit(para(foot, 24, color=ACCENT, weight=BOLD, font_size=34), SAFE_W))
            col = VGroup(*parts).arrange(DOWN, buff=0.7)
            anims = [Write(head), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chips], lag_ratio=0.5)]
            if foot:
                anims.append(FadeIn(parts[-1], shift=UP * 0.1))

        if col.height > region:
            col.scale_to_fit_height(region)
        col.move_to([0, TOP - col.height / 2, 0])
        for a in anims:
            self.play(a, run_time=1.1); elapsed += 1.1

        if spec.get("handle"):
            h = _fit(Text("@HumanitariansAI", color=INK, font_size=30, weight="BOLD"), SAFE_W).move_to([0, -3.3, 0])
            self.play(FadeIn(h), run_time=0.5); elapsed += 0.5
        self.wait(max(0.4, target - elapsed - 0.2))


class B01(BeatScene916):
    spec = {'kind': 'title', 'dur': 9.81, 'copy': 'The RAG System I Built', 'sub': '600 disclosures, measured end to end', 'handle': True}


class B02(BeatScene916):
    spec = {'kind': 'statement', 'dur': 10.54, 'copy': 'Chunking moved quality most.', 'sub': 'naive → recursive: MRR 0.833 → 1.000'}


class B03(BeatScene916):
    spec = {'kind': 'list', 'dur': 10.45, 'copy': 'Three surprises', 'items': ['384-dim beat 768-dim (88% vs 76%)', 'hit rate saturates — MRR still discriminates', 'vector search is 0.2% of latency']}


class B04(BeatScene916):
    spec = {'kind': 'statement', 'dur': 8.96, 'copy': 'Hybrid beats either half.', 'sub': 'dense + BM25, fused by rank: MRR 0.655 → 0.810'}


class B05(BeatScene916):
    spec = {'kind': 'list', 'dur': 8.68, 'copy': 'Where the time goes', 'items': ['search — 4 ms', 'rerank — 301 ms', 'the model — 1288 ms'], 'foot': 'cache first, not vector math'}


class B06(BeatScene916):
    spec = {'kind': 'statement', 'dur': 5.82, 'copy': 'Measure before you optimise.', 'sub': 'the surprises are where the wins are'}


class B07(BeatScene916):
    spec = {'kind': 'title', 'dur': 7.25, 'copy': 'Measured, not guessed.', 'sub': 'full cut on the channel', 'handle': True}
