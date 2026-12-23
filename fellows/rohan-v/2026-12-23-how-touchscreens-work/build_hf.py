"""Builds the HyperFrames + three.js compositions for "How Touchscreens Work" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "under the glass". Blue-black; the wire grid glows like a circuit seen through dark glass.
Colour keeps one meaning everywhere (3D and HUD): rows teal, columns violet, the finger and its signal amber, errors and
ghosts red. Source Serif 4 titles, Inter HUD.

DATA: maps, field lines and numbers are touchscreen.py's own output (evidence/measurements.json), a simulation.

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
from hfparts import caps, card, hbars, panel  # noqa: E402

sheet = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
M = json.loads((HERE / "evidence" / "measurements.json").read_text(encoding="utf-8"))
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#05080D", "text": "#F1F5F9", "soft": "#AEBBCB", "dim": "#6E7D90", "chap": "#FFB454", "acc": "#FFB454",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #121C2A 0%, #0A111B 55%, #05080D 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #131E2D 0%, #0A111B 55%, #05080D 100%)"}
TEAL, VIOLET, AMBER, RED, WHITE = "#4FD8C8", "#A79BFF", "#FFB454", "#FF5A5F", "#F1F5F9"
TEXT, SOFT, DIM = P["text"], P["soft"], P["dim"]
CHAPTER = {"B01": "01 · THE GRID", "B02": "02 · THE FINGER", "B03": "03 · THE SCAN", "B04": "04 · BETWEEN THE WIRES",
           "B05": "05 · TWO FINGERS", "B06": "06 · GLOVES AND PENS"}
PTITLE = {"B01": "A Hidden Grid", "B02": "Stealing the Field", "B03": "Row by Row", "B04": "Finer Than the Grid",
          "B05": "Two Ghosts", "B06": "Gloves and Pens"}
SPARKS = {"B01": "Every crossing is a tiny sensor.",
          "B02": "It senses what conducts, not what presses.",
          "B03": "Your finger is a hill on a map.",
          "B04": "Many weak clues make one sharp answer.",
          "B05": "Check every crossing and the ghosts are gone.",
          "B06": "No conductor, no touch."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")
G, Q, T1, T2, TH = M["geometry_mm"], M["position"], M["one_finger"], M["two_fingers"], M["through"]


def row(label, value, col, s, big=1.4):
    return (f'<div style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.45}px;">'
            f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{label}</span>'
            f'<span class="num" style="font-size:{s * big}px; color:{col};">{value}</span></div>')


# ================================================================== B01 · the grid
def b01(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"cols": G["cols"], "rows": G["rows"]}
    f.pin("p-glass", "GLASS", SOFT)
    f.mark_hud()
    panel(f, "cnt", y, caps("MY SIMULATED SCREEN", s, SOFT) + row("COLUMNS", G["cols"], VIOLET, s, 1.6) + row("ROWS", G["rows"], TEAL, s, 1.6))
    f.stat("cross", x, y + s * 7.6, '<span id="cross-n">0</span>', "CROSSINGS, EACH A SENSOR", color=AMBER, labw=w)
    card(f, "pf", y + s * 15, f"{M['crossing_pF']:.1f} pF", WHITE, "ONE CROSSING", "TRILLIONTHS OF A FARAD", TEXT, SOFT, big_size=1.6)
    f.anim(f"""
inn("#cnt", {f.t('fifteen') - 0.4}); inn("#cross", {f.t('cross') - 0.4}); count("#cross-n", {M['crossings']}, {f.t('cross') - 0.3}, 1.2, 0);
inn("#pf", {f.t('field') - 0.3});
""")


# ================================================================== B02 · the finger
def b02(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    slim = lambda d: [dict(pts=l["pts"], end=l["end"]) for l in d["lines"]]
    fl = M["field_lines"]
    f.data = {"off": slim(fl["untouched"]), "on": slim(fl["touched"]), "top": fl["touched"]["glass_top_mm"], "row": fl["touched"]["row_top_mm"],
              "col": fl["touched"]["column_mm"], "R": G["finger_r"], "a": G["contact_r"], "cw": G["col_w"]}
    f.pin("p-row", "ROW", TEAL)
    f.pin("p-col", "COLUMN", VIOLET)
    f.pin("p-fin", "FINGERTIP", AMBER)
    f.mark_hud()
    panel(f, "pf", y, caps("SIGNAL AT ONE CROSSING", s, SOFT) + row("UNTOUCHED", f"{M['crossing_pF']:.2f} pF", TEAL, s) +
          f'<div id="pf2">{row("WITH A FINGER", f"{M["finger_pF"]:.2f} pF", AMBER, s)}</div>')
    f.stat("drop", x, y + s * 7.4, f'−<span id="drop-n">0</span>%', "THE DROP, IN MY SIMULATION" if not ph else "THE DROP · SIMULATED", color=AMBER, labw=w)
    e0, e1 = M["field_line_ends"]["untouched"], M["field_line_ends"]["touched"]
    card(f, "ln", y + s * 15, f"{e1['finger']}/17", AMBER, "FIELD LINES DRAWN", "NOW END ON THE FINGER", TEXT, SOFT, big_size=1.7)
    f.anim(f"""
