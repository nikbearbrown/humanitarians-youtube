"""Builds the HyperFrames + three.js compositions for "How ZIP Files Work" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "the type case". Warm near-black; a file is a wall of small letter blocks that can fold away and come back.
Colour keeps one meaning everywhere (3D and HUD): plain letters cream, repeats and copies orange, short codes and savings
mint, no saving or growth red. Source Serif 4 titles, Inter HUD.

DATA: the wall is the test song itself (one block per letter), the copies, codes and sizes are zipfiles.py's own output.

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

P = {"bg": "#0A0705", "text": "#F7F1E6", "soft": "#C6BBA8", "dim": "#857A69", "chap": "#FF9A3D", "acc": "#FF9A3D",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #221A12 0%, #130E09 55%, #0A0705 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #241B13 0%, #130E09 55%, #0A0705 100%)"}
CREAM, ORANGE, MINT, RED = "#F7F1E6", "#FF9A3D", "#6FE3B2", "#FF5A5F"
TEXT, SOFT, DIM = P["text"], P["soft"], P["dim"]
CHAPTER = {"B01": "01 · REPEATS", "B02": "02 · COPY", "B03": "03 · SHORT CODES", "B04": "04 · NOTHING LOST",
           "B05": "05 · WHAT SHRINKS", "B06": "06 · THE LIMIT"}
PTITLE = {"B01": "Files Repeat", "B02": "Go Back and Copy", "B03": "Shorter Codes", "B04": "Nothing Is Lost",
          "B05": "Depends on the File", "B06": "The Limit"}
SPARKS = {"B01": "You already read that chorus.",
          "B02": "Don't write it twice. Point back.",
          "B03": "Common letters should be cheap.",
          "B04": "Smaller, and exactly the same.",
          "B05": "Squeezed files have nothing left to give.",
          "B06": "Something has to get longer."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")
F, G = M["files"], M["song"]
C1, C2 = G["biggest_copies"][0], G["biggest_copies"][1]


def row(label, value, col, s, big=1.4):
    return (f'<div style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.45}px;">'
            f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{label}</span>'
            f'<span class="num" style="font-size:{s * big}px; color:{col};">{value}</span></div>')


def song(f, **kw):
    f.data = {"text": G["text"], "chorus": G["chorus_starts"], "clen": G["chorus_chars"], **kw}


# ================================================================== B01 · repeats
def b01(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    song(f)
    for i in range(3):
        f.pin(f"p-c{i}", f"CHORUS {i + 1}", ORANGE)
    f.mark_hud()
    f.stat("chars", x, y, '<span id="chars-n">0</span>', "CHARACTERS IN MY TEST SONG" if not ph else "CHARACTERS IN MY SONG", color=CREAM, labw=w)
    card(f, "ch", y + s * 7, "3×", ORANGE, "THE SAME CHORUS", f"{G['chorus_chars']} CHARACTERS EACH TIME", TEXT, SOFT)
    panel(f, "plain", y + s * 12, caps("SAVED AS PLAIN TEXT", s, SOFT) + row("EVERY LETTER", "1 byte", CREAM, s, 1.5) + row("THE WHOLE SONG", f"{G['chars']:,} bytes", CREAM, s, 1.5))
    f.anim(f"""
inn("#chars", {f.t('chars') - 0.5}); count("#chars-n", {G['chars']}, {f.t('chars') - 0.4}, 1.1, 0);
inn("#ch", {f.t('three') - 0.4}); inn("#plain", {f.t('plain') - 0.3});
""")


# ================================================================== B02 · copy
def b02(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    song(f, copies=[dict(at=c["at"], length=c["length"], back=c["back"]) for c in (C1, C2)])
    f.pin("p-note", "NOTE", ORANGE)
    f.mark_hud()
    panel(f, "note", y, caps("THE NOTE", s, SOFT) + f'<div id="n1">{row("GO BACK", C1["back"], ORANGE, s, 2.2)}</div><div id="n2">{row("COPY", C1["length"], ORANGE, s, 2.2)}</div>')
    f.stat("by", x, y + s * 9, f'{C1["length"]} → <span style="color:{ORANGE}">{C1["note_bits"] // 8}</span>', "BYTES FOR THE SECOND CHORUS" if not ph else "BYTES, SECOND CHORUS", color=CREAM, labw=w)
    f.anim(f"""
inn("#note", {f.t('note') - 0.3}); tl.set("#n1, #n2", {{ opacity: 0.12 }}, 0); tl.to("#n1", {{ opacity: 1, duration: 0.4 }}, {f.t('go') - 0.1});
tl.to("#n2", {{ opacity: 1, duration: 0.4 }}, {f.t('copy') - 0.1}); inn("#by", {f.t('bytes') - 0.6});
""")


# ================================================================== B03 · short codes
def b03(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    L = G["codes"]
    f.data = {"rows": [dict(ch=c, code=L[c], ascii=format(ord(c), "08b")) for c in ("e", "t", "w", "k", "J")]}
    f.mark_hud()
    card(f, "p8", y, "8", CREAM, "BITS FOR EVERY LETTER", "PLAIN TEXT", TEXT, SOFT)
    rows = [("SMALL E", len(L["e"]), MINT), ("SMALL K", len(L["k"]), CREAM), ("CAPITAL J", len(L["J"]), RED)]
    panel(f, "zp", y + s * 5.6, caps("BITS IN MY SONG'S ZIP", s, SOFT) + hbars(f, rows, w, SOFT, vmax=9, fmt="{}", idp="cb", numsize=1.7))
    f.anim(f"""
