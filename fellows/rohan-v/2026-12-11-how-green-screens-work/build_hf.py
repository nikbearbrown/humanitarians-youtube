"""Builds the HyperFrames + three.js compositions for "How Green Screens Work" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "the studio after hours". Charcoal; the shot, its alpha and its composite are lit panes hanging in the dark.
Colour keeps one meaning everywhere (3D and HUD): screen green, alpha white, error red, spill lime, blue screen blue.
Source Serif 4 titles, Inter HUD.

DATA: every pane is a real output of greenscreen.py (evidence/*.png, copied to hyperframes/assets/gs/); every number is
from evidence/measurements.json. The scene is made up: no footage, no people.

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

P = {"bg": "#08090A", "text": "#F3F4F1", "soft": "#B9BDB5", "dim": "#767B72", "chap": "#3BD16F", "acc": "#3BD16F",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #171A17 0%, #0E100E 55%, #08090A 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #181B18 0%, #0E100E 55%, #08090A 100%)"}
GREEN, WHITE, RED, LIME, BLUE = "#3BD16F", "#F3F4F1", "#FF5A5F", "#D7F25A", "#5B8CFF"
TEXT, SOFT, DIM = P["text"], P["soft"], P["dim"]
CHAPTER = {"B01": "01 · ALPHA", "B02": "02 · HARD KEY", "B03": "03 · COLOUR DIFFERENCE", "B04": "04 · SPILL",
           "B05": "05 · WHY GREEN", "B06": "06 · LIGHTING"}
PTITLE = {"B01": "An Alpha Each", "B02": "Yes or No", "B03": "How Much Greener", "B04": "Green Spill",
          "B05": "Why Green", "B06": "Light It Evenly"}
SPARKS = {"B01": "Not on or off: how much.",
          "B02": "Two answers can't draw a hair.",
          "B03": "Measure the green, don't vote on it.",
          "B04": "Green never higher than red or blue.",
          "B05": "The screen's colour leaves the subject too.",
          "B06": "Even light beats clever software."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")
IMGS = ["shot-green", "alpha-true", "composite-true", "alpha-hard", "alpha-difference", "composite-hard",
        "composite-spill", "composite-despill", "shot-blue", "shot-scarf-green", "alpha-scarf-green", "shot-uneven",
        "alpha-uneven"]
HK, DK, SP, WG, LG = M["hard_key"], M["difference_key"], M["spill"], M["why_green"], M["lighting"]


def imgs(f, names):
    for n in names:
        f.add(f'<img id="gs-{n}" src="assets/gs/{n}.png" alt="" style="position:absolute; width:4px; height:4px; opacity:0; pointer-events:none;" />')


def row(label, value, col, s, big=1.4):
    return (f'<div style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.45}px;">'
            f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{label}</span>'
            f'<span class="num" style="font-size:{s * big}px; color:{col};">{value}</span></div>')


def pct(x):
    return f"{x * 100:.0f}%"


# ================================================================== B01 · alpha
def b01(f):
    s, ph = f.s_label, f.portrait
    x, y, w = f.hx, f.hy, f.hw
    imgs(f, ["shot-green", "alpha-true", "composite-true"])
    f.pin("p-shot", "THE SHOT", GREEN)
    f.pin("p-alpha", "ALPHA", WHITE)
    f.pin("p-comp", "BACKGROUND" if f.portrait else "NEW BACKGROUND", SOFT)
    f.mark_hud()
    panel(f, "scale", y, caps("ALPHA, PIXEL BY PIXEL", s, SOFT) +
          row("ALL SUBJECT", "1", WHITE, s) + row("ALL SCREEN", "0", GREEN, s) + row("MY SEE-THROUGH VEIL", "0.4", LIME, s))
    f.stat("soft", x, y + s * 8.6, '<span id="soft-n">0</span>', "PIXELS PARTLY SEE-THROUGH" if ph else "PIXELS IN BETWEEN · HAIR AND VEIL",
           color=LIME, labw=w)
    f.anim(f"""
