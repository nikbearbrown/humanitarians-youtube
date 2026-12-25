"""Builds the HyperFrames + three.js compositions for "How AI Agents Are Scored" (B01-B06):
hyperframes/B0x-l.html (3840x2160) and B0x-v.html (2160x3840); each page's 3D stage is drawn by
hyperframes/scenes/B0x.js (three.js, seeked frame by frame), the HUD is HTML on the beat's word-clock cues.

LOOK: "the studio's week planner". Dark graphite-green; every test run is one small tile.
Colour keeps one meaning everywhere (3D and HUD): scored by steps violet, by its word gold, by the result mint, wrong red.
Source Serif 4 titles, Inter HUD.

DATA: every wall, route and bar is drawn from evals.py's results (evidence/measurements.json, evidence/runs.jsonl).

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
RUNS = [json.loads(x) for x in (HERE / "evidence" / "runs.jsonl").read_text(encoding="utf-8").splitlines()]
BEATS = {b["beat_id"]: b for b in sheet["beats"]}

P = {"bg": "#050B0A", "text": "#F0F6F4", "soft": "#A9BDB8", "dim": "#6E8580", "chap": "#5FE0A8", "acc": "#5FE0A8",
     "glass": "rgba(255,255,255,0.05)", "gline": "rgba(255,255,255,0.14)", "chip": "#FFFFFF",
     "ground_l": "radial-gradient(ellipse 54% 62% at 32% 55%, #12302A 0%, #0A1916 55%, #050B0A 100%)",
     "ground_v": "radial-gradient(ellipse 80% 40% at 50% 30%, #14332D 0%, #0A1916 55%, #050B0A 100%)"}
WHITE, RED, MINT, VIOLET, GOLD = "#F0F6F4", "#FF5F6B", "#5FE0A8", "#B79CFF", "#FFC857"
TEXT, SOFT = P["text"], P["soft"]
CHAPTER = {"B01": "01 · THE JOB", "B02": "02 · BY ITS STEPS", "B03": "03 · BY ITS WORD", "B04": "04 · BY THE RESULT",
           "B05": "05 · RUN IT AGAIN", "B06": "06 · ENOUGH RUNS"}
PTITLE = {"B01": "Ten Jobs, 40 Tries", "B02": "Many Right Routes", "B03": "It Says It's Done", "B04": "Check the Result",
          "B05": "Once Isn't Always", "B06": "Short Tests Mislead"}
SPARKS = {"B01": "One agent, one set of runs, three different scores.",
          "B02": "Different steps can end in the same right place.",
          "B03": "A report is not a result.",
          "B04": "Compare what it left with what you wanted.",
          "B05": "Working once is not the same as working every time.",
          "B06": "More runs, a steadier score."}
LOOK = hfkit.Look(HERE, BEATS, CHAPTER, PTITLE, SPARKS, P, "none.svg")

START = {"drums": ["Tuesday", "15:00"], "piano": ["Tuesday", "16:00"], "choir": ["Wednesday", "10:00"], "guitar": ["Thursday", "14:00"]}
ILL = 9                                     # "The guitar teacher is ill on Thursday. Move that lesson to Friday, same time."
ROUTES = sorted({tuple(r["route"]) for r in RUNS if r["task"] == ILL and r["state_ok"]}, key=lambda r: (len(r), r))
assert len(ROUTES) == M["per_task"][ILL]["right_routes"] == 18
assert ("move guitar Friday 14:00",) not in ROUTES     # the route I had written down never happened exactly
SHOW = next(r for r in RUNS if r["task"] == 1 and r["trial"] == 6)      # B04's run: asked to cancel the choir
assert SHOW["said_done"] and not SHOW["state_ok"] and SHOW["message"] == "Bookings updated successfully." and SHOW["final"]["choir"] == ["Wednesday", "10:00"]
R_, W_, S_ = M["by_result"], M["by_word"], M["by_steps"]
SP = M["score_spread"]


def row(label, value, col, s, big=1.4):
    return (f'<div style="display:flex; justify-content:space-between; align-items:baseline; gap:{s}px; margin-top:{s * 0.45}px;">'
            f'<span class="caps" style="font-size:{s * 0.9}px; color:{SOFT};">{label}</span>'
            f'<span class="num" style="font-size:{s * big}px; color:{col};">{value}</span></div>')


def quote(t, col, s, size=1.2):
    return f'<div class="serif" style="font-size:{s * size}px; line-height:1.3; color:{col}; margin-top:{s * 0.4}px;">{t}</div>'


def of(n, soft=SOFT):
    return f'<span style="font-size:0.45em; color:{soft};"> of {n}</span>'


# ================================================================== B01 · the job
def b01(f):
    s, x, y, w = f.s_label, f.hx, f.hy, f.hw
    f.data = {"start": START, "tasks": M["tasks"], "trials": M["trials_per_task"]}
    f.mark_hud()
    panel(f, "ask", y, caps("ONE OF THE JOBS", s, SOFT) + quote("“Move the drums lesson to Friday at 15:00.”", GOLD, s))
    panel(f, "sum", y + s * 6, row("JOBS", M["tasks"], TEXT, s, 1.7) + row("TRIES AT EACH", M["trials_per_task"], TEXT, s, 1.7))
    f.stat("all", x, y + s * 13, '<span id="all-n">0</span>', "RUNS TO SCORE", color=TEXT, labw=w)
    f.anim(f"""
