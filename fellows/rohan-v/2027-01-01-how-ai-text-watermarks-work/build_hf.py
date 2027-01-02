"""Builds the HyperFrames + three.js compositions for "How AI Text Watermarks Work" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "paper under a lamp". Warm near-black; text is paper tiles, one per word piece.
Colour keeps one meaning everywhere (3D and HUD): green = a piece the key calls green, or a text where the mark was found;
rose = a piece the key calls red; gold = the key and anything being edited. Source Serif 4 titles, Inter HUD.

DATA: every tile is a real word piece or a real text from watermark.py; the four choices are one real step of one text.

    python build_hf.py [B03 ...]            # write the compositions
    python build_hf.py [B03 ...] --render   # and render: media/B0x.mp4 (16:9), pantry/B0x-916.mp4 (9:16)
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"     # the shared week kit (a copy ships in _kit/)
sys.path.insert(0, str(KIT))
import hfkit  # noqa: E402
from hfparts import caps, hbars, panel  # noqa: E402

sheet = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
M = json.loads((HERE / "evidence" / "measurements.json").read_text(encoding="utf-8"))
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#0A0907", "text": "#F7F3EA", "soft": "#C4BBA9", "dim": "#857D6E", "chap": "#FFD27A", "acc": "#FFD27A",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #2A2318 0%, #17130D 55%, #0A0907 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #2C2519 0%, #17130D 55%, #0A0907 100%)"}
PAPER, GREEN, ROSE, GOLD = "#F4EFE4", "#5FDD98", "#F5909F", "#FFD27A"
TEXT, SOFT = P["text"], P["soft"]
CHAPTER = {"B01": "01 · THE NEXT WORD", "B02": "02 · THE LEAN", "B03": "03 · COUNTING", "B04": "04 · ENOUGH TEXT",
           "B05": "05 · SWAPPING WORDS", "B06": "06 · REWRITING"}
PTITLE = {"B01": "The Next Word", "B02": "A Gentle Lean", "B03": "Count the Greens", "B04": "It Needs Length",
          "B05": "Swapping Words", "B06": "Rewriting It"}
SPARKS = {"B01": "The mark hides where several words would do.",
          "B02": "A nudge, never an order.",
          "B03": "Without the key, it looks like any other text.",
          "B04": "No choice means no mark.",
          "B05": "Small edits don't hide it.",
          "B06": "New words, new choices, no mark."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")
STEP = next(s for s in M["steps"] if s["topic"] == "a rainy picnic")
ALL = STEP["choices"][:4]
WORDS = [c[0].strip() for c in ALL]
EX = M["example"]


def row(label, value, col, s, big=1.4, rid=""):
    return (f'<div {rid} style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.45}px;">'
            f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{label}</span>'
            f'<span class="num" style="font-size:{s * big}px; color:{col};">{value}</span></div>')


def quote(t, col, s, size=1.2):
    return f'<div class="serif" style="font-size:{s * size}px; line-height:1.3; color:{col}; margin-top:{s * 0.4}px;">{t}</div>'


def of(k, n):
    return f'{k}<span style="font-size:0.5em; color:{SOFT};"> of {n}</span>'


# ================================================================== B01 · the next word
def b01(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"pieces": M["step_shown"]["pieces"], "p": [c[2] for c in ALL]}
    for i, t in enumerate(WORDS[:2] if ph else WORDS):        # the phone has room for the two words the narration names; the panel lists all four
        f.pin(f"p-{i}", t, TEXT, size=s * 0.95)
    f.mark_hud()
    tail = " ".join(M["step_shown"]["tail"].split()[-5 if ph else -7:])
    panel(f, "sofar", y, caps("THE TEXT SO FAR", s, SOFT) + quote(f"…{tail} <span style=\"color:{GOLD};\">____</span>", TEXT, s, 1.25))
    panel(f, "ch", y + s * 7, caps("CHANCE OF COMING NEXT", s, SOFT) + hbars(f, [(t, c[2], PAPER) for t, c in zip(WORDS, ALL)], w, SOFT, vmax=60, fmt="{:.0f}%", idp="cb", numsize=1.35, gap=0.4))
    names = ["likely", "second", "third", "third"]
    f.anim(f'inn("#sofar", 0.5); inn("#ch", {f.t("choices") - 0.3}); tl.set("#ch .num", {{ opacity: 0 }}, 0);'
           + "".join(f'tl.to("#cb{i} .num", {{ opacity: 1, duration: 0.3 }}, {f.t(n) + 0.35 * (i == 3):.3f}); grow("#cb{i}-f", {f.t(n) + 0.35 * (i == 3):.3f}, 0.7);' for i, n in enumerate(names)))


# ================================================================== B02 · the lean
def b02(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"before": [c[2] for c in ALL], "after": [c[3] for c in ALL], "green": [int(c[1]) for c in ALL]}
    for i, t in enumerate(WORDS[:2] if ph else WORDS):        # the phone has room for the two words the narration names; the panel lists all four
        f.pin(f"p-{i}", t, TEXT, size=s * 0.95)
    f.mark_hud()
    panel(f, "how", y, caps("THE SECRET KEY", s, GOLD) + quote("Sorts words into green and red, fresh for every word.", TEXT, s, 1.25))
    cells = "".join(f'<div id="ln{i}">' + row(t, f'<span style="color:{SOFT}; font-size:0.72em;">{c[2]:.0f}% → </span><span class="aft">{c[3]:.0f}%</span>', GREEN if c[1] else ROSE, s, 1.55) + "</div>"
                    for i, (t, c) in enumerate(zip(WORDS, ALL)))
    panel(f, "ln", y + s * 7, caps("CHANCE, AFTER THE LEAN", s, SOFT) + cells)
    f.anim(f'inn("#how", {f.t("key") - 0.3}); inn("#ln", {f.t("leans") - 0.5}); tl.set("#ln .aft", {{ opacity: 0 }}, 0); tl.to("#ln .aft", {{ opacity: 1, duration: 0.5 }}, {f.t("leans") + 0.6});')


# ================================================================== B03 · counting
def b03(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"texts": [EX["green"][1:], EX["plain_green"][1:]]}
    fb = 1.6 if ph else 1.9
    f.pin("p-0", "MARKED", GREEN)
    f.pin("p-1", "ORDINARY", SOFT)
    f.mark_hud()
    panel(f, "pc", y, caps("GREEN PIECES, ON AVERAGE", s, SOFT) + hbars(f, [("MARKED", M["marked"]["green_pct"], GREEN), ("ORDINARY", M["plain"]["green_pct"], PAPER)], w, SOFT, vmax=100, fmt="{:.0f}%", idp="gp", numsize=1.5 if ph else 1.8, gap=0.5 if ph else 0.6))
    panel(f, "fd", y + s * 9, caps("CHECKER SAYS “MARKED”", s, SOFT) + row("MARKED TEXTS", of(M["marked"]["found"], 100), GREEN, s, fb, 'id="fa"') + row("ORDINARY TEXTS", of(M["plain"]["found"], 100), PAPER, s, fb, 'id="fb"')
          + row("AN OLD NOVEL", of(M["human"]["found"], M["human"]["n"]), PAPER, s, fb, 'id="fc"'))
    f.anim(f"""
