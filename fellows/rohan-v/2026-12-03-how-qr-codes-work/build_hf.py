"""Builds the HyperFrames + three.js compositions for "How QR Codes Work" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "a code on a lightbox". Near-black graphite; the code's modules are raised tiles, coloured by job, the same in
3D and HUD: corner squares amber, timing cyan, alignment violet, format pink, data white; destroyed = red,
repaired = green. Source Serif 4 titles, Inter HUD.

DATA: every grid drawn is qr.py's own output (evidence/scene.json: the level-M code, the level-H code, the eight
masked versions, the fill order, the destroyed codewords of the damage picture); numbers from results.json.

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
from hfparts import caps, card, chip_row, hbars, panel  # noqa: E402

sheet = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
S = json.loads((HERE / "evidence" / "scene.json").read_text(encoding="utf-8"))
R = S["results"]
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#07090C", "text": "#F3F5F7", "soft": "#B9C3CC", "dim": "#76818C", "chap": "#FFB547", "acc": "#4FD1FF",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #161C24 0%, #0D1117 55%, #07090C 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #171D25 0%, #0D1117 55%, #07090C 100%)"}
AMBER, CYAN, VIOLET, PINK, RED, GREEN = "#FFB547", "#4FD1FF", "#B79CFF", "#FF6FA8", "#FF5A5A", "#5CE19A"
TEXT, SOFT, DIM = P["text"], P["soft"], P["dim"]
CHAPTER = {"B01": "01 · PARTS", "B02": "02 · DATA", "B03": "03 · MASK", "B04": "04 · REPAIR",
           "B05": "05 · LOGO", "B06": "06 · ORIGIN"}
PTITLE = {"B01": "Squares With Jobs", "B02": "Snaking Through", "B03": "Eight Masks", "B04": "Built to Be Scratched",
          "B05": "Room for a Logo", "B06": "From Car Parts"}
SPARKS = {"B01": "Three corners tell the camera where and which way.",
          "B02": "Two columns at a time, from the bottom right.",
          "B03": "Lowest penalty wins.",
          "B04": "Spare bytes rebuild the ones you lose.",
          "B05": "To the scanner, a logo is just damage.",
          "B06": "A link in disguise: check it before you tap."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")


def grid(code):
    return {"n": code["n"], "M": code["M"], "K": code["K"]}


def order_cw(code):
    """Fill order as [r, c, codeword index] (8 bits a codeword); remainder bits get -1."""
    nb = {2: 44, 3: 70, 4: 100}[code["version"]] * 8
    return [[r, c, i // 8 if i < nb else -1] for r, c, i in code["order"]]


# ================================================================== B01 · parts
def b01(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    f.data = {"code": grid(S["M"])}
    k = R["M"]["kinds"]
    f.mark_hud()
    if not f.portrait:      # phone: the size goes into the panel heading (the column must fit)
        f.stat("size", x, y, '29<span style="font-size:0.5em; margin:0 0.12em; color:#76818C;">×</span>29',
               "MODULES · MY LEVEL-M CODE", color=TEXT)
    y0 = y if f.portrait else y + f.s_stat * 1.75
    rows = [("CORNER SQUARES", k["finder"] + k["separator"], AMBER), ("TIMING STRIPES", k["timing"], CYAN),
            ("ALIGNMENT SQUARE", k["alignment"], VIOLET), ("FORMAT INFO", k["format"] + k["dark"], PINK),
            ("DATA", k["data"], TEXT)]
    panel(f, "parts", y0, caps("29 × 29 = 841 MODULES" if f.portrait else "841 MODULES, BY JOB", s, SOFT) +
          hbars(f, rows, w, SOFT, idp="pb", numsize=1.0 if f.portrait else 1.25, gap=0.3 if f.portrait else 0.55))
    # the 1:1:3:1:1 stripe read across a corner square
    sw = (w - s * 1.8)
    seg = [(1, "#F3F5F7"), (1, "#0D1117"), (3, "#F3F5F7"), (1, "#0D1117"), (1, "#F3F5F7")]
    xx, rects = 0.0, ""
    for i, (u_, c_) in enumerate(seg):
        ww = u_ / 7 * sw
        rects += (f'<div class="rat" style="position:absolute; left:{xx:.1f}px; top:0; width:{ww:.1f}px; height:{s * 1.1}px; background:{c_ if c_ != "#F3F5F7" else AMBER}; '
                  f'border:{2 * f.u}px solid {AMBER}; opacity:{1 if c_ != "#0D1117" else 0.9};"></div>'
                  f'<div class="caps rat" style="position:absolute; left:{xx:.1f}px; width:{ww:.1f}px; top:{s * 1.45}px; text-align:center; font-size:{s * 1.0}px; color:{AMBER};">{u_}</div>')
        xx += ww
    panel(f, "ratio", y0 + s * 13.6, caps("ACROSS A CORNER SQUARE", s, SOFT) +
          f'<div style="position:relative; height:{s * (2.5 if f.portrait else 2.7)}px; margin-top:{s * 0.6}px;">{rects}</div>' +
          ("" if f.portrait else caps("RARE IN PRINT, EASY TO SPOT", s * 0.9, DIM, f"margin-top:{s * 0.2}px;")))
    if not f.portrait:
        f.anim(f'inn("#size", {f.t("grid") - 0.3});')
    f.anim(f"""