inn("#ask", {f.t('move') - 0.6}); inn("#sum", {f.t('ten') - 0.3}); inn("#all", {f.t('forty') - 0.1}); count("#all-n", {M['runs']}, {f.t('forty')}, 1.2, 0);
""")


# ================================================================== B02 · by its steps
def b02(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"routes": [{"steps": 1, "ref": True}] + [{"steps": len(r), "ref": False} for r in ROUTES]}
    f.pin("p-start", "START", WHITE)
    f.pin("p-end", "DONE", MINT)
    f.mark_hud()
    panel(f, "ask", y, caps("THE JOB", s, SOFT) + quote("“Move that lesson to Friday, same time.”" if ph else "“The guitar teacher is ill on Thursday. Move that lesson to Friday, same time.”", TEXT, s, 1.1)
          + f'<div style="margin-top:{s * 0.7}px;">{caps("THE STEPS I WROTE DOWN", s, SOFT)}</div>' + quote("Move guitar to Friday, 14:00.", VIOLET, s, 1.1))
    f.stat("rt", x, y + s * 10, f'<span id="rt-n">0</span>', "OTHER ROUTES THAT WORKED", color=MINT, labw=w, size=f.s_stat * (0.8 if ph else 0.9))
    k = M["right_result_other_steps"]
    panel(f, "fl", y + s * 17, ("" if ph else caps("RIGHT RESULT, FAILED ON STEPS", s * 0.95, SOFT)) + row("RIGHT, BUT FAILED" if ph else "ALL TEN JOBS", f'{k["k"]}{of(k["n"])}', RED, s, 1.9))
    f.anim(f"""
inn("#ask", {f.t('write') - 0.2}); inn("#rt", {f.t('routes') - 0.4}); count("#rt-n", {len(ROUTES)}, {f.t('routes') - 0.3}, 0.9, 0);
inn("#fl", {f.t('failed') - 0.4});
""")


# ================================================================== B03 · by its word
def b03(f):
    s, x, y, w = f.s_label, f.hx, f.hy, f.hw
    k = M["said_done_but_wrong"]
    f.data = {"grid": M["grid"]}
    f.mark_hud()
    f.stat("sd", x, y, f'<span id="sd-n">0</span>{of(W_["n"])}', "RUNS WHERE IT SAID IT WAS DONE", color=GOLD, labw=w)
    f.stat("wr", x, y + s * 8, f'<span id="wr-n">0</span>{of(k["n"])}', "SAID DONE, BUT BOOKINGS WRONG", color=RED, labw=w)
    f.anim(f"""