inn("#pf", {f.t('conducts') - 0.2}); tl.set("#pf2", {{ opacity: 0.15 }}, 0); tl.to("#pf2", {{ opacity: 1, duration: 0.5 }}, {f.t('pulls') + 0.4});
inn("#ln", {f.t('pulls') + 0.9}); inn("#drop", {f.t('drop') - 0.5}); count("#drop-n", {M['finger_drop_pct']:.0f}, {f.t('drop') - 0.4}, 0.9, 0);
""")


# ================================================================== B03 · the scan
def b03(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"map": T1["map"], "at": T1["at"], "pitch": G["pitch"]}
    f.mark_hud()

    def step(i, n, txt, col):
        return (f'<div id="st{i}" style="display:flex; gap:{s * 0.7}px; align-items:baseline; margin-top:{s * 0.5}px;">'
                f'<span class="num" style="font-size:{s * 1.4}px; color:{col};">{n}</span>'
                f'<span class="caps" style="font-size:{s * 0.95}px; color:{TEXT}; white-space:normal; line-height:1.3;">{txt}</span></div>')
    panel(f, "steps", y, caps("ONE SCAN, SIMPLIFIED", s, SOFT) + step(1, 1, "SIGNAL DOWN ONE ROW", TEAL) + step(2, 2, "LISTEN ON EVERY COLUMN", VIOLET) +
          step(3, 3, "SUBTRACT THE UNTOUCHED MAP" if not ph else "SUBTRACT THE EMPTY MAP", AMBER))
    f.stat("hz", x, y + s * 10.6, "≈100×", "A SECOND · PHONES VARY", color=AMBER, labw=w)
    f.anim(f"""
inn("#steps", {f.t('send') - 0.4}); tl.set("#st2, #st3", {{ opacity: 0.18 }}, 0);
tl.to("#st2", {{ opacity: 1, duration: 0.4 }}, {f.t('listen') - 0.1}); tl.to("#st3", {{ opacity: 1, duration: 0.4 }}, {f.t('compare') - 0.1});
inn("#hz", {f.t('again') - 0.2});
""")


# ================================================================== B04 · between the wires
def b04(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"map": T1["map"], "at": T1["at"], "near": T1["nearest"], "cen": T1["centroid"], "pitch": G["pitch"], "a": G["contact_r"]}
    f.pin("p-near", "NEAREST", RED)
    f.pin("p-avg", "AVERAGE", AMBER)
    f.mark_hud()
    card(f, "gap", y, f"{G['pitch']} mm", WHITE, "BETWEEN CROSSINGS", "FINGER COVERS SEVERAL", TEXT, SOFT, big_size=1.6)
    rows = [("NEAREST CROSSING", Q["nearest_mean_mm"], RED), ("WEIGHTED AVERAGE", Q["centroid_mean_mm"], AMBER)]
    panel(f, "err", y + s * 5.6, caps("AVERAGE ERROR", s, SOFT) + hbars(f, rows, w, SOFT, vmax=1.8, fmt="{:.2f} mm", idp="eb", numsize=1.5))
    f.stat("n", x, y + s * 13.6, '<span id="n-n">0</span>', "SIMULATED TOUCHES", color=WHITE, size=f.s_stat * 0.75, labw=w)
    f.anim(f"""