inn("#scale", {f.t('alpha') - 0.2}); inn("#soft", {f.t('edges') - 0.3}); count("#soft-n", {M['image']['soft_pixels']}, {f.t('edges') - 0.2}, 1.1, 0);
""")


# ================================================================== B02 · hard key
def b02(f):
    s, ph = f.s_label, f.portrait
    x, y, w = f.hx, f.hy, f.hw
    imgs(f, ["shot-green", "alpha-hard", "alpha-true"])
    f.pin("p-hard", "YES OR NO", RED)
    f.pin("p-true", "RIGHT ANSWER" if f.portrait else "THE RIGHT ANSWER", WHITE)
    f.mark_hud()
    panel(f, "q", y, caps("CLOSE TO THE SCREEN COLOUR?", s, SOFT, "white-space:normal; line-height:1.35;") +
          f'<div style="display:flex; gap:{s * 1.2}px; margin-top:{s * 0.5}px;">'
          f'<span class="caps" style="font-size:{s}px; color:{GREEN};">YES · SCREEN</span>'
          f'<span class="caps" style="font-size:{s}px; color:{WHITE};">NO · SUBJECT</span></div>' +
          caps((f"BEST THRESHOLD {HK['best_threshold']}" if ph else f"BEST THRESHOLD {HK['best_threshold']} · FOUND BY SWEEP"), s * 0.9, DIM, f"margin-top:{s * 0.5}px;"))
    card(f, "veil", y + s * 6.6, f"{HK['veil_alpha_measured']:.1f}", RED, "MY VEIL'S ALPHA" if ph else "MY VEIL'S ALPHA · TRUE 0.4",
         "IT VANISHED" if ph else "IT VANISHED COMPLETELY", TEXT, SOFT)
    f.stat("hair", x, y + s * 11.6, f'<span id="hair-n">0</span>%', "AVERAGE ERROR, HAIR AND VEIL" if not ph else "ERROR ON HAIR AND VEIL",
           color=RED, labw=w)
    f.anim(f"""
inn("#q", {f.t('close') - 0.2}); inn("#veil", {f.t('veil') - 0.2});
inn("#hair", {f.t('two') - 0.6}); count("#hair-n", {HK['soft_pixels_mean_error'] * 100:.0f}, {f.t('two') - 0.5}, 0.9, 0);
""")


# ================================================================== B03 · colour difference
def b03(f):
    s, ph = f.s_label, f.portrait
    x, y, w = f.hx, f.hy, f.hw
    imgs(f, ["alpha-hard", "alpha-difference", "shot-green"])
    f.pin("p-hard", "YES OR NO", RED)
    f.pin("p-diff", "GREENER" if f.portrait else "HOW MUCH GREENER", GREEN)
    f.mark_hud()
    panel(f, "eq", y, caps("HOW MUCH GREENER THAN RED AND BLUE?", s, SOFT, "white-space:normal; line-height:1.35;") +
          f'<div class="num" style="font-size:{s * 1.25}px; color:{GREEN}; margin-top:{s * 0.5}px;">G − max(R, B)</div>' +
          row("PURE SCREEN", "MOST", GREEN, s, 1.1) + row("SUBJECT", "NONE", WHITE, s, 1.1) + row("EDGES", "BETWEEN", LIME, s, 1.1))
    card(f, "veil", y + s * 10.0, f"{DK['veil_alpha_measured']:.2f}", GREEN, "MY VEIL'S ALPHA", "TRUE 0.40", TEXT, SOFT)
    rows = [("YES OR NO", round(HK["soft_pixels_mean_error"] * 100), RED), ("HOW MUCH GREENER", round(DK["soft_pixels_mean_error"] * 100), GREEN)]
    panel(f, "err", y + s * 14.6, caps("ERROR ON HAIR AND VEIL", s, SOFT) + hbars(f, rows, w, SOFT, vmax=50, fmt="{}%", idp="eb"))
    f.anim(f"""
inn("#eq", {f.t('greener') - 0.2}); inn("#veil", {f.t('veil') - 0.3});
inn("#err", {f.t('hair') - 0.4}); grow("#eb0-f", {f.t('hair') - 0.2}, 0.8); grow("#eb1-f", {f.t('hair') + 0.2}, 0.8);
""")


# ================================================================== B04 · spill
def b04(f):
    s, ph = f.s_label, f.portrait
    x, y, w = f.hx, f.hy, f.hw
    imgs(f, ["composite-spill", "composite-despill"])
    f.pin("p-sp", "GREEN EDGES", LIME)
    f.pin("p-ds", "SUPPRESSED", WHITE)
    f.mark_hud()
    f.stat("tint", x, y, f'<span id="tint-n">0</span>', "LEVELS OF GREEN TINT · SHIRT EDGES" if not ph else "LEVELS OF GREEN TINT",
           color=LIME, labw=w)
    panel(f, "rule", y + f.s_stat * 2.0, caps("THE FIX", s, SOFT) +
          f'<div class="num" style="font-size:{s * 1.35}px; color:{WHITE}; margin-top:{s * 0.5}px;">G ≤ max(R, B)</div>' +
          caps("GREEN NEVER ABOVE THE BRIGHTER OF RED AND BLUE" if not ph else "GREEN NEVER ABOVE RED OR BLUE", s * 0.9, SOFT,
               f"margin-top:{s * 0.4}px; white-space:normal; line-height:1.35;"))
    f.stat("after", x, y + f.s_stat * 2.0 + s * 6.6, f"{SP['green_excess_after_suppression_0_255']:.0f}", "LEVELS AFTER", color=WHITE,
           size=f.s_stat * 0.8)
    f.anim(f"""
