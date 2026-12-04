"""Builds the HyperFrames + three.js compositions for "How Vinyl Records Store Sound" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "the listening room". Warm black; the record is a black disc with a lit groove. Colour keeps one meaning
everywhere (3D and HUD): sideways swing amber, up-and-down swing cyan, the cutting curve rose, the playback curve mint,
groove hiss warm grey. Source Serif 4 titles, Inter HUD.

DATA: every number is vinyl.py's (evidence/results.json). The groove stretch is scene.json's (40 ms of the test track,
RIAA cut and flat); the bass-left stretch for B02 is re-made here with vinyl.py's own functions and the same slice.
It is a simulation: a synthetic track, a simulated groove, the RIAA curve from its three time constants.

    python build_hf.py [B03 ...]            # write the compositions
    python build_hf.py [B03 ...] --render   # and render: media/B0x.mp4 (16:9), pantry/B0x-916.mp4 (9:16)
"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"     # the shared week kit (a copy ships in _kit/)
sys.path.insert(0, str(KIT))
sys.path.insert(0, str(HERE))
import hfkit  # noqa: E402
from hfparts import caps, card, panel  # noqa: E402

sheet = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
R = json.loads((HERE / "evidence" / "results.json").read_text(encoding="utf-8"))
SC = json.loads((HERE / "evidence" / "scene.json").read_text(encoding="utf-8"))
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#0B0907", "text": "#F6F1EA", "soft": "#C9BFB2", "dim": "#857A6E", "chap": "#F0B36A", "acc": "#FFC15E",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #1E1812 0%, #120E0A 55%, #0B0907 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #201913 0%, #120E0A 55%, #0B0907 100%)"}
LAT, VERT, CUT, PLAY, HISS = "#FFC15E", "#6FD8FF", "#FF6F91", "#5BE3B0", "#D8CFC3"
TEXT, SOFT, DIM = P["text"], P["soft"], P["dim"]
CHAPTER = {"B01": "01 · THE SPIRAL", "B02": "02 · STEREO", "B03": "03 · CUTTING", "B04": "04 · PLAYBACK",
           "B05": "05 · LISTEN", "B06": "06 · THE INNER GROOVES"}
PTITLE = {"B01": "One Long Spiral", "B02": "Two Directions", "B03": "Bass Down", "B04": "And Back Again",
          "B05": "Hear the Hiss Drop", "B06": "Slower Inside"}
SPARKS = {"B01": "The music is the wiggle.",
          "B02": "Sideways is what's shared; up and down is the difference.",
          "B03": "Bass down, treble up, and the groove fits.",
          "B04": "Undo the curve, and the hiss goes down with the treble.",
          "B05": "Same track, same noise level, less hiss.",
          "B06": "Same speed of turning, slower groove near the label."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")
HP_SVG = ('<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M8 30 v-6 a16 16 0 0 1 32 0 v6" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round"/>'
          '<rect x="5" y="27" width="9" height="14" rx="3" fill="currentColor"/><rect x="34" y="27" width="9" height="14" rx="3" fill="currentColor"/></svg>')
G = SC["groove"]


def bass_left():
    """vinyl.py's groove stretch again, with the bass moved to the left speaker (same slice, same scale as scene.json)."""
    import vinyl as v
    from scipy import signal
    (bp, ap), (bc, ac) = v.filters()

    def swing(vel):
        d = np.cumsum(vel) / v.FS
        return signal.lfilter(*signal.butter(1, 5, "high", fs=v.FS), d)
    Lt, Rt = v.track()
    Lb, Rb = v.track(bass_side="left")
    i0 = int(2.4 * v.FS)
    seg = slice(i0, i0 + int(0.04 * v.FS), 24)
    dl = swing(signal.lfilter(bc, ac, (Lt + Rt) / 2))[seg]
    m = np.abs(dl).max()
    assert np.allclose(np.round(dl / m, 4), G["lat"], atol=2e-4)        # the same stretch as scene.json
    lat_b = swing(signal.lfilter(bc, ac, (Lb + Rb) / 2))[seg] / m
    vert_b = swing(signal.lfilter(bc, ac, (Lb - Rb) / 2))[seg] / m
    return np.round(lat_b, 4).tolist(), np.round(vert_b, 4).tolist()


