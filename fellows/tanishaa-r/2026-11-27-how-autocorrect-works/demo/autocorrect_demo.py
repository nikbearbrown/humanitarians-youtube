"""autocorrect_demo.py — a tiny autocorrect (Peter Norvig's method), run for real.

1. Vocabulary + how common each word is: wordfreq's English list (top 50,000 words).
2. For a typed word: if it's a known word, leave it alone.
   Otherwise generate every string ONE edit away (delete, swap neighbours, replace, insert a letter),
   keep the real words, and pick the most common. If none, try TWO edits.
Writes autocorrect_output.json.
"""
import json
from wordfreq import top_n_list, word_frequency

WEB = top_n_list("en", 50000)
# The web list includes common typos ("teh", "recieve"), so keep only words that are also in
# the macOS dictionary file (/usr/share/dict/words, Webster's 2nd, public domain).
DICT = {w.strip() for w in open("/usr/share/dict/words") if w.strip().islower()}
VOCAB = [w for w in WEB if w in DICT]
KNOWN = set(VOCAB)
TYPOS_IN_WEB_LIST = [w for w in ["teh", "recieve", "thier", "wierd", "definately", "ther"] if w in WEB]
FREQ = {w: word_frequency(w, "en") for w in VOCAB}
LETTERS = "abcdefghijklmnopqrstuvwxyz"


def edits1(w):
    splits = [(w[:i], w[i:]) for i in range(len(w) + 1)]
    deletes = [a + b[1:] for a, b in splits if b]
    swaps = [a + b[1] + b[0] + b[2:] for a, b in splits if len(b) > 1]
    replaces = [a + c + b[1:] for a, b in splits if b for c in LETTERS]
    inserts = [a + c + b for a, b in splits for c in LETTERS]
    return deletes, swaps, replaces, inserts


def all1(w):
    return set().union(*edits1(w))


def correct(w):
    if w in KNOWN:
        return {"typed": w, "known_word": True, "chosen": w, "candidates": []}
    c1 = all1(w)
    cands = [x for x in c1 if x in KNOWN]
    dist = 1
    if not cands:
        cands = list({y for x in c1 for y in all1(x) if y in KNOWN}); dist = 2
    cands.sort(key=lambda x: -FREQ[x])
    d, s, r, i = edits1(w)
    return {"typed": w, "known_word": False, "edit_distance": dist,
            "one_edit_strings": len(c1),
            "one_edit_raw": {"deletes": len(d), "swaps": len(s), "replaces": len(r), "inserts": len(i)},
            "real_words_found": len(cands),
            "chosen": cands[0] if cands else None,
            "candidates": [{"word": x, "per_million": round(FREQ[x] * 1e6, 1)} for x in cands[:6]]}


TESTS = ["teh", "speling", "recieve", "korrect", "acress", "thier", "ther", "wierd", "definately",
         "by", "form", "there"]
out = {"vocab_size": len(VOCAB), "web_list_size": len(WEB), "typos_in_web_list": TYPOS_IN_WEB_LIST, "results": [correct(w) for w in TESTS]}
# real-word mistakes: autocorrect alone can't see them
out["sentences"] = [{"typed": s, "words_changed": [w for w in s.lower().rstrip('.').split() if w not in KNOWN]}
                    for s in ["I want to by a book.", "Please fill out the form.", "Please fill out the from."]]
out["teh_one_edit_strings"] = sorted(all1("teh"))
out["teh_real_words"] = [c["word"] for c in correct("teh")["candidates"]] and sorted(
    [x for x in all1("teh") if x in KNOWN], key=lambda x: -FREQ[x])
out["typo_rank_in_web_list"] = {w: WEB.index(w) + 1 for w in TYPOS_IN_WEB_LIST}
open("autocorrect_output.json", "w").write(json.dumps(out, indent=1))
for r in out["results"]:
    print(r["typed"], "->", r["chosen"], "" if r["known_word"] else
          f"(dist {r['edit_distance']}, {r['one_edit_strings']} strings, {r['real_words_found']} real) "
          + ", ".join(f"{c['word']}:{c['per_million']}" for c in r["candidates"]))
print(out["sentences"]); print(len(VOCAB), TYPOS_IN_WEB_LIST)
