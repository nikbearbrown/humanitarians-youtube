"""mlm_toy.py — a toy masked-word guesser in numpy: does seeing BOTH sides of a blank help?

Backs the "left only vs. both sides" numbers on screen in claude-hai-bert (B05).

Corpus: a small BUILT-IN synthetic corpus (generated below from a toy grammar of everyday sentences;
nothing downloaded). 3,000 sentences, seeded, split 2,400 train / 600 held-out test.

Task (BERT's masked-language-model objective, at toy scale): hide 15 % of the words in a sentence,
replace them with [MASK], and guess each hidden word from its context.

Two guessers with the SAME capacity (four context slots each, same features, same training):
  * LEFT ONLY  — sees the 4 words before the blank (what a left-to-right model has when it reaches a word)
  * BOTH SIDES — sees 2 words before AND 2 words after the blank (what BERT's bidirectional reading gives)

Each guesser is a softmax regression over the vocabulary on one-hot (slot, word) features, trained by
full-batch gradient descent with fresh random 15 % masks every epoch. Accuracy = share of held-out
masked words guessed exactly (argmax), over a fixed seeded test mask.

Run:  .venv/bin/python -I youtube/brutalist/claude-hai-bert/evidence/mlm_toy.py
Writes mlm_toy.json (read by make_scene_data.py) and prints a summary (saved as mlm_toy.out.txt).
"""
import json
import pathlib
import time

import numpy as np

SEED = 2018
HERE = pathlib.Path(__file__).resolve().parent
rng = np.random.default_rng(SEED)

# ---------------------------------------------------------------------------
# 1. built-in corpus — a toy grammar of everyday sentences
# ---------------------------------------------------------------------------
SUBJ = ["the traveler", "the student", "the doctor", "my sister", "our teacher", "the farmer", "a friend"]
FOOD_A = ["banana", "pear", "cake", "sandwich", "carrot"]
FOOD_AN = ["apple", "egg", "orange", "onion", "olive"]
PLACE_ACT = [("library", "read", "books"), ("bank", "open", "accounts"), ("market", "buy", "fruit"),
             ("park", "walk", "dogs"), ("airport", "catch", "flights"), ("office", "answer", "emails")]
IN_C = ["box", "bag", "drawer"]
ON_C = ["table", "shelf", "desk"]
ITEMS = ["keys", "phone", "book", "letter", "passport"]
SG = [("dog", "is"), ("road", "is"), ("room", "is"), ("train", "is")]
PL = [("dogs", "are"), ("roads", "are"), ("rooms", "are"), ("trains", "are")]
ADJ = ["quiet", "busy", "old", "clean", "late"]
COUNTRIES = ["brazil", "india", "japan", "kenya", "mexico", "canada", "france"]


def pick(xs):
    return xs[rng.integers(len(xs))]


def sentence():
    k = rng.integers(6)
    s = pick(SUBJ)
    if k == 0:   # article depends on the NEXT word
        food = pick(FOOD_A + FOOD_AN)
        return f"{s} ate {'an' if food in FOOD_AN else 'a'} {food} today"
    if k == 1:   # place <-> activity
        place, verb, obj = pick(PLACE_ACT)
        return f"{s} went to the {place} to {verb} {obj}"
    if k == 2:   # preposition depends on the container AFTER it
        c = pick(IN_C + ON_C)
        return f"{s} left the {pick(ITEMS)} {'in' if c in IN_C else 'on'} the {c}"
    if k == 3:   # agreement depends on the noun BEFORE it
        n, v = pick(SG + PL)
        return f"the {n} {v} {pick(ADJ)} tonight"
    if k == 4:   # a direction sentence (the hook's shape)
        a, b = rng.choice(len(COUNTRIES), 2, replace=False)
        return f"{s} from {COUNTRIES[a]} flew to {COUNTRIES[b]} last week"
    place, verb, obj = pick(PLACE_ACT)
    return f"after work {s} drove to the {place}"


N_SENT, N_TRAIN = 3000, 2400
sents = [sentence().split() for _ in range(N_SENT)]
train, test = sents[:N_TRAIN], sents[N_TRAIN:]
PAD, MASK = "<pad>", "[MASK]"
vocab = sorted({w for s in sents for w in s})
itos = vocab + [PAD, MASK]
stoi = {w: i for i, w in enumerate(itos)}
V, C = len(vocab), len(itos)   # V = guessable words, C = context tokens incl. pad/mask

