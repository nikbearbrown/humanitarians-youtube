"""Evidence for "How AI Text Watermarks Work": hide a mark in text from a small open model, read it back, then try to lose it.

The method is the published "green list" watermark (arXiv 2301.10226). For every next word piece, a secret key and the piece
before it decide which pieces are green (about half). The writer leans toward green; the checker, who has the key, counts.
Google's SynthID text watermark hides its mark with a different sampling trick, so these numbers are not about SynthID.

  LLM_DIR=<folder with bin/ and model/q.gguf> python watermark.py   # asks the model for anything not saved yet
  python watermark.py                                               # recomputes every number from evidence/*.jsonl
"""
import hashlib
import http.client
import json
import math
import os
import random
import re
import statistics as st
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
EV = HERE / "evidence"
EV.mkdir(exist_ok=True)
KEY, WRONG_KEY = "humanitarians-week-19", "some-other-key"
DELTA, TEMP, TOPK, LENGTH = 2.0, 0.8, 50, 200        # lean toward green; how freely it picks; choices looked at; pieces per text
PASS = 4.0                                           # the paper's bar: z above 4, about 3 false alarms in 100,000
PORT, SLOTS = 8391, 8

TOPICS = """a walk in the rain|learning to cook rice|my first bicycle|why gardens are calming|a small bakery|moving to a new city
a school play|keeping a diary|the night bus|a lost umbrella|growing tomatoes|a visit to the library|an old radio|morning coffee
a trip to the sea|learning to swim|a noisy neighbour|fixing a chair|the corner shop|a snow day|a power cut|birds at the window
packing for a holiday|a football match|an afternoon nap|painting a room|the smell of rain|a borrowed book|a family dinner
a broken phone|walking a dog|a train journey|saving money|learning guitar|a street market|a quiet Sunday|writing letters
a city park|making soup|a job interview|old photographs|a long queue|a new neighbour|a summer fair|a winter coat|a day offline
riding a horse|a kite|the first day of school|a surprise party|sharing a kitchen|a forgotten birthday|a good teacher|a river walk
camping with friends|a stray cat|a science fair|learning to drive|a village festival|stars at night|a board game evening
an early flight|a museum visit|a thunderstorm|a favourite song|planting a tree|a wedding|a rainy picnic|a hospital visit
volunteering|a grandparent's story|a sewing machine|a marathon|a bus strike|a chess club|a chocolate cake|a mountain hike
a ferry ride|a choir practice|a flat tyre|a clean desk|a homemade gift|a beehive|a campfire|a second-hand shop|a fishing trip
a foggy morning|a language class|a lost key|a new haircut|a local cafe|a pottery class|a robot toy|a shared taxi|a sunrise
a paper map|a repaired watch|a street musician|a swimming pool|a tidy garage|a vegetable stall|a window seat
a hot-air balloon|a broken lift|a lighthouse|a music lesson|a bookshop cat|a spare room""".replace("\n", "|").split("|")
FIXED = ["Count from 1 to 70 in digits, separated by commas.", "Write the alphabet from A to Z in capitals, three times.",
         "List the months of the year in order, six times.", "List the days of the week in order, ten times.",
         "Write the seven times table from 7 x 1 to 7 x 20, one line each.", "List the even numbers from 2 to 140, separated by commas.",
         "Write the nine times table from 9 x 1 to 9 x 20, one line each.", "Count down from 70 to 1 in digits, separated by commas.",
         "Write the numbers from one to sixty in words, separated by commas.", "List the multiples of 5 from 5 to 350, separated by commas."]
EDITS = (10, 20, 30, 40, 50, 70)


# ------------------------------------------------------------------ the mark
def green(prev, tok, key=KEY):
    """Is this word piece green after that one? Anyone with the key gets the same answer; about half of all pieces are."""
    return hashlib.sha256(f"{key}|{prev}|{tok}".encode()).digest()[0] < 128


def check(ids, key=KEY):
    """Count greens over the distinct (previous, next) pairs; z = how far that is above the half you'd get by luck."""
    pairs = set(zip(ids, ids[1:]))
    k, n = sum(green(a, b, key) for a, b in pairs), len(pairs)
    return {"green": k, "n": n, "pct": 100 * k / n, "z": (k - n / 2) / math.sqrt(n / 4)} if n else {"green": 0, "n": 0, "pct": 0.0, "z": 0.0}