inn("#parts", {f.t('mine') + 0.3 if not f.portrait else f.t('grid') - 0.3});
grow("#pb0-f", {f.t('corners')}, 0.8); grow("#pb1-f", {f.t('corners') + 0.15}, 0.8); grow("#pb2-f", {f.t('corners') + 0.3}, 0.8);
grow("#pb3-f", {f.t('corners') + 0.45}, 0.8); grow("#pb4-f", {f.t('corners') + 0.6}, 0.8);
inn("#ratio", {f.t('stripes') - 0.2});
tl.fromTo(".rat", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, stagger: 0.12 }}, {f.t('stripes') + 0.3});
""")


# ================================================================== B02 · data (the zig-zag)
def b02(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    f.data = {"code": grid(S["M"]), "order": order_cw(S["M"])}
    f.mark_hud()
    msg = R["message"]
    f.stat("bytes", x, y, '<span id="bytes-n">0</span>', "BYTES IN MY LINK", color=TEXT)
    chips = "".join(f'<span class="bc" style="display:inline-flex; justify-content:center; align-items:center; width:{s * 1.25}px; height:{s * 1.5}px; '
                    f'border-radius:{s * 0.2}px; background:rgba(255,255,255,0.06); border:{1.5 * f.u}px solid rgba(255,255,255,0.14); '
                    f'font-family:Inter; font-weight:700; font-size:{s * 0.95}px; color:{TEXT};">{ch}</span>' for ch in msg)
    panel(f, "msg", y + f.s_stat * 1.75, caps("ONE BYTE PER CHARACTER", s, SOFT) +
          f'<div style="display:flex; flex-wrap:wrap; gap:{s * 0.22}px; margin-top:{s * 0.6}px;">{chips}</div>' +
          caps("+ A SHORT HEADER" if f.portrait else "+ A SHORT HEADER: MODE AND LENGTH", s * 0.9, DIM, f"margin-top:{s * 0.6}px; white-space:normal; line-height:1.35;"))
    m = R["M"]
    panel(f, "split", y + f.s_stat * 1.75 + s * (9.6 if not f.portrait else 12.2),
          caps("CODEWORDS IN THE GRID", s, SOFT) +
          f'<div style="display:flex; height:{s * 0.9}px; margin-top:{s * 0.7}px; border-radius:{s * 0.2}px; overflow:hidden;">'
          f'<div id="sp-d" style="width:{m["data_cw"] / (m["data_cw"] + m["ec_cw"]) * 100:.1f}%; background:{TEXT};"></div>'
          f'<div id="sp-e" style="flex:1; background:{GREEN}; opacity:0.85;"></div></div>' +
          chip_row(f, [(f"DATA · {m['data_cw']}", TEXT), (f"SPARES · {m['ec_cw']}", GREEN)], SOFT))
    f.anim(f"""