inn("#sd", {f.t('said') - 0.2}); count("#sd-n", {k['n']}, {f.t('count') - 0.4}, 1.1, 0);
inn("#wr", {f.t('wrong') - 0.5}); count("#wr-n", {k['k']}, {f.t('wrong') - 0.4}, 1.0, 0);
""")


# ================================================================== B04 · by the result
def b04(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    want = {n: v for n, v in START.items() if n != "choir"}
    f.data = {"left": SHOW["final"], "want": want}
    f.pin("p-left", "WHAT IT LEFT", WHITE)
    f.pin("p-want", "WHAT I WANTED", MINT)
    f.mark_hud()
    panel(f, "ask", y, caps("I ASKED", s, SOFT) + quote("“Cancel the choir session.”", TEXT, s)
          + f'<div id="told" style="margin-top:{s * 0.7}px;">{caps("IT SAID", s, SOFT)}{quote("“Bookings updated successfully.”", GOLD, s)}</div>')
    panel(f, "chk", y + s * 9, ("" if ph else caps("COMPARE", s, SOFT)) + row("CHOIR, WED 10:00" if ph else "CHOIR, WEDNESDAY 10:00", "STILL THERE", RED, s, 1.15))
    f.stat("ok", x, y + s * 13, f'<span id="ok-n">0</span>{of(R_["n"])}', "RUNS WITH THE RIGHT RESULT", color=MINT, labw=w, size=f.s_stat * (0.8 if ph else 0.9))
    f.anim(f"""
inn("#ask", {f.t('asked') - 0.3}); tl.set("#told", {{ opacity: 0 }}, 0); tl.to("#told", {{ opacity: 1, duration: 0.4 }}, {f.t('told') - 0.2});
inn("#chk", {f.t('still') - 0.4}); inn("#ok", {f.t('score') - 0.4}); count("#ok-n", {R_['k']}, {f.t('score') - 0.3}, 1.0, 0);
""")


# ================================================================== B05 · run it again
def b05(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    f.data = {"all": M["all_of_k"], "any": M["any_of_k"]}
    f.pin("p-k1", "1 TRY", SOFT)
    f.pin("p-kn", "10 TRIES", SOFT)
    f.mark_hud()
    panel(f, "one", y, row("ONE TRY, ON AVERAGE", f'{round(R_["pct"])}%', TEXT, s, 1.7))
    f.stat("any", x, y + s * 5, f'<span id="any-n">{round(M["any_of_k"][0])}</span>%', "AT LEAST ONE OF TEN WORKS", color=GOLD, labw=w)
    f.stat("evy", x, y + s * 13, f'<span id="evy-n">{round(M["all_of_k"][-1])}</span>%', "ALL TEN WORK", color=MINT, labw=w)
    f.anim(f"""
inn("#one", {f.t('same') - 0.2}); inn("#any", {f.t('once') - 0.4}); count("#any-n", {round(M['any_of_k'][-1])}, {f.t('once') - 0.3}, 1.0, 0);
inn("#evy", {f.t('every') - 0.2});
""")


# ================================================================== B06 · enough runs
def b06(f):
    s, ph, x, y, w = f.s_label, f.portrait, f.hx, f.hy, f.hw
    mb = M["score_marbles"]
    f.data = {"small": mb["small"], "big": mb["big"], "rate": R_["pct"]}
    f.pin("p-s", "10 RUNS", GOLD)
    f.pin("p-b", "400 RUNS", MINT)
    f.mark_hud()
    rng = lambda k: "{:.0f}–{:.0f}%".format(*SP[k])     # noqa: E731
    f.stat("sm", x, y, rng("10 runs"), "WHERE A 10-RUN SCORE LANDS", color=GOLD, labw=w, size=f.s_stat * 0.8)
    f.stat("bg", x, y + s * 7, rng("400 runs"), "WHERE A 400-RUN SCORE LANDS", color=MINT, labw=w, size=f.s_stat * 0.8)
    panel(f, "nt", y + s * 14, quote("Each block is one whole test. 95 in 100 land in these ranges.", TEXT, s, 1.05))
    f.anim(f"""
inn("#nt", {f.t('ten') - 0.2}); inn("#sm", {f.t('range') - 0.4}); inn("#bg", {f.t('stays') - 0.4});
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
