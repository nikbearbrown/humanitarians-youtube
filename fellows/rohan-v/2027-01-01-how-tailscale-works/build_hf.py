"""Builds the HyperFrames + three.js compositions for "How Tailscale Works" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "two houses at night". Deep petrol blue, lamp-lit devices, glass router walls.
Colour keeps one meaning everywhere (3D and HUD): the phone amber, the computer sky blue, secrets gold-white, anything that
gets through green, anything blocked or unreadable coral. Source Serif 4 titles, Inter HUD.

DATA: counts are tailscale_test.py's; the door wall has one dot for every one of the 65,535 doors, with 256 opened at random.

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
import hfkit  # noqa: E402
from hfparts import caps, hbars, panel  # noqa: E402

sheet = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
M = json.loads((HERE / "evidence" / "measurements.json").read_text(encoding="utf-8"))
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#04080D", "text": "#EFF5FA", "soft": "#AABCCB", "dim": "#6C8094", "chap": "#FFC06A", "acc": "#FFC06A",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #10283B 0%, #08121B 52%, #04080D 92%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #112A3E 0%, #08121B 52%, #04080D 92%)"}
AMBER, SKY, GOLD, GREEN, CORAL = "#FFB454", "#6CC4FF", "#FFE9B0", "#62E0A0", "#FF6F61"
TEXT, SOFT = P["text"], P["soft"]
CHAPTER = {"B01": "01 · THE ROUTER", "B02": "02 · THE KEYS", "B03": "03 · BOTH CALL", "B04": "04 · RANDOM DOORS",
           "B05": "05 · THE RELAY", "B06": "06 · NO MIDDLE"}
PTITLE = {"B01": "Routers Block Calls", "B02": "Two Keys, One Secret", "B03": "Both Sides Call", "B04": "Random Doors",
          "B05": "A Blind Relay", "B06": "Nothing in the Middle"}
SPARKS = {"B01": "A reply gets in. A stranger doesn't.",
          "B02": "The server holds public keys, and never the secret.",
          "B03": "Each router thinks it's hearing a reply.",
          "B04": "More open doors, far fewer knocks.",
          "B05": "It carries the message, and can't open it.",
          "B06": "Every device talks straight to the others."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")
K, RT, H, LIVE = M["keys"], M["routers"], M["hard"], M["live"]


def row(label, value, col, s, big=1.4):
    return (f'<div style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.45}px;">'
            f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{label}</span>'
            f'<span class="num" style="font-size:{s * big}px; color:{col};">{value}</span></div>')


def quote(t, col, s, size=1.2):
    return f'<div class="serif" style="font-size:{s * size}px; line-height:1.3; color:{col}; margin-top:{s * 0.4}px;">{t}</div>'


def doors():
    """One run to draw: 256 open doors and the first 1,024 knocks, in a run whose first hit is the median one (178)."""
    for seed in range(20000):
        g = np.random.default_rng(seed)
        opened = g.choice(H["ports"], H["open_ports"], replace=False)
        knocks = g.choice(H["ports"], 1024, replace=False)
        hit = np.flatnonzero(np.isin(knocks, opened))
        if len(hit) and hit[0] + 1 == H["median_knocks"]:
            return {"open": opened.tolist(), "knocks": knocks.tolist(), "hit": int(hit[0])}


# ================================================================== B01 · the router
def b01(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"n": 200}
    f.pin("p-a", "PHONE", AMBER)
    f.pin("p-b", "COMPUTER", SKY)
    f.mark_hud()
    panel(f, "rule", y, caps("WHAT A ROUTER DOES", s, SOFT) + quote("Lets replies in. Blocks strangers.", TEXT, s, 1.35))
    panel(f, "cnt", y + s * 7, caps("ONE SIDE CALLS, IN MY MODEL", s * (1 if ph else 0.95), SOFT) + row("MESSAGES SENT", '<span id="sent-n">0</span>', AMBER, s, 2.0)
          + f'<div id="got">{row("GOT IN", RT["one_side_calls"]["packets_let_in_at_b"], CORAL, s, 2.0)}</div>')
    f.anim(f"""
inn("#rule", {f.t('replies') - 0.4}); inn("#cnt", {f.t('model') - 0.3}); count("#sent-n", {RT['one_side_calls']['packets_sent_to_b']}, {f.t('sent') - 0.3}, 1.4, 0);
tl.set("#got .num", {{ opacity: 0 }}, 0); tl.to("#got .num", {{ opacity: 1, duration: 0.3 }}, {f.t('none') - 0.1});
""")


# ================================================================== B02 · the keys
def b02(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.pin("p-box", "PUBLIC KEYS ONLY", SOFT)
    f.pin("p-a", "PHONE", AMBER)
    f.pin("p-b", "COMPUTER", SKY)
    f.mark_hud()
    panel(f, "pri", y, caps("PRIVATE KEY", s, GOLD) + quote("Never leaves the device.", TEXT, s, 1.3))
    panel(f, "pub", y + s * 6, caps("PUBLIC KEY", s, SOFT) + quote("Anyone may see it.", TEXT, s, 1.3))
    panel(f, "sec", y + s * 12, caps("SAME SECRET ON BOTH?", s, SOFT) + row("IN MY TEST", "YES", GREEN, s, 2.0))
    assert K["same_secret"]
    f.anim(f"""
