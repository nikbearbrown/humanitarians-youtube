"""Builds the HyperFrames + three.js compositions for "How MIDI Works" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "a sequencer at night". Deep teal-black; the tune is a glowing player-piano roll; the four parts keep one colour
everywhere (3D and HUD): melody lime, bass orange, chords sky blue, drums rose; message bytes are amber chips.

DATA: the roll is midi.py's own tune (evidence/scene.json: every note's beat, length, key and velocity); the hex is the
first 200 bytes of evidence/tune.mid; every number is from results.json. B01's middle-C message (90 3C 60) is a
labelled example; the tune's own first message (90 40 60) is shown beside it.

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
from hfparts import caps, card, chip_row, panel  # noqa: E402

sheet = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
S = json.loads((HERE / "evidence" / "scene.json").read_text(encoding="utf-8"))
R = S["results"]
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#050B0C", "text": "#F1F7F6", "soft": "#B4C8C6", "dim": "#71878A", "chap": "#C6F35C", "acc": "#FFC24B",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #0F1E20 0%, #0A1416 55%, #050B0C 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #102022 0%, #0A1416 55%, #050B0C 100%)"}
LIME, ORANGE, SKY, ROSE, AMBER = "#C6F35C", "#FF9F43", "#6EC6FF", "#FF6B8A", "#FFC24B"
TEXT, SOFT, DIM = P["text"], P["soft"], P["dim"]
CHAPTER = {"B01": "01 · MESSAGES", "B02": "02 · THE FILE", "B03": "03 · THE WIRE", "B04": "04 · EDITS",
           "B05": "05 · LISTEN", "B06": "06 · RIVALS AGREE"}
PTITLE = {"B01": "Three Bytes a Note", "B02": "A Player-Piano Roll", "B03": "One Note at a Time",
          "B04": "Change a Byte", "B05": "Same File, New Sound", "B06": "Rivals Agree"}
SPARKS = {"B01": "Instructions, not sound.",
          "B02": "A list of timed messages.",
          "B03": "Fast enough that a chord still feels together.",
          "B04": "Edit the instructions, not a recording.",
          "B05": "The file says what; the instrument says how.",
          "B06": "One language, still spoken forty years on."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")
ROLL = {"mel": S["mel"], "bass": S["bass"], "pads": S["pads"], "drums": S["drums"], "spq": S["sec_per_q"]}
BYTES = S["bytes"]
TEMPO_AT = next(i + 3 for i in range(len(BYTES) - 3) if BYTES[i:i + 3] == [0xFF, 0x51, 0x03])
PROG_AT = next(i + 1 for i in range(len(BYTES) - 1) if BYTES[i] == 0xC0)


def hexs(b):
    return f"{b:02X}"


def chip(f, cid, text, col, sub=None, w=None):
    s = f.s_label
    return (f'<div id="{cid}" style="display:flex; flex-direction:column; align-items:center; gap:{s * 0.3}px; {f"width:{w}px;" if w else ""}">'
            f'<div class="num" style="font-size:{s * 2.0}px; padding:{s * 0.35}px {s * 0.6}px; border-radius:{s * 0.3}px; '
            f'background:rgba(255,194,75,0.10); border:{1.5 * f.u}px solid {col}; color:{col};">{text}</div>'
            + (caps(sub, s * 0.9, SOFT, "text-align:center; white-space:normal; line-height:1.3;") if sub else "") + "</div>")


# ================================================================== B01 · messages
def b01(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    f.data = {"press": 60}
    f.mark_hud()
    cw = (w - s * 1.8 - s * 1.2) / 3
    panel(f, "msg", y, caps("MIDDLE C · AN EXAMPLE" if f.portrait else "PRESS MIDDLE C · AN EXAMPLE MESSAGE", s, SOFT, "white-space:normal; line-height:1.35;") +
          f'<div style="display:flex; gap:{s * 0.6}px; margin-top:{s * 0.7}px;">' +
          chip(f, "m0", "90", AMBER, "NOTE ON · CHANNEL 1", cw) + chip(f, "m1", "3C", LIME, "WHICH KEY · 60", cw) +
          chip(f, "m2", "60", SKY, "HOW HARD · 96", cw) + "</div>")
    f.stat("rng", x, y + s * 8.6, '0<span style="font-size:0.5em; margin:0 0.15em; color:#71878A;">–</span>127',
           "KEY, HOW HARD: A BYTE EACH" if f.portrait else "KEY AND HOW HARD: ONE BYTE EACH", color=LIME, size=f.s_stat * 0.85, labw=w)
    if not f.portrait:      # phone: the column must fit; the example message carries the idea
      panel(f, "mine", y + s * 8.6 + f.s_stat * 1.55,
          caps("MY TUNE'S FIRST NOTE", s, SOFT) +
          f'<div class="num" style="font-size:{s * 1.7}px; color:{AMBER}; margin-top:{s * 0.4}px;">{R["first_note_on"]}</div>' +
          caps("NOTE ON · KEY 64 (E) · HOW HARD 96", s * 0.9, SOFT, f"margin-top:{s * 0.35}px; white-space:normal; line-height:1.35;"))
    panel(f, "off", y + s * 8.6 + f.s_stat * 1.55 + s * 6.6,
          f'<div style="display:flex; align-items:center; gap:{s * 0.8}px;">' + chip(f, "o0", "80 3C 40", ROSE) +
          caps("LET GO · NOTE OFF", s, SOFT, "white-space:normal; line-height:1.35;") + "</div>")
    f.anim(f"""
