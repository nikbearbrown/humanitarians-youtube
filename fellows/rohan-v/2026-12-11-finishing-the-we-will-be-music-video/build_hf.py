"""Builds the HyperFrames + three.js compositions for the weekly progress video "Finishing the We Will Be Music Video"
(B01-B06): hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js, the HUD is HTML on the beat's word-clock cues.

LOOK: "golden sparkle at night", after the style the lyrics use in the film: deep violet, gold for Hindi, white for
English. Review colours: check coral, glance lavender, confident mint. Source Serif 4 titles, Inter HUD.

DATA: evidence/project_facts.json (project_facts.py, read from the final motion-lyrics project). Lyric text only
(Rohan's choice): none of the film's Midjourney imagery appears. Teammates are credited by role.
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"
sys.path.insert(0, str(KIT))
import hfkit  # noqa: E402
from hfparts import caps, card, panel  # noqa: E402

sheet = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
F = json.loads((HERE / "evidence" / "project_facts.json").read_text(encoding="utf-8"))
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#0B0814", "text": "#F7F3FF", "soft": "#C3B9DA", "dim": "#7D7397", "chap": "#F2C14E", "acc": "#F2C14E",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #22163A 0%, #140E25 55%, #0B0814 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #24173D 0%, #140E25 55%, #0B0814 100%)"}
GOLD, WHITE, CORAL, LAV, MINT = "#F2C14E", "#F7F3FF", "#FF7A59", "#B9A7FF", "#5EE6A8"
TEXT, SOFT, DIM = P["text"], P["soft"], P["dim"]
CHAPTER = {"B01": "01 · THE TEAM", "B02": "02 · THE LYRICS", "B03": "03 · ALIGNMENT", "B04": "04 · CHECKS",
           "B05": "05 · TWO CUTS", "B06": "06 · NEXT"}
PTITLE = {"B01": "Who Made What", "B02": "Ninety-Nine Lines", "B03": "Every Word Lined Up", "B04": "Lines to Check",
          "B05": "Wide and Vertical", "B06": "Kannada and Tamil"}
SPARKS = {"B01": "One song, four hands on it.",
          "B02": "Two scripts, one beat.",
          "B03": "Every word lands where it's sung.",
          "B04": "The tool flags, a person decides.",
          "B05": "One edit, two shapes.",
          "B06": "Native ears before it ships."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")
DEVA = "'Nirmala UI', 'Noto Sans Devanagari', 'Mangal', sans-serif"
INDIC = "'Nirmala UI', 'Noto Sans Kannada', 'Noto Sans Tamil', 'Tunga', 'Latha', sans-serif"


def row(label, value, col, s, big=1.2):
    return (f'<div style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.45}px;">'
            f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{label}</span>'
            f'<span class="num" style="font-size:{s * big}px; color:{col};">{value}</span></div>')


# ================================================================== B01 · the team
def b01(f):
    s, ph = f.s_label, f.portrait
    y = f.hy
    for i, (lab, col) in enumerate([("SONG", GOLD), ("VISUALS", LAV), ("EDIT", WHITE), ("LYRICS", GOLD)]):
        f.pin(f"n{i}", lab, col)
    f.mark_hud()
    rows = [("SONG", "SUNO · ME", GOLD), ("VISUALS", "MIDJOURNEY · 3 OF US", LAV), ("EDIT", "OUR VIDEO EDITOR", WHITE),
            ("LYRICS", "MOTION-LYRICS · ME", GOLD)]
    inner = caps("WHO MADE WHAT", s, SOFT)
    for i, (a, b, col) in enumerate(rows):
        inner += (f'<div id="r{i}" style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.55}px;">'
                  f'<span class="caps" style="font-size:{s}px; color:{col};">{a}</span>'
                  f'<span class="caps" style="font-size:{s * 0.9}px; color:{TEXT};">{b}</span></div>')
    panel(f, "team", y, inner)
    f.stat("len", f.hx, y + s * 9.0, "3:00", "THE EDIT, BEFORE THE WORDS" if not ph else "THE EDIT", color=WHITE, size=f.s_stat * 0.85)
    f.anim(f"""