inn("#tint", {f.t('levels') - 0.4}); count("#tint-n", {SP['green_excess_in_shot_0_255']:.0f}, {f.t('levels') - 0.3}, 0.9, 0);
inn("#rule", {f.t('never') - 0.3}); inn("#after", {f.t('zero') - 0.4});
""")


# ================================================================== B05 · why green
def b05(f):
    s, ph = f.s_label, f.portrait
    x, y, w = f.hx, f.hy, f.hw
    imgs(f, ["shot-scarf-green", "alpha-scarf-green"])
    f.data = {"noise": [WG["green"]["channel_noise_0_255"], WG["blue"]["channel_noise_0_255"]]}
    f.pin("p-tile", "ONE SENSOR TILE", SOFT)
    f.pin("p-scarf", "A GREEN SCARF", GREEN)
    f.mark_hud()
    card(f, "half", y, "2×", GREEN, "GREEN PIXELS ON THE SENSOR", "HALF GREEN · A QUARTER RED · A QUARTER BLUE" if not ph else "HALF GREEN · ¼ RED · ¼ BLUE",
         TEXT, SOFT)
    rows = [("GREEN", WG["green"]["channel_noise_0_255"], GREEN), ("BLUE", WG["blue"]["channel_noise_0_255"], BLUE)]
    panel(f, "noise", y + s * 5.4, caps("NOISE IN MY TEST · 0–255" if not ph else "NOISE · MY TEST", s, SOFT) +
          hbars(f, rows, w, SOFT, vmax=8, fmt="{:.1f}", idp="nb"))
    rows2 = [("ON GREEN", WG["green"]["scarf_keyed_out_pct"], RED), ("ON BLUE", WG["blue"]["scarf_keyed_out_pct"], WHITE)]
    panel(f, "scarf", y + s * 12.2, caps("GREEN SCARF KEYED OUT", s, SOFT) + hbars(f, rows2, w, SOFT, vmax=100, fmt="{:.0f}%", idp="sb"))
    f.anim(f"""
inn("#half", {f.t('twice') - 0.3}); inn("#noise", {f.t('noise') - 0.6}); grow("#nb0-f", {f.t('noise') - 0.4}, 0.8); grow("#nb1-f", {f.t('noise') - 0.2}, 0.8);
inn("#scarf", {f.t('scarf') - 0.3}); grow("#sb0-f", {f.t('scarf') + 0.2}, 0.9); grow("#sb1-f", {f.t('blue') - 0.2}, 0.6);
""")


# ================================================================== B06 · lighting
def b06(f):
    s, ph = f.s_label, f.portrait
    x, y, w = f.hx, f.hy, f.hw
    imgs(f, ["shot-uneven", "alpha-uneven", "alpha-difference"])
    f.pin("p-un", "UNEVEN LIGHT", RED)
    f.pin("p-ev", "EVEN LIGHT", WHITE)
    f.mark_hud()
    panel(f, "set", y, caps("MY UNEVEN SCREEN", s, SOFT) + row("DARKER CORNER", f"{LG['darkest_corner_pct']}%", RED, s, 1.2) +
          row("A FOLD IN THE CLOTH", "1", RED, s, 1.2))
    rows = [("UNEVEN", LG["uneven_bg_leak_pct"], RED), ("EVEN", LG["even_bg_leak_pct"], WHITE)]
    panel(f, "leak", y + s * 6.4, caps("BACKGROUND LEFT BEHIND" if ph else "BACKGROUND THE KEY LEFT BEHIND", s, SOFT) +
          hbars(f, rows, w, SOFT, vmax=40, fmt="{:.1f}%", idp="lb", numsize=1.4))
    f.anim(f"""
inn("#set", {f.t('corner') - 0.3}); inn("#leak", {f.t('third') - 0.5}); grow("#lb0-f", {f.t('third') - 0.3}, 0.9);
grow("#lb1-f", {f.t('half') - 0.3}, 0.6);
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