WINDOWS = {"left only": [-4, -3, -2, -1], "both sides": [-2, -1, 1, 2]}
MASK_RATE = 0.15


def mask_sentence(n, r):
    """15 % of positions, at least one."""
    m = r.random(n) < MASK_RATE
    if not m.any():
        m[r.integers(n)] = True
    return m


def features(batch, masks, offsets):
    """one row per masked word: indices of active (slot, token) features + the target."""
    rows, ys = [], []
    for s, m in zip(batch, masks):
        ids = [stoi[w] for w in s]
        seen = [stoi[MASK] if m[i] else ids[i] for i in range(len(s))]
        for i in np.flatnonzero(m):
            ctx = []
            for j, o in enumerate(offsets):
                p = i + o
                tok = seen[p] if 0 <= p < len(s) else stoi[PAD]
                ctx.append(j * C + tok)
            rows.append(ctx)
            ys.append(ids[i])
    return np.array(rows), np.array(ys)


def fit(offsets, epochs=800, lr=5.0, l2=1e-4, seed=SEED):
    r = np.random.default_rng(seed)
    D = len(offsets) * C
    Wt = np.zeros((D, V))
    b = np.zeros(V)
    for ep in range(epochs):
        masks = [mask_sentence(len(s), r) for s in train]
        X, y = features(train, masks, offsets)
        logits = Wt[X].sum(1) + b
        logits -= logits.max(1, keepdims=True)
        p = np.exp(logits)
        p /= p.sum(1, keepdims=True)
        p[np.arange(len(y)), y] -= 1
        p /= len(y)
        g = np.zeros_like(Wt)
        for j in range(X.shape[1]):
            np.add.at(g, X[:, j], p)
        Wt -= lr * (g + l2 * Wt)
        b -= lr * p.sum(0)
    return Wt, b


def predict(model, X):
    Wt, b = model
    return (Wt[X].sum(1) + b).argmax(1)


t0 = time.time()
test_masks = [mask_sentence(len(s), np.random.default_rng(SEED + 7 + k)) for k, s in enumerate(test)]
res, models = {}, {}
for name, offs in WINDOWS.items():
    models[name] = fit(offs)
    X, y = features(test, test_masks, offs)
    hit = predict(models[name], X) == y
    res[name] = {"offsets": offs, "n_masked": int(len(y)), "correct": int(hit.sum()), "accuracy": float(hit.mean())}

# worked examples shown on screen: one blank each, every guesser's top guess
EXAMPLES = [("my sister ate an egg today", 3), ("the student left the keys on the shelf", 5),
            ("our teacher went to the library to read books", 5)]
examples = []
for text, pos in EXAMPLES:
    s = text.split()
    m = np.zeros(len(s), bool)
    m[pos] = True
    e = {"text": text, "masked_index": pos, "answer": s[pos]}
    for name, offs in WINDOWS.items():
        X, _ = features([s], [m], offs)
        e[name] = itos[int(predict(models[name], X)[0])]
    examples.append(e)

out = {
    "seed": SEED, "numpy": np.__version__, "n_sentences": N_SENT, "n_train": N_TRAIN, "n_test": len(test),
    "vocab_size": V, "mask_rate": MASK_RATE, "results": res, "examples": examples,
    "runtime_s": round(time.time() - t0, 1),
}
(HERE / "mlm_toy.json").write_text(json.dumps(out, indent=1) + "\n")
print(f"numpy {np.__version__}, seed {SEED}: {N_SENT} sentences ({N_TRAIN} train / {len(test)} test), vocab {V}, mask {MASK_RATE:.0%}")
for name, r_ in res.items():
    print(f"  {name:10s} context {r_['offsets']}: {r_['correct']}/{r_['n_masked']} masked words = {r_['accuracy']:.1%}")
for e in examples:
    print(f"  '{e['text']}' blank #{e['masked_index']} ({e['answer']}): left only -> {e['left only']}, both sides -> {e['both sides']}")
print(f"  {out['runtime_s']} s")