inn("#team", {f.t('suno') - 0.4});
inn("#r0", {f.t('suno') - 0.2}, 0.6); inn("#r1", {f.t('three') - 0.2}, 0.6); inn("#r2", {f.t('editor') - 0.2}, 0.6); inn("#r3", {f.t('words') - 0.3}, 0.6);
inn("#len", {f.t('film') - 0.3});
""")


# ================================================================== B02 · the lyrics
def b02(f):
    s, ph = f.s_label, f.portrait
    x, y, w = f.hx, f.hy, f.hw
    R = F["review"]
    f.data = {"lang": R["per_line_lang"], "start": R["per_line_start"], "dur": F["edit"]["duration"]}
    f.mark_hud()
    f.stat("lines", x, y, '<span id="lines-n">0</span>', "SUNG LINES", color=TEXT, size=f.s_stat * 0.9)
    panel(f, "split", y + f.s_stat * 1.7, row("HINDI", F["lines_by_lang"]["hi"], GOLD, s, 1.5) + row("ENGLISH", F["lines_by_lang"]["en"], WHITE, s, 1.5) +
          row("WORDS IN ALL", F["words"], SOFT, s, 1.3))
    pair = F["show_lines"]
    hi = " ".join(w_[0] for w_ in pair[0]["words"]); en = " ".join(w_[0] for w_ in pair[1]["words"])
    f.add(f'<div id="pair" class="glass" style="left:{x}px; top:{y + f.s_stat * 1.7 + s * 6.8:.0f}px; width:{w}px; padding:{s * 0.7}px {s * 0.9}px;">'
          + caps("ONE LINE, TWO SCRIPTS", s, SOFT) +
          f'<div style="font-family:{DEVA}; font-weight:700; font-size:{s * 1.8}px; color:{GOLD}; margin-top:{s * 0.4}px; line-height:1.3;">{hi}</div>'
          f'<div class="serif" style="font-weight:600; font-size:{s * 1.5}px; color:{WHITE}; line-height:1.2;">{en}</div></div>')
    f.anim(f"""
inn("#lines", {f.t('lines') - 0.4}); count("#lines-n", {F['lines']}, {f.t('lines') - 0.3}, 1.0, 0);
inn("#split", {f.t('hindi') - 0.3}); inn("#pair", {f.t('script') - 0.3});
""")


# ================================================================== B03 · alignment
def b03(f):
    s, ph = f.s_label, f.portrait
    y = f.hy
    words = []
    for li, l in enumerate(F["show_lines"][:2]):
        for w_ in l["words"]:
            words.append({"t": w_[0], "s": w_[1], "e": w_[2], "hi": l["lang"] == "hi", "line": li})
    f.data = {"words": words}
    for i, w_ in enumerate(words):
        fam = DEVA if w_["hi"] else "Inter, sans-serif"
        f.add(f'<div id="w{i}" class="abs pin" style="left:0px; top:0px; opacity:0; transform:translate(-50%,-50%); white-space:nowrap; '
              f'font-family:{fam}; font-weight:700; font-size:{s * (1.25 if w_["hi"] else 1.05)}px; color:{GOLD if w_["hi"] else WHITE}; '
              f'text-shadow:0 0 {s * 0.25}px #000;">{w_["t"]}</div>')
    f.mark_hud()
    steps = [("1", "PULL THE VOICE OUT OF THE MUSIC" if not ph else "PULL OUT THE VOICE", GOLD),
             ("2", "ALIGN EVERY WORD · ROMANIZED HINDI" if not ph else "ALIGN EVERY WORD", GOLD),
             ("3", "A SPEECH RECOGNIZER CHECKS" if not ph else "SECOND OPINION", LAV)]
    inner = caps("MOTION-LYRICS, STEP BY STEP" if not ph else "STEP BY STEP", s, SOFT)
    for i, (n, t, col) in enumerate(steps):
        inner += (f'<div id="st{i}" style="display:flex; align-items:baseline; gap:{s * 0.8}px; margin-top:{s * 0.55}px;">'
                  f'<span class="num" style="font-size:{s * 1.4}px; color:{col};">{n}</span>'
                  f'<span class="caps" style="font-size:{s * 0.95}px; color:{TEXT}; white-space:normal; line-height:1.3;">{t}</span></div>')
    panel(f, "steps", y, inner)
    t0 = words[0]["s"]; t1 = words[-1]["e"]
    f.stat("span", f.hx, y + s * 9.4, f"{t1 - t0:.1f} s", "OF ONE LINE PAIR, WORD BY WORD" if not ph else "ONE LINE PAIR",
           color=GOLD, size=f.s_stat * 0.8)
    f.anim(f"""