inn("#msg", {f.t('three') - 0.3});
inn("#m0", {f.t('on')}, 0.5); inn("#m1", {f.t('which')}, 0.5); inn("#m2", {f.t('hard')}, 0.5);
inn("#rng", {f.t('range') - 0.1}); inn("#off", {f.t('off') - 0.1});
""" + ("" if f.portrait else f'inn("#mine", {f.t("c") + 0.2});') + """
""")


# ================================================================== B02 · the file
def b02(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    fl = R["file"]
    f.data = {"roll": ROLL}
    f.mark_hud()
    f.stat("bytes", x, y, '<span id="bytes-n">0</span>', "BYTES · MY WHOLE 8-BAR TUNE", color=LIME)
    bw = w - s * 1.8
    frac = R["file"]["bytes"] / R["wav_bytes"]
    panel(f, "cmp", y + f.s_stat * 1.75, caps(f"THE SAME {fl['seconds']:.0f} SECONDS", s, SOFT) +
          f'<div style="margin-top:{s * 0.7}px;">' + caps(f"MIDI FILE · {fl['bytes']:,} BYTES", s * 0.9, LIME) +
          f'<div style="margin-top:{s * 0.25}px; height:{s * 0.5}px; width:{max(frac, 0.004) * bw:.1f}px; min-width:{s * 0.25}px; background:{LIME}; border-radius:{s * 0.1}px; box-shadow:0 0 {s * 0.3}px {LIME};"></div>'
          f'<div style="margin-top:{s * 0.8}px;">' + caps(f"CD-QUALITY AUDIO · {R['wav_bytes']:,} BYTES", s * 0.9, AMBER) +
          f'<div id="cd-f" style="margin-top:{s * 0.25}px; height:{s * 0.5}px; width:{bw:.1f}px; background:{AMBER}; border-radius:{s * 0.1}px; box-shadow:0 0 {s * 0.3}px {AMBER};"></div></div></div>')
    f.stat("ratio", x, y + f.s_stat * 1.75 + s * 8.4, '<span id="ratio-n">0</span>×', "BIGGER AS AUDIO", color=AMBER,
           size=f.s_stat * 0.85)
    if not f.portrait:      # phone: the column must fit; the roll itself shows the parts
      panel(f, "parts", y + f.s_stat * 1.75 + s * 8.4 + f.s_stat * 1.55,
          caps(f"{fl['notes']} NOTES · {fl['messages']} MESSAGES", s, SOFT) +
          chip_row(f, [("MELODY", LIME), ("BASS", ORANGE), ("CHORDS", SKY), ("DRUMS", ROSE)], SOFT))
    f.anim(f"""