inn("#gap", {f.t('apart') - 0.5}); inn("#n", {f.t('five') - 0.3}); count("#n-n", {Q['touches']}, {f.t('five') - 0.2}, 1.0, 0);
inn("#err", {f.t('near') - 0.3}); grow("#eb0-f", {f.t('mm') - 0.4}, 0.9); grow("#eb1-f", {f.t('fifth') - 0.4}, 0.7);
""")


# ================================================================== B05 · two fingers
def b05(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"map": T2["map"], "cp": T2["column_peaks"], "rp": T2["row_peaks"], "ghosts": T2["ghosts"], "real": T2["peaks_from_crossings"]}
    chip = f'<span style="display:block; background:#0A121F; padding:{s * 0.16}px {s * 0.34}px; border-radius:{s * 0.3}px; line-height:1;">GHOST</span>'   # solid, so no wire shows through the word
    f.pin("p-g0", chip, RED)
    f.pin("p-g1", chip, RED)
    f.mark_hud()
    panel(f, "tot", y, caps("WHOLE ROWS AND COLUMNS", s, SOFT) + row("POSSIBLE SPOTS", T2["candidates_from_totals"], WHITE, s, 2.0) +
          f'<div id="gh">{row("GHOSTS", len(T2["ghosts"]), RED, s, 2.0)}</div>')
    panel(f, "all", y + s * 9.0, caps("EVERY CROSSING", s, SOFT) + row("SPOTS", len(T2["peaks_from_crossings"]), AMBER, s, 2.0) + row("GHOSTS", 0, WHITE, s, 2.0))
    f.anim(f"""
inn("#tot", {f.t('four') - 0.6}); tl.set("#gh", {{ opacity: 0 }}, 0); tl.to("#gh", {{ opacity: 1, duration: 0.4 }}, {f.t('ghosts') - 0.2});
inn("#all", {f.t('read') - 0.2});
""")


# ================================================================== B06 · gloves and pens
def b06(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    g, pen, tip = TH["glove_1mm"], max(0.0, M["plastic_pen_pct_of_touch"]), TH["glove_1mm_conductive_tip"]
    f.data = {"glove": g / 100, "pen": pen / 100, "tip": tip / 100}
    f.pin("p-bare", "FINGER", AMBER)
    f.pin("p-glove", "GLOVE", WHITE)
    f.pin("p-pen", "PEN", SOFT)
    f.mark_hud()
    rows = [("BARE FINGER", 100, AMBER), ("1 MM GLOVE", g, WHITE), ("PLASTIC PEN", pen, RED)]
    panel(f, "sig", y, caps("SIGNAL VS A BARE FINGER" if not ph else "SIGNAL VS BARE FINGER", s, SOFT) + hbars(f, rows, w, SOFT, vmax=100, fmt="{:.0f}%", idp="sb", numsize=1.5))
    card(f, "thr", y + s * 13, "FULL" if tip >= 100 else f"{tip:.0f}%", AMBER, "SIGNAL, CONDUCTIVE TIP", "SIMULATED" if ph else "SIMULATED, SAME GLOVE", TEXT, SOFT, big_size=1.6)
    f.anim(f"""
inn("#sig", {f.t('gloves') - 0.2}); grow("#sb0-f", {f.t('gloves')}, 0.8); tl.set("#sb1, #sb2", {{ opacity: 0.12 }}, 0);
tl.to("#sb1", {{ opacity: 1, duration: 0.3 }}, {f.t('one') - 0.1}); grow("#sb1-f", {f.t('fifth') - 0.5}, 0.8);
tl.to("#sb2", {{ opacity: 1, duration: 0.3 }}, {f.t('pen') - 0.1}); grow("#sb2-f", {f.t('nothing') - 0.4}, 0.5);
inn("#thr", {f.t('thread') - 0.3});
""")


BUILDERS = {"B01": b01, "B02": b02, "B03": b03, "B04": b04, "B05": b05, "B06": b06}

if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if a.startswith("B")] or None
    dst = HERE / "hyperframes" / "assets" / "kit3.js"
    if not dst.exists() or dst.read_bytes() != (KIT / "kit3.js").read_bytes():     # only when changed (mtime drives re-renders)
        shutil.copy(KIT / "kit3.js", dst)
    hfkit.build(LOOK, BUILDERS, only)
    if "--render" in sys.argv:
        hfkit.render(LOOK, BUILDERS, only, aspects=[a for a in ("l", "v") if f"--{a}" in sys.argv] or ("l", "v"))