inn("#p8", {f.t('eight') - 0.4}); inn("#zp", {f.t('common') - 0.4}); tl.set("#cb0, #cb1, #cb2", {{ opacity: 0.15 }}, 0);
tl.to("#cb1", {{ opacity: 1, duration: 0.3 }}, {f.t('rare') - 0.1}); grow("#cb1-f", {f.t('rare')}, 0.7);
tl.to("#cb0", {{ opacity: 1, duration: 0.3 }}, {f.t('e') - 0.2}); grow("#cb0-f", {f.t('e') - 0.1}, 0.7);
tl.to("#cb2", {{ opacity: 1, duration: 0.3 }}, {f.t('j') - 0.2}); grow("#cb2-f", {f.t('j') - 0.1}, 0.7);
""")


# ================================================================== B04 · nothing lost
def b04(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    z = F["song.txt"]
    song(f, zip=z["zip_bytes"])
    f.pin("p-zip", "THE ZIP", MINT)
    f.mark_hud()
    rows = [("THE SONG", z["bytes"], CREAM), ("THE ZIP", z["zip_bytes"], MINT)]
    panel(f, "sz", y, caps("BYTES", s, SOFT) + hbars(f, rows, w, SOFT, fmt="{:,}", idp="zb", numsize=1.6))
    card(f, "same", y + s * 9, "100%", MINT, "THE SAME BYTES BACK", "BY 3 OTHER PROGRAMS" if ph else "3 OTHER PROGRAMS CHECKED", TEXT, SOFT, big_size=1.7)
    f.anim(f"""
inn("#sz", {f.t('from') - 0.4}); grow("#zb0-f", {f.t('from') - 0.2}, 0.8); tl.set("#zb1", {{ opacity: 0.12 }}, 0);
tl.to("#zb1", {{ opacity: 1, duration: 0.3 }}, {f.t('to') - 0.2}); grow("#zb1-f", {f.t('to') - 0.1}, 0.8); inn("#same", {f.t('three') - 0.2});
""")


# ================================================================== B05 · what shrinks
TYPES = [("TABLE", "practice-log.csv", "table"), ("NOTES", "readmes.txt", "notes"), ("WAV", "tune.wav", "sound"), ("MP3", "tune.mp3", "mp3"), ("JPEG", "picture.jpg", "mp3")]


def b05(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"types": [dict(id=f"p-t{i}", left=F[k]["zip_bytes"] / F[k]["bytes"], cue=c) for i, (_, k, c) in enumerate(TYPES)]}
    for i, (lab, _, _) in enumerate(TYPES):
        f.pin(f"p-t{i}", lab, SOFT, size=s * (0.9 if ph else 0.92))
    f.mark_hud()
    names = ["PRACTICE TABLE", "MY NOTES", "RAW SOUND, WAV", "MP3", "JPEG"]
    rows = [(n, F[k]["smaller_pct"], MINT if F[k]["smaller_pct"] > 50 else CREAM if F[k]["smaller_pct"] > 5 else RED) for n, (_, k, _) in zip(names, TYPES)]
    panel(f, "sv", y, caps("HOW MUCH SMALLER", s, SOFT) + hbars(f, rows, w, SOFT, vmax=100, fmt="{:.0f}%", idp="tb", numsize=1.4, gap=0.7))
    js = "".join(f'tl.to("#tb{i}", {{ opacity: 1, duration: 0.3 }}, {f.t(c) - 0.1 + (0.5 if i == 4 else 0)}); grow("#tb{i}-f", {f.t(c) + (0.5 if i == 4 else 0)}, 0.8);\n' for i, (_, _, c) in enumerate(TYPES))
    f.anim(f"""inn("#sv", {f.t('table') - 0.5}); tl.set("#tb0, #tb1, #tb2, #tb3, #tb4", {{ opacity: 0.12 }}, 0);
{js}""")


# ================================================================== B06 · the limit
def b06(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    z = F["random.bin"]
    f.pin("p-8", "8 FILES, 3 BITS LONG", CREAM)
    f.pin("p-7", "7 SHORTER FILES", MINT)
    f.mark_hud()
    f.stat("grew", x, y, f'+{z["zip_bytes"] - z["bytes"]}', f"BYTES BIGGER, OF {z['bytes']:,}" if ph else f"BYTES BIGGER, FROM {z['bytes']:,}", color=RED, labw=w)
    panel(f, "pg", y + s * 8, caps("NO ROOM FOR EVERYONE", s, SOFT) + row("3-BIT FILES", 8, CREAM, s, 2.0) + f'<div id="p7">{row("SHORTER FILES", 7, MINT, s, 2.0)}</div>')
    f.anim(f"""
inn("#grew", {f.t('bigger') - 0.4}); inn("#pg", {f.t('eight') - 0.4}); tl.set("#p7", {{ opacity: 0.12 }}, 0); tl.to("#p7", {{ opacity: 1, duration: 0.4 }}, {f.t('seven') - 0.1});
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