inn("#bytes", {f.t('bytes') - 0.4}); count("#bytes-n", {len(msg.encode())}, {f.t('bytes')}, 1.3, 0);
inn("#msg", {f.t('bytes') - 0.1});
tl.fromTo(".bc", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, stagger: 0.05, ease: "expo.out" }}, {f.t('bytes')});
inn("#split", {f.t('header') - 0.2}); grow("#sp-d", {f.t('header')}, 0.9);
""")


# ================================================================== B03 · masks
def b03(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    ms = R["masks"]
    f.data = {"code": grid(S["M"]), "unmasked": S["M"]["unmasked"], "masked": S["masked_M"], "chosen": ms["chosen"]}
    f.mark_hud()
    rows = [(f"MASK {i}", v, AMBER if i == ms["chosen"] else DIM) for i, v in enumerate(ms["totals"])]
    nomask = sum(ms["unmasked_penalty"])
    rows.append(("NO MASK", nomask, RED))
    if f.portrait:          # phone: nine bars don't fit the column; the scores as a 3 x 3 grid of chips
        cells = "".join(f'<div id="ms{i}" style="display:flex; flex-direction:column; align-items:center; padding:{s * 0.35}px 0; border-radius:{s * 0.25}px; '
                        f'border:{1.5 * f.u}px solid {col if col != DIM else "transparent"};">'
                        f'<span class="caps" style="font-size:{s * 0.9}px; color:{TEXT};">{lab}</span>'
                        f'<span class="num" style="font-size:{s * 1.5}px; color:{col if col != DIM else TEXT}; margin-top:{s * 0.2}px;">{v}</span></div>'
                        for i, (lab, v, col) in enumerate(rows))
        panel(f, "scores", y, caps("PENALTY · LOWER IS CLEANER", s, SOFT) +
              f'<div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:{s * 0.4}px; margin-top:{s * 0.6}px;">{cells}</div>')
    else:
        panel(f, "scores", y, caps("PENALTY SCORE · LOWER IS CLEANER", s, SOFT, "white-space:normal; line-height:1.35;") +
              hbars(f, rows, w, SOFT, vmax=max(ms["totals"] + [nomask]), idp="ms", numsize=1.0, gap=0.3))
    if not f.portrait:      # phone: the bars already show 509 and 867; the column must fit
        f.stat("win", x, y + s * 20.5, '<span id="win-n">0</span>',
               f"MASK {ms['chosen']} WINS · NO MASK SCORED {nomask}", color=AMBER, size=f.s_stat * 0.85, labw=w)
    js = f'inn("#scores", {f.t("eight") - 0.3});\n'
    for i in range(9):
        js += (f'inn("#ms{i}", {f.t("flips") + 0.12 * i}, 0.5);\n' if f.portrait else f'grow("#ms{i}-f", {f.t("flips") + 0.12 * i}, 0.6);\n')
    if not f.portrait:
        js += f'inn("#win", {f.t("zero") - 0.2}); count("#win-n", {ms["totals"][ms["chosen"]]}, {f.t("zero")}, 1.0, 0);\n'
    js += f'tl.to("#ms8", {{ opacity: 1 }}, {f.t("none")}); tl.fromTo("#ms8", {{ scale: 1 }}, {{ scale: 1.03, duration: 0.25, yoyo: true, repeat: 1 }}, {f.t("none")});\n'
    f.anim(js)


# ================================================================== B04 · repair
def b04(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    h = R["H"]
    dm = R["damage"]
    f.data = {"code": grid(S["H"]), "order": order_cw(S["H"]), "hit": S["damage_cw"]["H"]}
    f.mark_hud()
    panel(f, "share", y, caps("LEVEL H · 100 CODEWORDS", s, SOFT) +
          f'<div style="display:flex; height:{s * 0.9}px; margin-top:{s * 0.7}px; border-radius:{s * 0.2}px; overflow:hidden;">'
          f'<div style="width:{h["data_cw"]}%; background:{TEXT};"></div><div id="sh-e" style="flex:1; background:{GREEN}; opacity:0.85;"></div></div>' +
          chip_row(f, [(f"DATA · {h['data_cw']}", TEXT), (f"SPARES · {h['ec_cw']}", GREEN)], SOFT))
    f.stat("fix", x, y + s * 6.3, '<span id="fix-n">0</span>%', "MY CODE · IF THE DAMAGE IS SPREAD EVENLY", color=GREEN,
           size=f.s_stat * 0.9, labw=w)
    agree = min(dm[lv]["agree"] for lv in "LMQH") * 100
    f.stat("agree", x, y + s * 6.3 + f.s_stat * 1.9, f'<span id="agree-n">0</span>%',
           "OF TRIALS · DECODER MATCHED THE MATHS", color=CYAN, size=f.s_stat * 0.7, labw=w)
    f.data["agree"] = round(agree, 1)
    f.anim(f"""
