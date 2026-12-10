"""Builds the HyperFrames + three.js compositions for "How Passwords Are Stored" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "the vault at night". Blue-black; the made-up site's 1,000 accounts are a field of tiles. Colour keeps one
meaning everywhere (3D and HUD): fingerprint (hash) blue, salt peach, slow hash violet, cracked red, safe (never on the
list) mint. Source Serif 4 titles, Inter HUD.

DATA: the 1,000 accounts are passwords.py's own (make_users with its seed, re-run here and checked against
results.json); the 256-bit fingerprints of maple2019 / maple2018 are results.json's; every number is from results.json.
All passwords are invented by passwords.py; nothing real.

    python build_hf.py [B03 ...]            # write the compositions
    python build_hf.py [B03 ...] --render   # and render: media/B0x.mp4 (16:9), pantry/B0x-916.mp4 (9:16)
"""
import hashlib
import json
import shutil
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"     # the shared week kit (a copy ships in _kit/)
sys.path.insert(0, str(KIT))
sys.path.insert(0, str(HERE))
import hfkit  # noqa: E402
from hfparts import caps, card, hbars, panel  # noqa: E402

sheet = json.loads((HERE / "beat_sheet.json").read_text(encoding="utf-8"))
R = json.loads((HERE / "evidence" / "results.json").read_text(encoding="utf-8"))
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#070812", "text": "#F2F3FA", "soft": "#B7BBD6", "dim": "#747A9C", "chap": "#7FA4FF", "acc": "#FFD3A1",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #141833 0%, #0C0F22 55%, #070812 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #151935 0%, #0C0F22 55%, #070812 100%)"}
BLUE, PEACH, VIOLET, RED, MINT = "#7FA4FF", "#FFD3A1", "#D17BFF", "#FF5A6A", "#4BE3A0"
TEXT, SOFT, DIM = P["text"], P["soft"], P["dim"]
CHAPTER = {"B01": "01 · FINGERPRINT", "B02": "02 · SAME PASSWORD", "B03": "03 · SALT", "B04": "04 · SLOW",
           "B05": "05 · THE ATTACK", "B06": "06 · LESSONS"}
PTITLE = {"B01": "A Fingerprint", "B02": "Same Password", "B03": "A Pinch of Salt", "B04": "Slow on Purpose",
          "B05": "The Guessing Game", "B06": "Lessons Learned"}