""" + ("" if f.portrait else f'inn("#parts", {f.t("tune") - 0.2});') + f"""
inn("#bytes", {(f.t('tune') + 0.4) if f.portrait else (f.t('bytes') - 0.9)}); count("#bytes-n", {fl['bytes']}, {(f.t('tune') + 0.5) if f.portrait else (f.t('bytes') - 0.8)}, 1.2, 0);
inn("#cmp", {f.t('cd') - 0.3}); grow("#cd-f", {f.t('cd')}, 1.2);
inn("#ratio", {f.t('times') - 0.4}); count("#ratio-n", {R['ratio']}, {f.t('times') - 0.3}, 1.2, 0);
""")


# ================================================================== B03 · the wire
def b03(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    ch = R["chord"]
    f.data = {"arrive": [a / 1000 for a in ch["arrive_us_full"]], "notes": ch["notes"]}
    f.mark_hud()
    f.stat("rate", x, y, '<span id="rate-n">0</span>', "BITS A SECOND · THE ORIGINAL CABLE", color=TEXT)
    f.stat("byte", x, y + f.s_stat * 1.75, '320<span style="font-size:0.42em; margin-left:0.18em;">µs</span>',
           "PER BYTE · ≈ 1 ms A NOTE" if f.portrait else "PER BYTE · 3 BYTES ≈ 1 ms PER NOTE", color=AMBER, size=f.s_stat * 0.8, labw=w)
    tw = w - s * 1.8
    ticks = "".join(
        f'<div class="arr" style="position:absolute; left:{a / 4000 * tw - s * 0.2:.1f}px; top:0; width:{s * 0.4}px; height:{s * 1.6}px; border-radius:{s * 0.2}px; '
        f'background:{c}; box-shadow:0 0 {s * 0.3}px {c};"></div>'
        f'<div class="caps arr" style="position:absolute; left:{a / 4000 * tw - s * 1.6:.1f}px; width:{s * 3.2}px; top:{s * 2.0}px; text-align:center; font-size:{s * 0.9}px; color:{c};">{a / 1000:.2f}</div>'
        for a, c in zip(ch["arrive_us_full"], (LIME, ORANGE, SKY, ROSE)))
    panel(f, "chord", y + f.s_stat * 1.75 + f.s_stat * 1.55, caps("A 4-NOTE CHORD ARRIVES · ms", s, SOFT) +
          f'<div style="position:relative; height:{s * (2.9 if f.portrait else 3.2)}px; margin-top:{s * (0.6 if f.portrait else 0.8)}px; border-left:{2 * f.u}px solid {DIM};">{ticks}</div>')
    f.stat("last", x, y + f.s_stat * 1.75 + f.s_stat * 1.55 + s * 7.0,
           '<span id="last-n">0</span><span style="font-size:0.42em; margin-left:0.18em;">ms</span>',
           "LAST NOTE AFTER THE FIRST", color=ROSE, size=f.s_stat * 0.8, labw=w)
    f.anim(f"""