# ------------------------------------------------------------------ the model (llama.cpp server; every answer is saved)
class Model:
    def __init__(self, path):
        self.path, self.saved, self.lock, self.proc, self.local = path, {}, threading.Lock(), None, threading.local()
        if path.exists():
            self.saved = {j["key"]: j["value"] for j in map(json.loads, path.read_text(encoding="utf-8").splitlines())}

    def _start(self):
        with self.lock:
            if self.proc:
                return
            d = os.environ.get("LLM_DIR") or sys.exit("an answer is not saved and LLM_DIR is not set")
            exe = next(Path(d, "bin").rglob("llama-server.exe"))
            self.proc = subprocess.Popen([str(exe), "-m", str(Path(d, "model", "q.gguf")), "--host", "127.0.0.1", "--port", str(PORT), "-ngl", "99",
                                          "-np", str(SLOTS), "-c", str(1024 * SLOTS)], stdout=open(Path(d, "server.log"), "w"),
                                         stderr=subprocess.STDOUT, creationflags=0x08000000)
            for _ in range(240):
                try:
                    c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=2)
                    c.request("GET", "/health")
                    if c.getresponse().status == 200:
                        return
                except OSError:
                    pass
                time.sleep(0.5)
            sys.exit("the model server did not start")

    def post(self, path, body):
        self._start()
        if not hasattr(self.local, "c"):
            self.local.c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=600)
        self.local.c.request("POST", path, json.dumps(body), {"Content-Type": "application/json"})
        r = self.local.c.getresponse()
        out = json.loads(r.read())
        if r.status != 200:
            raise RuntimeError(out)
        return out

    def keep(self, key, make):
        if key not in self.saved:
            v = make()
            with self.lock, open(self.path, "a", encoding="utf-8") as f:
                f.write(json.dumps({"key": key, "value": v}, ensure_ascii=False) + "\n")
            self.saved[key] = v
        return self.saved[key]

    def tokens(self, text):
        return self.keep("tok:" + hashlib.sha256(text.encode()).hexdigest()[:20], lambda: self.post("/tokenize", {"content": text})["tokens"])

    def pieces(self, text):
        return self.keep("pcs:" + hashlib.sha256(text.encode()).hexdigest()[:20], lambda: [
            x["piece"] if isinstance(x["piece"], str) else "?" for x in self.post("/tokenize", {"content": text, "with_pieces": True})["tokens"]])

    def chat(self, prompt, n, seed):
        k = "chat:" + hashlib.sha256(f"{seed}|{n}|{prompt}".encode()).hexdigest()[:20]
        return self.keep(k, lambda: self.post("/completion", {"prompt": wrap(prompt), "n_predict": n, "seed": seed, "temperature": TEMP,
                                                              "top_p": 0.95, "stop": ["<|im_end|>"]})["content"].strip())

    def write(self, name, prompt, marked, seed, slot, length=LENGTH):
        """One text, one word piece at a time: take the model's likeliest 50, lean toward green if marked, pick."""
        def make():
            R, ids, out, first = random.Random(f"{name}|{marked}|{seed}"), self.post("/tokenize", {"content": wrap(prompt), "parse_special": True})["tokens"], [], None
            for _ in range(length):
                r = self.post("/completion", {"prompt": ids + out, "n_predict": 1, "n_probs": TOPK, "samplers": ["top_k"], "top_k": TOPK, "post_sampling_probs": True,
                                               "cache_prompt": True, "id_slot": slot})
                top = r["completion_probabilities"][0]["top_probs"]
                prev = out[-1] if out else ids[-1]
                lean = [(math.log(max(c["prob"], 1e-30)) + (DELTA if marked and green(prev, c["id"]) else 0)) / TEMP for c in top]
                m = max(lean)
                w = [math.exp(x - m) for x in lean]
                c = R.choices(top, w)[0]
                if c["id"] in (151645, 151643):          # the model is finished
                    break
                if len(out) == 40:                        # keep one real step to show
                    plain = [max(x["prob"], 1e-30) ** (1 / TEMP) for x in top]
                    s0, s1 = sum(plain), sum(w)
                    first = [[x["token"], green(prev, x["id"]), round(100 * a / s0, 1), round(100 * b / s1, 1)] for x, a, b in zip(top, plain, w)][:8]
                out.append(c["id"])
            return {"text": self.post("/detokenize", {"tokens": out})["content"], "pieces": len(out), "step40": first}
        return self.keep(f"write:{name}|{marked}|{seed}|{length}", make)


def wrap(p):
    return f"<|im_start|>system\nYou are a helpful writer.<|im_end|>\n<|im_start|>user\n{p}<|im_end|>\n<|im_start|>assistant\n"


def spread(items, fn):
    """Run fn(item, slot) on SLOTS threads, each thread keeping its own model slot."""
    out, todo, lock = [None] * len(items), list(enumerate(items)), threading.Lock()

    def work(slot):
        while True:
            with lock:
                if not todo:
                    return
                i, x = todo.pop(0)
            out[i] = fn(x, slot)
    with ThreadPoolExecutor(SLOTS) as ex:
        list(ex.map(work, range(SLOTS)))
    return out


