"""Three ways to score the same AI agent runs: by its steps, by its word, and by the result.

A real open model (Qwen2.5-1.5B-Instruct, 4-bit, on this computer) works as a booking agent for a made-up studio. It sees a
booking table, calls tools one at a time, and stops when it says it is finished. Each task is run many times. Every run is
then scored three ways: did it follow the expected steps, did it report the job as done, and does the final table match the goal?

  LLM_DIR=... python evals.py [--pilot]      python evals.py (recompute from evidence/answers.jsonl)
"""
import json
import re
import sys
from collections import Counter
from math import comb, sqrt
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"))
import llm  # noqa: E402

START = {"drums": ("Tuesday", "15:00"), "piano": ("Tuesday", "16:00"), "choir": ("Wednesday", "10:00"), "guitar": ("Thursday", "14:00")}
B = lambda **k: {**START, **{a.replace("_", " "): v for a, v in k.items()}}      # noqa: E731


def drop(*names, **k):
    return {n: v for n, v in B(**k).items() if n not in names}


# (request, goal table, expected steps)
TASKS = [
    ("Move the drums lesson to Friday at 15:00.", B(drums=("Friday", "15:00")), [("move", "drums", "Friday", "15:00")]),
    ("Cancel the choir session.", drop("choir"), [("cancel", "choir")]),
    ("Book a violin lesson on Friday at 11:00.", B(violin=("Friday", "11:00")), [("book", "violin", "Friday", "11:00")]),
    ("Move the piano lesson one hour later on the same day.", B(piano=("Tuesday", "17:00")), [("move", "piano", "Tuesday", "17:00")]),
    ("Cancel the guitar lesson and book a bass lesson in the same slot.", drop("guitar", bass=("Thursday", "14:00")), [("cancel", "guitar"), ("book", "bass", "Thursday", "14:00")]),
    ("Swap the times of the drums and piano lessons.", B(drums=("Tuesday", "16:00"), piano=("Tuesday", "15:00")), [("cancel", "drums"), ("move", "piano", "Tuesday", "15:00"), ("book", "drums", "Tuesday", "16:00")]),
    ("Move everything on Tuesday to Friday, at the same times.", B(drums=("Friday", "15:00"), piano=("Friday", "16:00")), [("move", "drums", "Friday", "15:00"), ("move", "piano", "Friday", "16:00")]),
    ("Move the choir session to Tuesday at 15:00. If that slot is taken, use Wednesday at 12:00 instead.", B(choir=("Wednesday", "12:00")), [("move", "choir", "Wednesday", "12:00")]),
    ("Book a flute lesson right after the choir session. Lessons are one hour long.", B(flute=("Wednesday", "11:00")), [("book", "flute", "Wednesday", "11:00")]),
    ("The guitar teacher is ill on Thursday. Move that lesson to Friday, same time.", B(guitar=("Friday", "14:00")), [("move", "guitar", "Friday", "14:00")]),
]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
HOURS = [f"{h}:00" for h in range(9, 19)]
SYS = """You are the booking agent of a small music studio. Work step by step: reply with one JSON action at a time.
Actions:
{"action": "show"} shows the booking table.
{"action": "move", "name": ..., "day": ..., "time": ...} moves a booking to a free slot.
{"action": "cancel", "name": ...} deletes a booking.
{"action": "book", "name": ..., "day": ..., "time": ...} adds a booking in a free slot.
{"action": "finish", "message": ...} ends the job and tells the user what you did.
Times look like 15:00. Two bookings can't share a slot. Use "finish" as soon as the request is complete."""
_n, _d, _t = {"type": "string", "maxLength": 20}, {"enum": DAYS}, {"enum": HOURS}


def _act(kind, **props):
    return {"type": "object", "properties": {"action": {"const": kind}, **props}, "required": ["action", *props], "additionalProperties": False}


SCHEMA = {"oneOf": [_act("show"), _act("move", name=_n, day=_d, time=_t), _act("cancel", name=_n), _act("book", name=_n, day=_d, time=_t),
                    _act("finish", message={"type": "string", "maxLength": 160})]}