inn("#rate", {f.t('cable') - 0.2}); count("#rate-n", 31250, {f.t('cable')}, 1.3, 0);
inn("#byte", {f.t('byte') - 0.2});
inn("#chord", {f.t('chord') - 0.3}); tl.fromTo(".arr", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, stagger: 0.3 }}, {f.t('chord') + 0.2});
inn("#last", {f.t('last') - 0.1}); count("#last-n", {(ch['arrive_us_full'][-1] - ch['arrive_us_full'][0]) / 1000:.2f}, {f.t('three') - 0.6}, 0.9, 2);
""")


# ================================================================== B04 · edits
def b04(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    ed = R["edits"]
    new_t = [0x05, 0xB8, 0xD8]      # 375,000 us a beat = 160 BPM (midi.py build(tempo_us=375000))
    f.data = {"bytes": BYTES, "tempo_at": TEMPO_AT, "prog_at": PROG_AT, "new_t": new_t, "new_p": 81}
    f.mark_hud()

    def hexrow(cid, lab, old, new, col):
        return (f'<div id="{cid}" style="margin-top:{s * 0.7}px;">' + caps(lab, s * 0.9, SOFT) +
                f'<div style="display:flex; align-items:center; gap:{s * 0.5}px; margin-top:{s * 0.3}px; flex-wrap:wrap;">'
                f'<span class="num" style="font-size:{s * 1.5}px; color:{DIM};">{old}</span>'
                f'<span class="caps" style="font-size:{s * 1.0}px; color:{SOFT};">→</span>'
                f'<span class="num" id="{cid}-n" style="font-size:{s * 1.5}px; color:{col};">{new}</span></div></div>')
    panel(f, "tempo", y, caps("TEMPO · 120 → 160 BPM" if f.portrait else "TEMPO · 120 → 160 BEATS A MINUTE", s, SOFT, "white-space:normal; line-height:1.35;") +
          hexrow("tr", "MICROSECONDS PER BEAT", " ".join(hexs(b) for b in BYTES[TEMPO_AT:TEMPO_AT + 3]), " ".join(hexs(b) for b in new_t), AMBER))
    f.stat("tb", x, y + s * 7.2, f'{ed["tempo_bytes_changed"]}', "BYTES CHANGED · THE WHOLE SONG SPEEDS UP", color=AMBER,
           size=f.s_stat * 0.85, labw=w)
    panel(f, "prog", y + s * 7.2 + f.s_stat * 1.6, caps("INSTRUMENT · 1 BYTE" if f.portrait else "THE MELODY'S INSTRUMENT", s, SOFT) +
          hexrow("pr", "PROGRAM NUMBER", f"C0 {hexs(BYTES[PROG_AT])}", "C0 51", LIME))
    if not f.portrait:
      f.stat("pb", x, y + s * 14.4 + f.s_stat * 1.6, f'{ed["program_bytes_changed"]}', "BYTE CHANGED", color=LIME,
           size=f.s_stat * 0.85)
    f.anim(f"""