inn("#steps", {f.t('voice') - 0.4}); inn("#st0", {f.t('voice') - 0.2}, 0.6); inn("#st1", {f.t('lineup') - 0.2}, 0.6); inn("#st2", {f.t('whisper') - 0.2}, 0.6);
inn("#span", {f.t('one') - 0.3});
""")


# ================================================================== B04 · checks
def b04(f):
    s, ph = f.s_label, f.portrait
    x, y, w = f.hx, f.hy, f.hw
    R = F["review"]
    f.data = {"rev": R["per_line"]}
    f.mark_hud()
    panel(f, "counts", y, caps("THE SKILL'S REVIEW · 99 LINES" if not ph else "THE SKILL'S REVIEW", s, SOFT) +
          row("CHECK · TIMING LIKELY OFF" if not ph else "CHECK", f'<span id="c-n">0</span>', CORAL, s, 1.6) +
          row("GLANCE · LESS CERTAIN" if not ph else "GLANCE", f'<span id="g-n">0</span>', LAV, s, 1.6) +
          row("CONFIDENT", R["sure"], MINT, s, 1.6))
    card(f, "eye", y + s * 9.0, "✓", GOLD, "WATCHED BY ME, EACH ONE" if not ph else "EACH ONE WATCHED", "AGAINST THE MUSIC · TIMING KEPT" if not ph else "TIMING KEPT", TEXT, SOFT)
    f.anim(f"""
inn("#counts", {f.t('marks') - 0.3}); count("#c-n", {R['check']}, {f.t('check') - 0.2}, 0.8, 0); count("#g-n", {R['glance']}, {f.t('glance') - 0.2}, 0.8, 0);
inn("#eye", {f.t('watched') - 0.3});
""")


# ================================================================== B05 · two cuts
def b05(f):
    s, ph = f.s_label, f.portrait
    y = f.hy
    r16, r9 = F["renders"]["16x9"], F["renders"]["9x16"]
    line = " ".join(w_[0] for w_ in F["show_lines"][3]["words"])
    f.data = {"line": line}
    f.pin("p16", "WIDE", WHITE)
    f.pin("p9", "VERTICAL", WHITE)
    f.mark_hud()
    panel(f, "specs", y, caps("FROM ONE EDIT", s, SOFT) + row("WIDE", f"{r16['w']} × {r16['h']}", GOLD, s, 1.3) +
          row("VERTICAL", f"{r9['w']} × {r9['h']}", GOLD, s, 1.3) + row("LENGTH", "3:00", WHITE, s, 1.3) +
          row("STYLE", "GOLDEN SPARKLE", WHITE, s, 1.0))
    f.anim(f"""
inn("#specs", {f.t('wide') - 0.6});
""")


# ================================================================== B06 · next
def b06(f):
    s, ph = f.s_label, f.portrait
    y = f.hy
    names = [("हिन्दी", GOLD), ("ಕನ್ನಡ", LAV), ("தமிழ்", LAV)]
    for i, (n, col) in enumerate(names):
        f.add(f'<div id="lg{i}" class="abs pin" style="left:0px; top:0px; opacity:0; transform:translate(-50%,-50%); white-space:nowrap; '
              f'font-family:{INDIC}; font-weight:700; font-size:{s * 1.6}px; color:{col}; text-shadow:0 0 {s * 0.3}px #000;">{n}</div>')
    f.mark_hud()
    rows = [("HINDI", "IN THE FILM", GOLD), ("KANNADA", "DONE · IN REVIEW", LAV), ("TAMIL", "DONE · IN REVIEW", LAV)]
    inner = caps("THE SONG, BY LANGUAGE", s, SOFT)
    for i, (a, b, col) in enumerate(rows):
        inner += (f'<div id="lr{i}" style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.55}px;">'
                  f'<span class="caps" style="font-size:{s}px; color:{col};">{a}</span>'
                  f'<span class="caps" style="font-size:{s * 0.9}px; color:{TEXT};">{b}</span></div>')
    panel(f, "langs", y, inner)
    card(f, "rev", y + s * 8.0, "2", LAV, "NATIVE-SPEAKER REVIEWS" if not ph else "NATIVE REVIEWS", "PRONUNCIATION · TRANSLATION", TEXT, SOFT)
    f.anim(f"""
inn("#langs", {f.t('kannada') - 0.3}); inn("#lr0", {f.t('kannada') - 0.1}, 0.6); inn("#lr1", {f.t('done') - 0.2}, 0.6); inn("#lr2", {f.t('done')}, 0.6);
inn("#rev", {f.t('native') - 0.3});
""")


BUILDERS = {"B01": b01, "B02": b02, "B03": b03, "B04": b04, "B05": b05, "B06": b06}

if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if a.startswith("B")] or None
    dst = HERE / "hyperframes" / "assets" / "kit3.js"
    if not dst.exists() or dst.read_bytes() != (KIT / "kit3.js").read_bytes():
        shutil.copy(KIT / "kit3.js", dst)
    hfkit.build(LOOK, BUILDERS, only)
    if "--render" in sys.argv:
        hfkit.render(LOOK, BUILDERS, only, aspects=[a for a in ("l", "v") if f"--{a}" in sys.argv] or ("l", "v"))