inn("#pc", {f.t('counts') - 0.2}); tl.set("#pc .num, #fd .num", {{ opacity: 0 }}, 0);
tl.to("#gp1 .num", {{ opacity: 1, duration: 0.3 }}, {f.t('half') - 0.1}); grow("#gp1-f", {f.t('half') - 0.1}, 0.8);
tl.to("#gp0 .num", {{ opacity: 1, duration: 0.3 }}, {f.t('mine') - 0.1}); grow("#gp0-f", {f.t('mine') - 0.1}, 0.8);
inn("#fd", {f.t('caught') - 0.4}); tl.to("#fa .num", {{ opacity: 1, duration: 0.3 }}, {f.t('caught') + 0.2}); tl.to("#fb .num", {{ opacity: 1, duration: 0.3 }}, {f.t('none')}); tl.to("#fc .num", {{ opacity: 1, duration: 0.3 }}, {f.t('novel')});
""")


# ================================================================== B04 · enough text
def b04(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    L = M["length"]
    ns = ["25", "50", "75", "100", "150", "190"]
    f.data = {"pct": [round(100 * L[n]["found"] / L[n]["n"]) for n in ns], "fixed": {"found": M["fixed_answers"]["found"], "n": M["fixed_answers"]["n"]}}
    for i, n in enumerate(ns):
        f.pin(f"p-{i}", n, TEXT)
    f.pin("p-f", "COUNTING AND LISTS", TEXT)
    f.mark_hud()
    pc = {n: round(100 * L[n]["found"] / L[n]["n"]) for n in ns}
    panel(f, "ln", y, caps("CAUGHT, BY LENGTH" if ph else "CAUGHT, BY NUMBER OF PIECES", s, SOFT) + row("FIRST 25", f'{pc["25"]}%', ROSE, s, 1.9, 'id="la"') + row("FIRST 100", f'{pc["100"]}%', GREEN, s, 1.9, 'id="lb"') + row("FIRST 190", f'{pc["190"]}%', GREEN, s, 1.9, 'id="lc"'))
    panel(f, "fx", y + s * 11, caps("COUNTING AND LISTS", s, SOFT) + row("CAUGHT", of(M["fixed_answers"]["found"], M["fixed_answers"]["n"]), ROSE, s, 1.9))
    f.anim(f"""