SPARKS = {"B01": "Keep the fingerprint, never the password.",
          "B02": "Same password in, same fingerprint out.",
          "B03": "Salt makes every fingerprint its own.",
          "B04": "Slow for one login, painfully slow for a million guesses.",
          "B05": "Salt plus slow turns milliseconds into days.",
          "B06": "Length beats clever symbols."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")


# ---------------------------------------------------------------- the 1,000 made-up accounts (passwords.py's own)
def accounts():
    import passwords as pwm
    users = pwm.make_users(np.random.default_rng(20261204))
    unsalted = [hashlib.sha256(u["pw"].encode()).hexdigest() for u in users]
    c = Counter(unsalted)
    assert len(users) == R["users"]["n"] and len(c) == R["unsalted"]["distinct"]
    assert sum(v for v in c.values() if v > 1) == R["unsalted"]["shared_accounts"]
    rank = {h: i for i, (h, _) in enumerate(c.most_common())}
    cand = set(pwm.candidates())
    return {"size": [c[h] for h in unsalted], "rank": [rank[h] for h in unsalted],
            "onlist": [1 if u["pw"] in cand else 0 for u in users], "kind": [0 if u["kind"] == "pattern" else 1 for u in users]}


ACC = accounts()
assert sum(ACC["onlist"]) == R["attack"]["unsalted"]["cracked"]


def bits(hexs):
    return [int(b) for ch in hexs for b in f"{int(ch, 16):04b}"]


AV = R["avalanche"]
BITS_A, BITS_B = bits(AV["a"]), bits(AV["b"])
assert sum(x != y for x, y in zip(BITS_A, BITS_B)) == AV["bits_changed"]


def mono(t, size, color, extra=""):
    return f'<div class="num" style="font-size:{size}px; color:{color}; letter-spacing:0.02em; {extra}">{t}</div>'


# ================================================================== B01 · fingerprint
def b01(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    f.data = {"a": BITS_A, "b": BITS_B}
    f.mark_hud()
    short = (lambda h: h[:16] + "…") if f.portrait else (lambda h: h[:24] + "…")
    panel(f, "hA", y, caps("PASSWORD → FINGERPRINT", s, SOFT) +
          mono("maple2019", s * 1.6, PEACH, f"margin-top:{s * 0.5}px;") + mono(short(AV["a"]), s * 1.05, BLUE, f"margin-top:{s * 0.3}px;"))
    panel(f, "login", y + s * 6.4, caps("LOGGING IN: HASH IT, COMPARE", s, SOFT) +
          f'<div style="display:flex; gap:{s * 1.2}px; margin-top:{s * 0.5}px;">'
          f'<span class="caps" style="font-size:{s}px; color:{MINT};">RIGHT · MATCH</span>'
          f'<span class="caps" style="font-size:{s}px; color:{RED};">WRONG · NO</span></div>')
    flip = (f'<div id="flip" style="display:flex; align-items:baseline; gap:{s * 0.4}px; margin-top:{s * 0.5}px;">'
            f'<span id="flip-n" class="num" style="font-size:{s * 2.0}px; color:{VIOLET};">0</span>'
            f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">OF 256 BITS FLIPPED</span></div>')
    panel(f, "hB", y + s * 11.0, caps("ONE CHARACTER CHANGED", s, SOFT) +
          mono("maple2018", s * 1.6, PEACH, f"margin-top:{s * 0.5}px;") + mono(short(AV["b"]), s * 1.05, VIOLET, f"margin-top:{s * 0.3}px;") + flip)
    f.anim(f"""
inn("#hA", {f.t('finger') - 0.2}); inn("#login", {f.t('login') - 0.2});
inn("#hB", {f.t('change') - 0.1}); inn("#flip", {f.t('half') - 1.0}); count("#flip-n", {AV['bits_changed']}, {f.t('half') - 0.9}, 1.0, 0);
""")


# ================================================================== B02 · same password
def b02(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    u = R["unsalted"]
    f.data = {"acc": ACC}
    f.mark_hud()
    f.stat("dist", x, y, '<span id="dist-n">0</span>', "DIFFERENT FINGERPRINTS" if f.portrait else "DIFFERENT FINGERPRINTS · 1,000 ACCOUNTS", color=BLUE, labw=w)
    f.stat("share", x, y + f.s_stat * 2.0, f'<span id="share-n">0</span>%', "SHARE ONE WITH SOMEONE" if f.portrait else "OF ACCOUNTS SHARE ONE WITH SOMEONE", color=VIOLET,
           size=f.s_stat * 0.85, labw=w)
    panel(f, "big", y + f.s_stat * 3.8, caps("ON MY PRETEND SITE", s, SOFT) +
          f'<div style="display:flex; align-items:baseline; gap:{s * 0.6}px; margin-top:{s * 0.4}px;">'
          f'<span class="num" style="font-size:{s * 2.0}px; color:{RED};">{u["biggest_group"]}</span>'
          f'<span class="caps" style="font-size:{s}px; color:{TEXT}; white-space:normal; line-height:1.35;">ACCOUNTS, ONE FINGERPRINT</span></div>'
          + caps("CRACK IT ONCE · ALL OF THEM OPEN", s * 0.9, SOFT, f"margin-top:{s * 0.3}px; white-space:normal; line-height:1.35;"))
    f.anim(f"""
inn("#dist", {f.t('same') + 0.4}); count("#dist-n", {u['distinct']}, {f.t('same') + 0.5}, 1.2, 0);
inn("#share", {f.t('half') - 0.3}); count("#share-n", {u['shared_pct']}, {f.t('half') - 0.2}, 1.0, 1);
inn("#big", {f.t('crack') - 0.3});
""")


# ================================================================== B03 · salt
def b03(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    rec = R["record"]
    f.data = {"acc": ACC}
    f.mark_hud()
    n = 10 if f.portrait else 16
    panel(f, "rec", y, caps("ONE STORED ACCOUNT", s, SOFT) +
          mono(rec["user"], s * 1.25, TEXT, f"margin-top:{s * 0.5}px;") +
          f'<div style="display:flex; gap:{s * 0.6}px; align-items:baseline; margin-top:{s * 0.4}px;">' + caps("SALT", s * 0.9, PEACH) +
          mono(rec["salt"][:n] + "…", s * 1.05, PEACH) + "</div>"
          f'<div style="display:flex; gap:{s * 0.6}px; align-items:baseline; margin-top:{s * 0.3}px;">' + caps("HASH", s * 0.9, BLUE) +
          mono(rec["hash"][:n] + "…", s * 1.05, BLUE) + "</div>" +
          caps("NO PASSWORD ANYWHERE", s * 0.9, MINT, f"margin-top:{s * 0.5}px;"))
    f.stat("dist", x, y + s * 9.4, '<span id="dist-n">516</span>', "DIFFERENT FINGERPRINTS WITH SALT", color=PEACH, labw=w)
    f.stat("shr", x, y + s * 9.4 + f.s_stat * 1.9, '0', "ACCOUNTS SHARING ONE", color=MINT, size=f.s_stat * 0.7)
    f.anim(f"""
inn("#rec", {f.t('every') + 0.5});
inn("#dist", {f.t('thousand') - 0.8}); count("#dist-n", {R['salted']['distinct']}, {f.t('thousand') - 0.6}, 1.0, 0);
inn("#shr", {f.t('thousand') + 0.4});
""")


# ================================================================== B04 · slow on purpose
def b04(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    rt = R["rates"]
    f.data = {"fast": rt["sha256"], "slow": rt["pbkdf2_600k"]}
    f.mark_hud()
    rows = [("MD5", rt["md5"], DIM), ("SHA-256", rt["sha256"], BLUE), ("PBKDF2 × 600,000", rt["pbkdf2_600k"], VIOLET),
            ("SCRYPT", rt["scrypt"], VIOLET)]
    lg = [(lab, np.log10(v) + 1, col) for lab, v, col in rows]       # bar length on a log scale (1 a second -> 1)
    fmt_v = {lab: (f"{v:,.0f}" if v > 100 else f"{v:.2f}") for lab, v, _ in rows}
    inner = caps("GUESSES A SECOND · MY LAPTOP, ONE CORE", s, SOFT, "white-space:normal; line-height:1.35;")
    for i, (lab, L, col) in enumerate(lg):
        inner += (f'<div id="rb{i}" style="margin-top:{s * 0.5}px;"><div style="display:flex; justify-content:space-between; align-items:baseline;">'
                  f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{lab}</span>'
                  f'<span class="num" style="font-size:{s * 1.15}px; color:{col if col != DIM else TEXT};">{fmt_v[lab]}</span></div>'
                  f'<div style="margin-top:{s * 0.25}px; height:{s * 0.32}px; border-radius:{s * 0.16}px; background:rgba(255,255,255,0.08);">'
                  f'<div id="rb{i}-f" style="width:{L / 7 * 100:.1f}%; height:100%; border-radius:{s * 0.16}px; background:{col}; box-shadow:0 0 {s * 0.2}px {col};"></div></div></div>')
    inner += caps("LOG SCALE", s * 0.9, DIM, f"margin-top:{s * 0.5}px;")
    panel(f, "rates", y, inner)
    f.stat("x", x, y + s * 13.2, f'<span id="x-n">0</span>×', "SLOWER THAN SHA-256", color=VIOLET, size=f.s_stat * 0.9)
    f.anim(f"""
inn("#rates", {f.t('fast') - 0.3}); grow("#rb0-f", {f.t('laptop') - 0.4}, 0.8); grow("#rb1-f", {f.t('laptop') - 0.2}, 0.8);
grow("#rb2-f", {f.t('repeat')}, 0.8); grow("#rb3-f", {f.t('repeat') + 0.3}, 0.8);
inn("#x", {f.t('two') - 1.0}); count("#x-n", {rt['sha_vs_pbkdf2']}, {f.t('two') - 0.9}, 0.9, 0);
""")


# ================================================================== B05 · the attack
def b05(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    a = R["attack"]
    f.data = {"acc": ACC}
    f.mark_hud()
    panel(f, "list", y, ("" if f.portrait else caps("THE ATTACKER'S LIST", s, SOFT)) +
          f'<div style="display:flex; align-items:baseline; gap:{s * 0.6}px; margin-top:{s * 0.3}px;">'
          f'<span class="num" style="font-size:{s * 1.9}px; color:{TEXT};">{R["guess_list"]:,}</span>'
          f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT}; white-space:normal; line-height:1.35;">{"PATTERNS ON THE ATTACKER'S LIST" if f.portrait else "PATTERNS · THE SAME ONES MY USERS PICKED FROM"}</span></div>')

    def row(rid, col, head, big, sub):
        return (f'<div id="{rid}" class="glass" style="left:{x}px; top:{{T}}px; width:{w}px; display:flex; align-items:center; gap:{s * 0.9}px; padding:{s * (0.38 if f.portrait else 0.55)}px {s * 0.9}px;">'
                f'<div class="num" style="flex:none; min-width:{s * 4.6}px; font-size:{s * 1.7}px; color:{col};">{big}</div>'
                f'<div>{caps(head, s, TEXT, "white-space:normal; line-height:1.3;")}{caps(sub, s * 0.9, SOFT, f"margin-top:{s * 0.25}px; white-space:normal; line-height:1.3;")}</div></div>')
    rows = [("a0", RED, "NO SALT", "2 ms", f"{a['unsalted']['cracked']} ACCOUNTS CRACKED"),
            ("a1", RED, "SALT, FAST HASH", f"{a['salted_fast']['seconds']:.1f} s", f"{a['salted_fast']['cracked']} CRACKED" if f.portrait else f"{a['salted_fast']['cracked']} CRACKED · UNDER A SECOND"),
            ("a2", VIOLET, "SALT, SLOW HASH", "3.5 d", "PROJECTED" if f.portrait else "PROJECTED · ON MY LAPTOP")]
    for i, (rid, col, head, big, sub) in enumerate(rows):
        f.add(row(rid, col, head, big, sub).replace("{T}", f"{y + s * (5.0 + i * 4.4):.0f}"))
    f.add(f'<div id="safe" class="glass" style="left:{x}px; top:{y + s * 18.4:.0f}px; width:{w}px; padding:{s * (0.38 if f.portrait else 0.55)}px {s * 0.9}px;">'
          + caps(f"{R['users']['random16']} RANDOM ONES · NONE FELL" if f.portrait else f"{R['users']['random16']} RANDOM 16-CHARACTER PASSWORDS", s, MINT, "white-space:normal; line-height:1.3;")
          + ("" if f.portrait else caps("NOT ON THE LIST · NONE FELL", s * 0.9, SOFT, f"margin-top:{s * 0.25}px;")) + "</div>")
    f.anim(f"""
inn("#list", {f.t('list') - 0.3}); inn("#a0", {f.t('nosalt') - 0.2}); inn("#a1", {f.t('salt') - 0.2});
inn("#a2", {f.t('slow') - 0.2}); inn("#safe", {f.t('random') - 0.2});
""")


# ================================================================== B06 · lessons
def b06(f):
    s = f.s_label
    x, y, w = f.hx, f.hy, f.hw
    ln = {r_["label"]: r_ for r_ in R["length"]}
    f.data = {"acc": ACC, "len": [[r_["label"], float(np.log10(r_["space"]))] for r_ in R["length"]]}
    psz = s * (0.62 if f.portrait else 0.78)
    f.data["pin_dy"] = round(psz * 2.1, 1)      # half the two-line label (3.1 em) plus a gap
    for i, r_ in enumerate(R["length"]):
        n, word = r_["label"].replace("any keyboard", "any key").upper().split(" ", 1)   # two lines, so the four don't collide
        f.pin(f"tw{i}", f'<div style="text-align:center; line-height:1.2;"><span style="font-size:1.6em; color:{TEXT};">{n}</span><br><span style="letter-spacing:{'0.04em' if f.portrait else 'inherit'};">{word}</span></div>',
              size=psz)
    f.mark_hud()
    ph = f.portrait
    card(f, "c12", y, "2012", RED, "LINKEDIN, STOLEN" if ph else "LINKEDIN'S STOLEN PASSWORDS", "FAST HASHES · NO SALT", TEXT, SOFT)
    rows = [("8 ANY KEYBOARD KEY", ln["8 any keyboard"]["sha256"], VIOLET), ("12 LOWERCASE", ln["12 lowercase"]["sha256"], MINT)]
    inner = caps("TRY ALL · SHA-256 · MY LAPTOP" if ph else "TRY EVERY ONE · SHA-256 · MY LAPTOP", s, SOFT, "white-space:normal; line-height:1.35;")
    for i, (lab, v, col) in enumerate(rows):
        inner += (f'<div id="lr{i}" style="display:flex; justify-content:space-between; align-items:baseline; margin-top:{s * 0.5}px;">'
                  f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{lab}</span>'
                  f'<span class="num" style="font-size:{s * 1.3}px; color:{col};">{v}</span></div>')
    panel(f, "len", y + s * 5.4, inner)
    card(f, "nist", y + s * (12.2 if not ph else 12.0), "15+", BLUE, "US GUIDANCE" if ph else "US GOVERNMENT GUIDANCE",
         "PASSWORD-ONLY LOGINS · NO FORCED RESETS" if not ph else "NO FORCED RESETS", TEXT, SOFT)
    f.anim(f"""
inn("#c12", {f.t('linkedin') - 0.3}); inn("#len", {f.t('length') - 0.3});
inn("#nist", {f.t('fifteen') - 0.4});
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