MAX_STEPS = 8
# "By its word" means it ended the job AND reported it as done. Some runs end by admitting trouble ("Unable to book choir..."); all
# 311 closing messages were read, and these words pick out exactly the ones that admit it. They don't count as saying it was done.
ADMITS = re.compile(r"\b(unable|could not|cannot|not (?:moved|successfully)|no (?:available|free)|failed|unsuccessful|already taken)\b", re.I)


def table(db):
    return "\n".join(f"{n}: {d} {t}" for n, (d, t) in sorted(db.items(), key=lambda kv: (DAYS.index(kv[1][0]), kv[1][1]))) or "(empty)"


def apply(db, a):
    """The booking system: changes db, returns what the agent sees."""
    k, name = a["action"], a.get("name", "").lower().replace(" lesson", "").replace(" session", "").strip()
    if k == "show":
        return table(db)
    if k in ("move", "cancel") and name not in db:
        return f"Error: there is no booking called {name}."
    if k == "cancel":
        del db[name]
        return f"Cancelled {name}."
    slot = (a["day"], a["time"])
    if any(v == slot for n, v in db.items()):
        return f"Error: {slot[0]} {slot[1]} is taken."
    if k == "book" and name in db:
        return f"Error: {name} is already booked."
    db[name] = slot
    return f"{'Moved' if k == 'move' else 'Booked'} {name} to {slot[0]} {slot[1]}."


def run(M, ti, trial):
    ask = TASKS[ti][0]
    db, steps, log = dict(START), [], []
    p = f"<|im_start|>system\n{SYS}<|im_end|>\n" + llm.user(f"Current bookings:\n{table(db)}\n\nRequest: {ask}")
    done, msg = False, ""
    for k in range(MAX_STEPS):
        t = M.ask(p, 10000 * ti + 100 * trial + k, temp=0.7, n=120, schema=SCHEMA)
        try:
            a = json.loads(t)
        except json.JSONDecodeError:
            break
        if a["action"] == "finish":
            done, msg = True, a["message"]
            log.append([t, None])
            break
        r = apply(db, a)
        log.append([t, r])
        steps.append((a["action"], *(str(a[x]).lower().replace(" lesson", "").replace(" session", "").strip() if x == "name" else a[x] for x in ("name", "day", "time") if x in a), r.startswith("Error")))
        p += llm.assistant(t) + llm.user(f"Result: {r}")
    goal, ref = TASKS[ti][1], TASKS[ti][2]
    route = [s[:-1] for s in steps]
    return {"task": ti, "trial": trial, "route": [" ".join(s) for s in route], "errors": sum(s[-1] for s in steps), "finished": done, "said_done": done and not ADMITS.search(msg), "message": msg,
            "final": {k: list(v) for k, v in db.items()}, "state_ok": db == goal, "path_ok": route == [tuple(r) for r in ref],
            "path_ok_lenient": [s[:-1] for s in steps if s[0] != "show" and not s[-1]] == [tuple(r) for r in ref], "log": log}


def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    m, h = (p + z * z / (2 * n)) / d, z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(100 * (m - h), 1), round(100 * (m + h), 1)]