inn("#ln", {f.t('enough') - 0.2}); tl.set("#ln .num, #fx .num", {{ opacity: 0 }}, 0);
tl.to("#la .num", {{ opacity: 1, duration: 0.3 }}, {f.t('first') + 0.2}); tl.to("#lb .num", {{ opacity: 1, duration: 0.3 }}, {f.t('hundred')}); tl.to("#lc .num", {{ opacity: 1, duration: 0.3 }}, {f.t('longer') + 0.3});
inn("#fx", {f.t('counting') - 0.2}); tl.to("#fx .num", {{ opacity: 1, duration: 0.3 }}, {f.t('caught')});
""")


# ================================================================== B05 · swapping words
def b05(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"pieces": EX["pieces"], "green": [g or 0 for g in EX["green"]]}
    f.mark_hud()
    rows = [(lab, M["swap"][k]["per_100"], GREEN) for lab, k in (("NOTHING CHANGED", "0"), ("1 WORD IN 10", "10"), ("3 WORDS IN 10", "30"), ("HALF THE WORDS", "50"))]
    panel(f, "sw", y, caps("STILL CAUGHT, OUT OF 100", s, SOFT) + hbars(f, rows, w, SOFT, vmax=100, fmt="{:.0f}", idp="sb", numsize=1.9, gap=0.75))
    cu = [0.6, f.t("ten") + 0.5, f.t("thirty") + 0.7, f.t("half") + 0.7]
    f.anim('inn("#sw", 0.4); tl.set("#sw .num", { opacity: 0 }, 0);' + "".join(f'tl.to("#sb{i} .num", {{ opacity: 1, duration: 0.3 }}, {c:.3f}); grow("#sb{i}-f", {c:.3f}, 0.8);' for i, c in enumerate(cu)))


# ================================================================== B06 · rewriting
def b06(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    bar, keys = M["settings"]["bar_z"], ("marked", "rewrite", "french_and_back", "retold_from_notes")
    f.data = {"blocks": [[int(z > bar) for z in M[k]["z"]] for k in keys]}
    for i, t in enumerate([str(M[k]["found"]) for k in keys] if ph else ("WRITTEN", "REWORDED", "FRENCH", "NOTES")):     # the phone shows the counts
        f.pin(f"p-{i}", t, TEXT, size=s * (1.3 if ph else 0.9))
    f.mark_hud()
    labs = ("AS WRITTEN", "REWORDED BY AI", "TO FRENCH AND BACK", "RETOLD FROM NOTES")
    rows = [(lab, M[k]["found"], GREEN if i == 0 else GOLD if M[k]["found"] > 50 else ROSE) for i, (lab, k) in enumerate(zip(labs, keys))]
    panel(f, "rw", y, caps("STILL CAUGHT, OUT OF 100", s, SOFT) + hbars(f, rows, w, SOFT, vmax=100, fmt="{:.0f}", idp="rb", numsize=1.45 if ph else 1.8, gap=0.5 if ph else 0.65))
    panel(f, "gg", y + s * 13, caps("GOOGLE'S GEMINI APP", s, SOFT) + quote("Rewriting weakens its mark too.", TEXT, s, 1.25))
    cu = [0.9, f.t("reworded"), f.t("back"), f.t("result")]
    f.anim('inn("#rw", 0.4); tl.set("#rw .num", { opacity: 0 }, 0);' + "".join(f'tl.to("#rb{i} .num", {{ opacity: 1, duration: 0.3 }}, {c:.3f}); grow("#rb{i}-f", {c:.3f}, 0.8);' for i, c in enumerate(cu))
           + f' inn("#gg", {f.t("google") - 0.2});')


BUILDERS = {"B01": b01, "B02": b02, "B03": b03, "B04": b04, "B05": b05, "B06": b06}

if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if a.startswith("B")] or None
    dst = HERE / "hyperframes" / "assets" / "kit3.js"
    if not dst.exists() or dst.read_bytes() != (KIT / "kit3.js").read_bytes():     # only when changed (mtime drives re-renders)
        shutil.copy(KIT / "kit3.js", dst)
    hfkit.build(LOOK, BUILDERS, only)
    if "--render" in sys.argv:
        hfkit.render(LOOK, BUILDERS, only, aspects=[a for a in ("l", "v") if f"--{a}" in sys.argv] or ("l", "v"))