inn("#share", {f.t('levels') - 0.3}); grow("#sh-e", {f.t('thirds') - 0.4}, 0.9);
inn("#fix", {f.t('third') - 0.3}); count("#fix-n", {dm['H']['theory_pct']:.0f}, {f.t('third')}, 1.0, 0);
inn("#agree", {f.t('maths') - 0.2}); count("#agree-n", {agree:.1f}, {f.t('maths')}, 1.2, 1);
""")


# ================================================================== B05 · logo
def b05(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    lg = R["logo"]
    f.data = {"code": grid(S["H"]), "side": lg["H"]["side"], "codeL": grid(S["L"]), "sideL": lg["L"]["side"]}
    f.mark_hud()
    f.stat("side", x, y, '<span id="side-n">0</span><span style="font-size:0.5em; margin:0 0.12em; color:#76818C;">×</span><span id="side-m">0</span>',
           "BLANK SQUARE THAT STILL SCANNED · LEVEL H", color=GREEN, labw=w)
    rows = [(f"LEVEL {lv}", lg[lv]["side"], col) for lv, col in (("L", RED), ("M", SOFT), ("Q", CYAN), ("H", GREEN))]
    panel(f, "logos", y + f.s_stat * 1.75 + s * 1.4, caps("WIDEST BLANK CENTRE, IN MODULES", s, SOFT, "white-space:normal; line-height:1.35;") +
          hbars(f, rows, w, SOFT, vmax=14, fmt="{}", idp="lg", numsize=1.05))
    if not f.portrait:      # phone: the column must fit; the bars already carry the numbers
      panel(f, "area", y + f.s_stat * 1.75 + s * 13.4,
          caps(f"LEVEL H · {lg['H']['area_pct']:.1f}% OF THE CODE BLANK", s, GREEN, "white-space:normal; line-height:1.35;") +
          caps(f"LEVEL L · {lg['L']['area_pct']:.1f}%", s * 0.9, SOFT, f"margin-top:{s * 0.4}px;"))
    f.anim(f"""
inn("#side", {f.t('damage') + 1.2}); count("#side-n", {lg['H']['side']}, {f.t('damage') + 1.4}, 1.4, 0); count("#side-m", {lg['H']['side']}, {f.t('damage') + 1.4}, 1.4, 0);
inn("#logos", {f.t('thirteen') + 0.2});
grow("#lg3-f", {f.t('thirteen') + 0.3}, 0.7); grow("#lg2-f", {f.t('thirteen') + 0.5}, 0.7); grow("#lg1-f", {f.t('thirteen') + 0.7}, 0.7);
grow("#lg0-f", {f.t('four') - 0.6}, 0.6);
""" + ("" if f.portrait else f'inn("#area", {f.t("thirteen") + 1.4});'))


# ================================================================== B06 · origin
def b06(f):
    s = f.s_label
    f.data = {"code": grid(S["M"])}
    f.mark_hud()
    y = f.hy
    card(f, "c94", y, "1994", AMBER, "DENSO WAVE", "A TOYOTA GROUP PARTS MAKER · TO TRACK CAR PARTS", TEXT, SOFT)
    card(f, "pat", y + s * 5.4, "FREE", CYAN, "PATENTED, NOT ENFORCED", "ANYONE CAN MAKE THEM", TEXT, SOFT)
    card(f, "chk", y + s * 10.8, "LINK", PINK, "A QR CODE IS A LINK", "CHECK WHERE IT GOES BEFORE YOU TAP", TEXT, SOFT)
    f.anim(f'inn("#c94", {f.t("denso") - 0.2}); inn("#pat", {f.t("patent") - 0.3}); inn("#chk", {f.t("link") - 0.3});')


BUILDERS = {"B01": b01, "B02": b02, "B03": b03, "B04": b04, "B05": b05, "B06": b06}

if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if a.startswith("B")] or None
    dst = HERE / "hyperframes" / "assets" / "kit3.js"
    if not dst.exists() or dst.read_bytes() != (KIT / "kit3.js").read_bytes():     # only when changed (mtime drives re-renders)
        shutil.copy(KIT / "kit3.js", dst)
    hfkit.build(LOOK, BUILDERS, only)
    if "--render" in sys.argv:
        hfkit.render(LOOK, BUILDERS, only, aspects=[a for a in ("l", "v") if f"--{a}" in sys.argv] or ("l", "v"))