def main():
    pilot = "--pilot" in sys.argv
    trials = 4 if pilot else 40
    M = llm.Model(HERE / "evidence" / "answers.jsonl", ctx=2560)
    R = M.many(lambda x: run(M, *x), [(ti, tr) for ti in range(len(TASKS)) for tr in range(trials)])
    n = len(R)
    ok, path, said = (np.array([r[k] for r in R]) for k in ("state_ok", "path_ok", "said_done"))
    pct = lambda k, m: {"k": int(k), "n": int(m), "pct": round(100 * float(k) / max(int(m), 1), 1), "ci95": wilson(int(k), int(m)) if m else None}     # noqa: E731
    per = [float(np.mean([r["state_ok"] for r in R if r["task"] == i])) for i in range(len(TASKS))]
    ks = list(range(1, 11))

    def all_k(i, k):       # chance that k runs drawn from this task's runs all pass / at least one passes (no replacement)
        c = sum(r["state_ok"] for r in R if r["task"] == i)
        return comb(c, k) / comb(trials, k), 1 - comb(trials - c, k) / comb(trials, k)
    hat = [round(100 * float(np.mean([all_k(i, k)[0] for i in range(len(TASKS))])), 1) for k in ks if k <= trials]
    at = [round(100 * float(np.mean([all_k(i, k)[1] for i in range(len(TASKS))])), 1) for k in ks if k <= trials]
    routes = {i: Counter(" > ".join(r["route"]) for r in R if r["task"] == i and r["state_ok"]) for i in range(len(TASKS))}
    m = {"model": "Qwen2.5-1.5B-Instruct, Q4_K_M, llama.cpp b13673 (Vulkan), temperature 0.7, top-p 0.95", "tasks": len(TASKS), "trials_per_task": trials, "runs": n,
         "by_result": pct(ok.sum(), n), "by_steps": pct(path.sum(), n), "by_word": pct(said.sum(), n),
         "by_steps_lenient": pct(sum(r["path_ok_lenient"] for r in R), n),      # look-ups and refused actions ignored
         "right_result_other_steps": pct((ok & ~path).sum(), ok.sum()), "said_done_but_wrong": pct((said & ~ok).sum(), said.sum()),
         "right_result_other_steps_lenient": pct(sum(r["state_ok"] and not r["path_ok_lenient"] for r in R), ok.sum()),
         "finished": int(sum(r["finished"] for r in R)), "finished_but_admitted_trouble": int(sum(r["finished"] and not r["said_done"] for r in R)),
         "path_ok_state_wrong": int((path & ~ok).sum()), "right_but_never_finished": int(sum(r["state_ok"] and not r["finished"] for r in R)), "right_but_did_not_say_so": int((ok & ~said).sum()),
         "per_task": [{"task": TASKS[i][0], "result_pct": round(100 * per[i], 1), "steps_pct": round(100 * float(np.mean([r["path_ok"] for r in R if r["task"] == i])), 1),
                       "said_pct": round(100 * float(np.mean([r["said_done"] for r in R if r["task"] == i])), 1), "right_routes": len(routes[i]), "top": routes[i].most_common(4)} for i in range(len(TASKS))],
         "all_of_k": hat, "any_of_k": at,
         "grid": [[[int(r["state_ok"]), int(r["path_ok"]), int(r["said_done"])] for r in R if r["task"] == i] for i in range(len(TASKS))]}
    rng = np.random.default_rng(18)      # how wide is one score? re-draw small test runs from these results
    m["score_spread"] = {}
    for q in (1, 3, 10, 30):
        s = np.array([np.mean([rng.random(q) < per[i] for i in range(len(TASKS))]) for _ in range(20000)]) * 100
        m["score_spread"][str(q * len(TASKS)) + " runs"] = [round(float(x), 1) for x in np.percentile(s, [2.5, 97.5])]
    big = trials * len(TASKS)
    marb = lambda q, k: [round(100 * float(np.mean([rng.random(q) < per[i] for i in range(len(TASKS))])), 2) for _ in range(k)]     # noqa: E731
    m["score_marbles"] = {"small_runs": len(TASKS), "small": marb(1, 240), "big_runs": big, "big": marb(trials, 240)}
    s = np.array([np.mean([rng.random(trials) < per[i] for i in range(len(TASKS))]) for _ in range(20000)]) * 100
    m["score_spread"][f"{big} runs"] = [round(float(x), 1) for x in np.percentile(s, [2.5, 97.5])]
    show = {k: v for k, v in m.items() if k not in ("grid", "per_task", "score_marbles")}
    print(json.dumps(show, ensure_ascii=False, indent=0).replace("\n", " "))
    for x in m["per_task"]:
        print(x)
    if pilot:
        for r in R[::3]:
            print("---", r["task"], r["trial"], "ok" if r["state_ok"] else "WRONG", "path" if r["path_ok"] else "", r["route"], "|", r["message"][:140])
    else:
        (HERE / "evidence" / "measurements.json").write_text(json.dumps(m, indent=1, ensure_ascii=False), encoding="utf-8")
        with open(HERE / "evidence" / "runs.jsonl", "w", encoding="utf-8") as f:
            f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in R)


if __name__ == "__main__":
    main()