inn("#pri", {f.t('private') - 0.3}); inn("#pub", {f.t('public') - 0.3}); inn("#sec", {f.t('same') - 0.5});
""")


# ================================================================== B03 · both call
def b03(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.pin("p-a", "PHONE", AMBER)
    f.pin("p-b", "COMPUTER", SKY)
    f.mark_hud()
    R1, R2 = RT["one_side_calls"], RT["both_call"]
    f.stat("ok", x, y, '<span id="ok-n">0</span>' + f'<span style="font-size:0.42em; color:{SOFT};"> of {R2["runs"]:,}</span>', "CONNECTED, BOTH CALL", color=GREEN, labw=w, size=f.s_stat * (0.85 if ph else 0.9))
    panel(f, "why", y + s * 8, caps("WHY IT WORKS", s, SOFT) + quote("My router saw me call out. So it takes their call as the reply.", TEXT, s, 1.25))
    panel(f, "one", y + s * 15, caps("ONLY ONE SIDE CALLS", s, SOFT) + row("CONNECTED", R1["runs_connected"], CORAL, s, 2.0))
    f.anim(f"""
inn("#why", {f.t('saw') - 0.3}); inn("#ok", {f.t('model') - 0.3}); tl.set("#ok-v", {{ opacity: 0 }}, 0); tl.to("#ok-v", {{ opacity: 1, duration: 0.25 }}, {f.t('count') - 0.3}); count("#ok-n", {R2['runs_connected']}, {f.t('count') - 0.3}, 1.1, 0); inn("#one", {f.t('model') + 0.2});
""")


# ================================================================== B04 · random doors
def b04(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {**doors(), "ports": H["ports"]}
    f.mark_hud()
    f.stat("op", x, y, f'{H["open_ports"]}', f'DOORS OPEN, OUT OF {H["ports"]:,}', color=SKY, labw=w, size=f.s_stat * (0.85 if ph else 0.95))
    rows = [(f"{n:,} KNOCKS", H["table"][str(n)]["simulated_pct"], GREEN) for n in (174, 256, 1024)]
    panel(f, "ch", y + s * 8, caps("CHANCE OF GETTING IN", s, SOFT) + hbars(f, rows, w, SOFT, vmax=100, fmt="{:.0f}%", idp="kb", numsize=1.7, gap=0.55))
    half, th = f.t("half"), f.t("thousand")
    f.anim(f"""
inn("#op", {f.t('opens') - 0.3}); inn("#ch", {f.t('knocks') - 0.3}); tl.set("#ch .num", {{ opacity: 0 }}, 0);
tl.to("#kb0 .num", {{ opacity: 1, duration: 0.3 }}, {f.t('about') - 0.1}); grow("#kb0-f", {f.t('about') - 0.1}, 0.8);
tl.to("#kb1 .num", {{ opacity: 1, duration: 0.3 }}, {th - 0.5}); grow("#kb1-f", {th - 0.5}, 0.8);
tl.to("#kb2 .num", {{ opacity: 1, duration: 0.3 }}, {th + 0.5}); grow("#kb2-f", {th + 0.5}, 0.8);
""")


# ================================================================== B05 · the relay
def b05(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    h = K["relay_sees"]
    f.data = {"hex": h}
    f.pin("p-a", "PHONE", AMBER)
    f.pin("p-r", "RELAY", CORAL)
    f.pin("p-b", "COMPUTER", SKY)
    f.mark_hud()
    pad = (0.5, 0.9) if ph else (0.7, 0.9)
    mono = "font-family:Consolas, 'Courier New', monospace; font-weight:700; letter-spacing:0.02em;"
    panel(f, "snd", y, caps("PHONE SENDS", s, SOFT) + quote(K["text"], AMBER, s, 1.3 if ph else 1.45), pad=pad)
    panel(f, "see", y + s * 6, caps("RELAY SEES", s, SOFT) + f'<div style="{mono} font-size:{s * (1.05 if ph else 1.12)}px; line-height:1.22; color:{CORAL}; margin-top:{s * 0.4}px;">' + "<br>".join(h[i:i + 22] for i in range(0, len(h), 22)) + "</div>", pad=pad)
    panel(f, "rd", y + s * 14, caps("COMPUTER READS", s, SOFT) + quote(K["computer_reads"], GREEN, s, 1.3 if ph else 1.45), pad=pad)
    f.anim(f"""
inn("#snd", {f.t('photo') - 0.4}); inn("#see", {f.t('sees') - 0.4}); inn("#rd", {f.t('opened') - 0.2});
""")


# ================================================================== B06 · no middle
def b06(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    a, b = [d for d in LIVE if d["path"] == "direct"]
    f.data = {"n": 10}
    f.pin("p-hub", "CENTRAL COMPUTER", CORAL)
    f.mark_hud()
    f.stat("nk", x, y, '<span id="nk-n">0</span>', "KEYS TO COPY BY HAND, FOR TEN DEVICES", color=GOLD, labw=w, size=f.s_stat * (0.85 if ph else 0.95))
    panel(f, "own", y + s * 9, caps("MY OWN NETWORK, DIRECT", s, SOFT) + row("MACHINE 1", f'{a["median_ms"]:.1f} ms', GREEN, s, 1.9) + row("MACHINE 2", f'{b["median_ms"]:.1f} ms', GREEN, s, 1.9))
    f.anim(f"""
inn("#nk", {f.t('ten') - 0.3}); tl.set("#nk-v", {{ opacity: 0 }}, 0); tl.to("#nk-v", {{ opacity: 1, duration: 0.25 }}, {f.t('ninety') - 0.4}); count("#nk-n", {M["mesh"]["10"]}, {f.t('ninety') - 0.4}, 0.9, 0); inn("#own", {f.t('own') - 0.3});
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