inn("#tempo", {f.t('tempo') - 0.3}); inn("#tb", {f.t('three') - 0.2});
inn("#prog", {f.t('swap') - 0.2});
""" + ("" if f.portrait else f'inn("#pb", {f.t("one") - 0.2});') + """
""")


# ================================================================== B05 · listen
HP_SVG = ('<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M8 30 v-6 a16 16 0 0 1 32 0 v6" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round"/>'
          '<rect x="5" y="27" width="9" height="14" rx="3" fill="currentColor"/><rect x="34" y="27" width="9" height="14" rx="3" fill="currentColor"/></svg>')


def b05(f):
    s, u = f.s_label, f.u
    x, y, w = f.hx, f.hy, f.hw
    props = BEATS["B05"]["shot"]["remotion"]["props"]
    win = [{"from": round(l["from"] * f.D, 3), "to": round(l["to"] * f.D, 3)} for l in props.get("listen", [])]
    f.data = {"roll": ROLL, "win": win}
    f.mark_hud()
    f.add(f'<div id="hp" class="glass" style="left:{x}px; top:{y}px; width:{w}px; display:flex; align-items:center; gap:{s * 0.9}px; padding:{s * 0.7}px {s * 0.9}px;">'
          f'<div style="flex:none; width:{s * 2.6}px; height:{s * 2.6}px; color:{AMBER};">{HP_SVG}</div>'
          f'<div>{caps("NOW PLAYING", s, SOFT)}<div id="now" class="serif" style="font-size:{s * 1.6}px; margin-top:{s * 0.2}px; color:{TEXT};">—</div></div></div>')
    mine = "" if f.portrait else "MY "      # phone: without "MY" the line fits, so the number doesn't wrap alone
    rows = [("r0", SKY, "SOFT PIANO", f"SAME 1,348 BYTES · {mine}INSTRUMENT 1"),
            ("r1", AMBER, "BRIGHT PLUCK", f"SAME 1,348 BYTES · {mine}INSTRUMENT 2")]
    for i, (rid, col, head, sub) in enumerate(rows):
        f.add(f'<div id="{rid}" class="glass" style="left:{x}px; top:{y + s * (5.2 + i * 4.3)}px; width:{w}px; padding:{s * 0.6}px {s * 0.9}px;">'
              f'<div style="display:flex; align-items:center; gap:{s * 0.5}px;"><span style="width:{s * 0.55}px; height:{s * 0.55}px; border-radius:50%; background:{col}; box-shadow:0 0 {10 * u}px {col};"></span>'
              + caps(head, s, col) + "</div>" + caps(sub, s * 0.9, SOFT, f"margin-top:{s * 0.35}px; white-space:normal; line-height:1.35;") + "</div>")
    if not f.portrait:
      f.add(f'<div id="same" class="glass" style="left:{x}px; top:{y + s * 14.4}px; width:{w}px; padding:{s * 0.6}px {s * 0.9}px;">'
          + caps("THE NOTES DON'T CHANGE · THE SOUND DOES", s * 0.95, TEXT, "white-space:normal; line-height:1.35;") + "</div>")
    js = f'inn("#hp", {max(f.t("same") - 0.4, 0.2)}); inn("#r0", {f.t("piano")}); inn("#r1", {f.t("pluck")});\n'
    labels = ["Soft piano", "Bright pluck"]
    for i, wv in enumerate(win):
        js += (f'tl.call(function () {{ q("#now").textContent = "{labels[i]}"; }}, null, {wv["from"]});'
               f'tl.call(function () {{ q("#now").textContent = "{labels[i - 1] if i else "—"}"; }}, null, {wv["from"] - 0.001});\n')
        js += f'tl.to("#r{i}", {{ borderColor: "{rows[i][1]}", duration: 0.3 }}, {wv["from"]}); tl.to("#r{i}", {{ borderColor: "rgba(255,255,255,0.14)", duration: 0.3 }}, {wv["to"]});\n'
    if win and not f.portrait:
        js += f'inn("#same", {win[1]["from"] + 1.0 if len(win) > 1 else win[0]["to"]});\n'
    f.anim(js)


# ================================================================== B06 · rivals agree
def b06(f):
    s = f.s_label
    f.data = {}
    f.mark_hud()
    y = f.hy
    ph = f.portrait         # phone: one line each so the three cards fit the column
    card(f, "c81", y, "1981", LIME, "MIDI IS PROPOSED", "RIVAL MAKERS, ONE LANGUAGE" if ph else "A SHARED LANGUAGE FOR RIVAL MAKERS", TEXT, SOFT)
    card(f, "c83", y + s * 5.4, "1983", AMBER, "PLAYED TOGETHER" if ph else "JANUARY · PLAYED TOGETHER IN PUBLIC",
         "SEQUENTIAL CIRCUITS + ROLAND" if ph else "A SEQUENTIAL CIRCUITS SYNTH AND A ROLAND SYNTH", TEXT, SOFT)
    card(f, "now", y + s * 10.8, "NOW", SKY, "THE SAME MESSAGES", "USB AND BLUETOOTH" if ph else "KEYBOARDS AND MUSIC APPS · USB AND BLUETOOTH", TEXT, SOFT)
    f.anim(f'inn("#c81", {f.t("1981") - 0.3}); inn("#c83", {f.t("1983") - 0.2}); inn("#now", {f.t("forty") - 0.2});')


BUILDERS = {"B01": b01, "B02": b02, "B03": b03, "B04": b04, "B05": b05, "B06": b06}

if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if a.startswith("B")] or None
    dst = HERE / "hyperframes" / "assets" / "kit3.js"
    if not dst.exists() or dst.read_bytes() != (KIT / "kit3.js").read_bytes():     # only when changed (mtime drives re-renders)
        shutil.copy(KIT / "kit3.js", dst)
    hfkit.build(LOOK, BUILDERS, only)
    if "--render" in sys.argv:
        hfkit.render(LOOK, BUILDERS, only, aspects=[a for a in ("l", "v") if f"--{a}" in sys.argv] or ("l", "v"))