LAT_B, VERT_B = bass_left()
SP, ST, RI, HS = R["spiral"], R["stereo"], R["riaa"], R["hiss"]
CURVE = [[f_, c_] for f_, c_ in zip(R["curve"]["f"], R["curve"]["cut"])]


def lane(rid, col, head, big, sub, f, y):
    s, x, w = f.s_label, f.hx, f.hw
    f.add(f'<div id="{rid}" class="glass" style="left:{x}px; top:{y:.0f}px; width:{w}px; display:flex; align-items:center; gap:{s * 0.9}px; padding:{s * 0.55}px {s * 0.9}px;">'
          f'<div class="num" style="flex:none; min-width:{s * 4.4}px; font-size:{s * 1.7}px; color:{col};">{big}</div>'
          f'<div>{caps(head, s, TEXT, "white-space:normal; line-height:1.3;")}{caps(sub, s * 0.9, SOFT, f"margin-top:{s * 0.25}px; white-space:normal; line-height:1.3;")}</div></div>')


# ================================================================== B01 · one long spiral
def b01(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    f.data = {"lat": G["lat"]}
    f.mark_hud()
    panel(f, "side", y, caps("ONE SIDE IN MY SIMULATION", s, SOFT) +
          caps("20 MINUTES · 33⅓ TURNS A MINUTE", s * 0.9, TEXT, f"margin-top:{s * 0.35}px; white-space:normal; line-height:1.35;"))
    f.stat("turns", x, y + s * 4.4, '<span id="turns-n">0</span>', "TURNS OF ONE GROOVE", color=LAT, labw=w)
    f.stat("len", x, y + s * 4.4 + f.s_stat * 1.95, '<span id="len-n">0</span><span style="font-size:0.42em; margin-left:0.2em; color:' + DIM + ';">m</span>',
           "LONG, IF YOU UNWOUND IT", color=TEXT, size=f.s_stat * 0.85, labw=w)
    f.anim(f"""
inn("#side", {f.t('side') - 1.0});
inn("#turns", {f.t('turns') - 0.4}); count("#turns-n", {SP['turns']}, {f.t('turns') - 0.3}, 1.2, 0);
inn("#len", {f.t('long') - 1.4}); count("#len-n", {SP['length_m']}, {f.t('long') - 1.3}, 1.0, 0);
""")


# ================================================================== B02 · two directions at once
def b02(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    f.data = {"lat": G["lat"], "vert": G["vert"], "latb": LAT_B, "vertb": VERT_B}
    f.mark_hud()
    ph = f.portrait
    lane("l0", LAT, "SIDE TO SIDE", "L+R", "WHAT BOTH SHARE" if ph else "WHAT BOTH SPEAKERS SHARE", f, y)
    lane("l1", VERT, "UP AND DOWN", "L−R", "THE DIFFERENCE" if ph else "THE DIFFERENCE BETWEEN THEM", f, y + s * 4.4)
    f.stat("pct", x, y + s * 9.2, f'<span id="pct-n">0</span>%', "UP-DOWN VS SIDEWAYS" if ph else "UP-DOWN SWING VS SIDEWAYS · MY TEST TRACK", color=VERT, labw=w)
    panel(f, "move", y + s * 9.2 + f.s_stat * 1.95, caps("BASS MOVED TO ONE SPEAKER", s, SOFT) +
          f'<div style="display:flex; align-items:baseline; gap:{s * 0.7}px; margin-top:{s * 0.35}px;">'
          f'<span class="num" style="font-size:{s * 2.0}px; color:{VERT};">{ST["vertical_swing_bass_left_x"]:.0f}×</span>'
          f'<span class="caps" style="font-size:{s * 0.9}px; color:{TEXT}; white-space:normal; line-height:1.35;">'
          f'{"UP-DOWN · NOW" if ph else "THE UP-DOWN SWING · NOW"} {ST["vertical_vs_lateral_swing_bass_left"] * 100:.0f}%{"" if ph else " OF SIDEWAYS"}</span></div>')
    f.anim(f"""
inn("#l0", {f.t('side') - 0.3}); inn("#l1", {f.t('up') - 0.3});
inn("#pct", {f.t('six') - 1.2}); count("#pct-n", {ST['vertical_vs_lateral_swing_centre'] * 100:.1f}, {f.t('six') - 1.1}, 1.0, 1);
inn("#move", {f.t('times') - 0.6});
""")


# ================================================================== B03 · turn the bass down
def b03(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    cd = dict(zip(RI["f"], RI["cut_db"]))
    f.data = {"curve": CURVE, "lat": G["lat"], "flat": G["lat_flat"]}
    f.mark_hud()
    ph = f.portrait
    lane("bass", CUT, "BASS TURNED DOWN", f"{cd[20.0]:.0f} dB", "AT 20 Hz" if ph else "AT 20 Hz, THE VERY BOTTOM", f, y)
    lane("treb", CUT, "TREBLE TURNED UP", f"+{cd[20000.0]:.0f} dB", "AT 20 kHz" if ph else "AT 20 kHz, THE VERY TOP", f, y + s * 4.4)
    card(f, "riaa", y + s * 8.8, "1954", TEXT, "THE RIAA CURVE", "STANDARDISED" if ph else "STANDARDISED THAT YEAR", TEXT, SOFT, big_size=1.7)
    f.stat("wide", x, y + s * 13.4, f'<span id="wide-n">0</span>×', "WIDER WITHOUT IT" if ph else "WIDER SWING WITHOUT IT · MY GROOVE", color=LAT,
           size=f.s_stat * 0.85, labw=w)
    f.anim(f"""
inn("#bass", {f.t('nineteen') - 0.6}); inn("#treb", {f.t('treble') - 0.2}); inn("#riaa", {f.t('1954') - 0.8});
inn("#wide", {f.t('seven') - 0.6}); count("#wide-n", {R['swing']['flat_vs_riaa']}, {f.t('seven') - 0.5}, 1.0, 1);
""")


# ================================================================== B04 · and back again
def b04(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    pd = dict(zip(RI["f"], RI["play_db"]))
    f.data = {"curve": CURVE}
    f.mark_hud()
    lane("up", PLAY, "BASS BACK UP", f"+{pd[20.0]:.0f} dB", "AT 20 Hz", f, y)
    lane("dn", PLAY, "TREBLE BACK DOWN", f"{pd[20000.0]:.0f} dB", "AT 20 kHz", f, y + s * 4.4)
    f.stat("hiss", x, y + s * 9.0, f'−<span id="hiss-n">0</span><span style="font-size:0.42em; margin-left:0.2em; color:{DIM};">dB</span>',
           "HISS ABOVE 2 kHz · MY SIMULATION", color=PLAY, labw=w)
    f.anim(f"""
inn("#up", {f.t('up') - 0.3}); inn("#dn", {f.t('down') - 0.2});
inn("#hiss", {f.t('eleven') - 1.0}); count("#hiss-n", {HS['hiss_2k_20k_db_quieter']}, {f.t('eleven') - 0.9}, 1.0, 0);
""")


# ================================================================== B05 · hear the hiss drop
def b05(f):
    s, u = f.s_label, f.u
    x, y, w = f.hx, f.hy, f.hw
    props = BEATS["B05"]["shot"]["remotion"]["props"]
    win = [{"from": round(l["from"] * f.D, 3), "to": round(l["to"] * f.D, 3)} for l in props.get("listen", [])]
    f.data = {"lat": G["lat"], "win": win}
    f.mark_hud()
    f.add(f'<div id="hp" class="glass" style="left:{x}px; top:{y}px; width:{w}px; display:flex; align-items:center; gap:{s * 0.9}px; padding:{s * 0.7}px {s * 0.9}px;">'
          f'<div style="flex:none; width:{s * 2.6}px; height:{s * 2.6}px; color:{LAT};">{HP_SVG}</div>'
          f'<div>{caps("NOW PLAYING", s, SOFT)}<div id="now" class="serif" style="font-size:{s * 1.6}px; margin-top:{s * 0.2}px; color:{TEXT};">—</div></div></div>')
    rows = [("r0", HISS, "NO CURVE", "THE TRACK + GROOVE NOISE, NO EQ"),
            ("r1", PLAY, "WITH RIAA", "SAME TRACK, SAME NOISE LEVEL · CUT AND PLAYED WITH THE CURVE")]
    for i, (rid, col, head, sub) in enumerate(rows):
        f.add(f'<div id="{rid}" class="glass" style="left:{x}px; top:{y + s * (5.2 + i * 4.3)}px; width:{w}px; padding:{s * 0.6}px {s * 0.9}px;">'
              f'<div style="display:flex; align-items:center; gap:{s * 0.5}px;"><span style="width:{s * 0.55}px; height:{s * 0.55}px; border-radius:50%; background:{col}; box-shadow:0 0 {10 * u}px {col};"></span>'
              + caps(head, s, col) + "</div>" + caps(sub, s * 0.9, SOFT, f"margin-top:{s * 0.35}px; white-space:normal; line-height:1.35;") + "</div>")
    if not f.portrait:
        f.add(f'<div id="loud" class="glass" style="left:{x}px; top:{y + s * 14.4}px; width:{w}px; padding:{s * 0.6}px {s * 0.9}px;">'
              + caps("NOISE SET FAR LOUDER THAN A REAL RECORD'S", s * 0.95, TEXT, "white-space:normal; line-height:1.35;") + "</div>")
    js = f'inn("#hp", {max(f.t("louder") - 0.4, 0.2)}); inn("#r0", {f.t("without")}); inn("#r1", {f.t("with")});\n'
    labels = ["No curve", "With RIAA"]
    for i, wv in enumerate(win):
        js += (f'tl.call(function () {{ q("#now").textContent = "{labels[i]}"; }}, null, {wv["from"]});'
               f'tl.call(function () {{ q("#now").textContent = "{labels[i - 1] if i else "—"}"; }}, null, {wv["from"] - 0.001});\n')
        js += f'tl.to("#r{i}", {{ borderColor: "{rows[i][1]}", duration: 0.3 }}, {wv["from"]}); tl.to("#r{i}", {{ borderColor: "rgba(255,255,255,0.14)", duration: 0.3 }}, {wv["to"]});\n'
    if not f.portrait:
        js += f'inn("#loud", {f.t("louder") + 0.2});\n'
    f.anim(js)


# ================================================================== B06 · slower near the label
def b06(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    f.data = {"lat": G["lat"], "ratio": SP["ratio"]}
    f.mark_hud()
    lane("out", LAT, "OUTSIDE EDGE", f"{SP['v_out']:.2f}", "METRES A SECOND PAST THE NEEDLE", f, y)
    lane("in", VERT, "NEAR THE LABEL", f"{SP['v_in']:.2f}", "METRES A SECOND · LESS THAN HALF", f, y + s * 4.4)
    panel(f, "wl", y + s * 8.8, caps("ONE WIGGLE OF A 1 kHz TONE", s, SOFT) +
          f'<div style="display:flex; justify-content:space-between; align-items:baseline; margin-top:{s * 0.45}px;">'
          f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">OUTSIDE</span><span class="num" style="font-size:{s * 1.3}px; color:{LAT};">{SP["wl_1k_out_mm"]:.2f} mm</span></div>'
          f'<div style="display:flex; justify-content:space-between; align-items:baseline; margin-top:{s * 0.3}px;">'
          f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">INSIDE</span><span class="num" style="font-size:{s * 1.3}px; color:{VERT};">{SP["wl_1k_in_mm"]:.2f} mm</span></div>')
    f.anim(f"""
inn("#out", {f.t('out') - 0.4}); inn("#in", {f.t('in') - 0.4}); inn("#wl", {f.t('squeezed') - 0.4});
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