def rate(zs):
    return {"found": sum(z > PASS for z in zs), "n": len(zs), "median_z": round(st.median(zs), 2)}


def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(100 * (c - h)), round(100 * (c + h))]


def swap(text, pct, pool, R):
    """Replace pct% of the words, chosen at random, with other words from the unmarked texts."""
    w = re.findall(r"\S+|\s+", text)
    at = [i for i, x in enumerate(w) if not x.isspace()]
    for i in R.sample(at, round(len(at) * pct / 100)):
        w[i] = R.choice(pool)
    return "".join(w)


def main():
    M, T0 = Model(EV / "answers.jsonl"), time.time()
    log = []

    def say(s):
        log.append(s)
        print(s, flush=True)

    # 100 topics; where the model refused or stopped early (under 150 pieces) in either version, a spare topic takes its place
    jobs = [(t, m) for t in TOPICS for m in (True, False)]
    got = dict(zip(jobs, spread(jobs, lambda j, s: M.write(j[0], f"Write a short story about {j[0]}.", j[1], 1, s))))
    short = [t for t in TOPICS if min(got[t, True]["pieces"], got[t, False]["pieces"]) < 150]
    topics = [t for t in TOPICS if t not in short][:100]
    say(f"texts: {len(TOPICS)} topics, {len(short)} skipped because the model refused or stopped early, first {len(topics)} of the rest used")
    assert len(set(TOPICS)) == len(TOPICS) and len(topics) == 100
    jobs = [(t, m) for t in topics for m in (True, False)]
    texts = [got[j] for j in jobs]
    marked, plain = [got[t, True]["text"] for t in topics], [got[t, False]["text"] for t in topics]
    print(f"texts ready after {time.time() - T0:.0f} s", flush=True)
    tok = lambda ts: spread(ts, lambda t, s: M.tokens(t))    # noqa: E731
    Tm, Tp = tok(marked), tok(plain)
    cm, cp, cw = [check(t) for t in Tm], [check(t) for t in Tp], [check(t, WRONG_KEY) for t in Tm]
    R = {"settings": {"lean": DELTA, "temperature": TEMP, "choices": TOPK, "pieces": LENGTH, "bar_z": PASS}}
    R["marked"] = {**rate([c["z"] for c in cm]), "green_pct": round(st.mean(c["pct"] for c in cm), 1), "z": [round(c["z"], 2) for c in cm]}
    R["plain"] = {**rate([c["z"] for c in cp]), "green_pct": round(st.mean(c["pct"] for c in cp), 1), "z": [round(c["z"], 2) for c in cp]}
    R["wrong_key"] = {**rate([c["z"] for c in cw]), "green_pct": round(st.mean(c["pct"] for c in cw), 1)}
    for k in ("marked", "plain", "wrong_key"):
        say(f"{k}: found in {R[k]['found']} of {R[k]['n']}, {R[k]['green_pct']}% green, median score {R[k]['median_z']}")
    # how much text it needs
    R["length"] = {n: {**rate([check(t[:n])["z"] for t in Tm if len(t) >= n]), "plain_found": sum(check(t[:n])["z"] > PASS for t in Tp if len(t) >= n)} for n in (25, 50, 75, 100, 150, 190)}
    for n, d in R["length"].items():
        say(f"length: first {n} pieces: found in {d['found']} of {d['n']} (unmarked: {d['plain_found']}), median score {d['median_z']}")
    # text written by people (a public-domain novel, cut in 200-piece windows)
    book = EV / "book.txt"
    wins = []
    if book.exists():
        words = book.read_text(encoding="utf-8").split()
        wins = [" ".join(words[i:i + 150]) for i in range(0, len(words) - 150, 150)][:150]
        hz = [check(t[:LENGTH])["z"] for t in tok(wins)]
        R["human"] = {**rate(hz), "highest": round(max(hz), 2)}
        say(f"human: found in {R['human']['found']} of {R['human']['n']} passages, highest score {R['human']['highest']}")
    # swapping words
    pool = [w for t in plain for w in t.split()]
    R["swap"] = {0: {**rate([c["z"] for c in cm]), "green_pct": R["marked"]["green_pct"], "per_100": R["marked"]["found"]}}
    for p in EDITS:
        cs = [check(t) for t in tok([swap(t, p, pool, random.Random(f"swap|{p}|{i}|{k}")) for k in range(10) for i, t in enumerate(marked)])]   # ten different swaps of every text
        R["swap"][p] = {**rate([c["z"] for c in cs]), "green_pct": round(st.mean(c["pct"] for c in cs), 1), "per_100": round(100 * sum(c["z"] > PASS for c in cs) / len(cs))}
    for p, d in R["swap"].items():
        say(f"swap: {p}% of the words: found in {d['found']} of {d['n']}, {d['green_pct']}% green, median score {d['median_z']}")
    # rewriting by the same model, without the mark: lightly, through another language, and from short notes of what happens
    rw = spread(marked, lambda t, s: M.chat("Rewrite this text in your own words. Keep the meaning, change the wording and the sentences. Reply with the new text only.\n\n" + t, 320, 7))
    fr = spread(marked, lambda t, s: M.chat("Translate this text into French. Reply with the translation only.\n\n" + t, 420, 7))
    en = spread(fr, lambda t, s: M.chat("Translate this text into English. Reply with the translation only.\n\n" + t, 420, 7))
    notes = spread(marked, lambda t, s: M.chat("Write down what happens in this text as five very short notes, a few words each.\n\n" + t, 110, 7))
    re_ = spread(notes, lambda t, s: M.chat("Write a short story of about 150 words from these notes. Reply with the story only.\n\n" + t, 260, 7))
    for name, ts in (("rewrite", rw), ("french_and_back", en), ("retold_from_notes", re_)):
        tk = tok(ts)
        cs = [check(t[:LENGTH]) for t in tk]
        kept = []
        for a, b in zip(marked, ts):
            wa, wb = [re.sub(r"\W", "", x).lower() for x in a.split()], [re.sub(r"\W", "", x).lower() for x in b.split()]
            ga = set(zip(wa, wa[1:], wa[2:]))
            kept.append(100 * len(ga & set(zip(wb, wb[1:], wb[2:]))) / max(1, len(ga)))
        R[name] = {**rate([c["z"] for c in cs]), "green_pct": round(st.mean(c["pct"] for c in cs), 1), "interval": wilson(sum(c["z"] > PASS for c in cs), len(cs)),
                   "three_word_runs_kept_pct": round(st.mean(kept), 1), "median_pieces": st.median(map(len, tk)), "z": [round(c["z"], 2) for c in cs]}
        say(f"{name}: found in {R[name]['found']} of {R[name]['n']}, {R[name]['green_pct']}% green, median score {R[name]['median_z']}; "
            f"{R[name]['three_word_runs_kept_pct']}% of three-word runs kept, {R[name]['median_pieces']} pieces")
    # answers with only one right wording
    fj = [(p, s) for p in FIXED for s in (1, 2, 3)]
    fx = spread(fj, lambda j, s: M.write(j[0], j[0], True, j[1], s))
    fc = [check(t) for t in tok([x["text"] for x in fx])]
    R["fixed_answers"] = {**rate([c["z"] for c in fc]), "green_pct": round(st.mean(c["pct"] for c in fc), 1), "median_pairs": st.median(c["n"] for c in fc)}
    say(f"fixed answers (counting, lists): found in {R['fixed_answers']['found']} of {R['fixed_answers']['n']}, {R['fixed_answers']['green_pct']}% green, median score {R['fixed_answers']['median_z']}")
    # one text to show: the median one
    i = sorted(range(100), key=lambda i: cm[i]["z"])[50]
    pcs, ids = M.pieces(marked[i]), Tm[i]
    R["example"] = {"topic": topics[i], "text": marked[i], "check": cm[i], "pieces": pcs, "green": [None] + [int(green(a, b)) for a, b in zip(ids, ids[1:])],
                    "plain_text": plain[i], "plain_check": cp[i], "plain_pieces": M.pieces(plain[i]), "plain_green": [None] + [int(green(a, b)) for a, b in zip(Tp[i], Tp[i][1:])],
                    "rewrite_text": rw[i], "rewrite_pieces": M.pieces(rw[i]), "rewrite_green": (lambda t: [None] + [int(green(a, b)) for a, b in zip(t, t[1:])])(M.tokens(rw[i]))}
    R["steps"] = [{"topic": t, "before": x["text"], "choices": x["step40"]} for (t, m), x in zip(jobs, texts) if m and x["step40"]]
    # the step the film shows: "a rainy picnic", word piece 41, with the text before it
    i = topics.index("a rainy picnic")
    pcs = M.pieces(marked[i])[:40]
    so_far = "".join(pcs)
    R["step_shown"] = {"topic": topics[i], "pieces": pcs, "text": so_far, "tail": " ".join(so_far.split()[-7:])}
    (EV / "measurements.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    (EV / "run.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    if M.proc:
        M.proc.kill()


if __name__ == "__main__":
    main()
