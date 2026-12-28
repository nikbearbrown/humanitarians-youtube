"""cd_toy.py — constrained decoding on a toy vocabulary, in numpy (the evidence behind every
number from OUR run that claude-hai-constrained-decoding shows on screen).

The schema (2 fields, fixed order):   {"age": integer 0-99, "name": string of 1-5 letters}
  valid output looks like             {"age":42,"name":"Alice"}

The toy vocabulary has 30 tokens, several of them multi-character ('{"', '":', '",', '"}', '"},',
'"name"', 'Alice' split as 'Al' + 'ice', ...), so tokens do NOT line up with grammar symbols.

The toy "model": at each step every token gets a logit
    logit[t] = BIGRAM[prev, t] + KNOW * legal(t)
BIGRAM is a seeded N(0, 1) table (the model's arbitrary habits, e.g. chatty 'Sure' openers);
KNOW is a fixed bonus for tokens the schema allows next (the model has "mostly learned" JSON).
Softmax turns logits into probabilities and one token is sampled. Generation stops at <eos>
or after MAX_TOKENS tokens.

Two decoders, same model, same seeds:
  free        — sample from all 30 tokens (plain next-token sampling; nothing knows about JSON)
  constrained — a hand-written character-level finite-state machine (FSM) for the schema; every
                token that would take the FSM to a dead state gets logit -inf, softmax renormalises
                over what is left, <eos> is legal only in the accepting state. The allowed set per
                state is PRECOMPUTED once (Willard & Louf 2023 idea), so each step is a lookup.

Every output is parsed with json.loads (and separately checked against the schema).
Run:  .venv/bin/python -I youtube/brutalist/claude-hai-constrained-decoding/evidence/cd_toy.py
Writes cd_toy.json + cd_toy.out.txt next to this file.
"""
import json
import pathlib
import time

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SEED = 2023
N_GEN = 1000
MAX_TOKENS = 40
KNOW = 6.0       # draft run used 3.0 (free valid 0.5 %, see run0_draft.log); raised once so the toy is "mostly right", then frozen
TEMP = 1.0

EOS = "<eos>"
VOCAB = [
    "{", "}", '"', ":", ",", " ", "\n",
    '{"', '":', '",', '"}', '"},',
    "age", "name", '"age"', '"name"',
    "Al", "ice", "Bob", "Ann", "e", '"Bob"',
    "0", "1", "2", "4", "12", "42",
    "Sure", EOS,
]
assert len(VOCAB) == 30 and len(set(VOCAB)) == 30
V = len(VOCAB)
EOS_ID = VOCAB.index(EOS)
BOS_ID = V  # the start-of-text row of the bigram table

# ---------------------------------------------------------------------------
# The hand-written FSM (characters). State ids are ints; DEAD = -1.
# ---------------------------------------------------------------------------
LETTERS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz")
DIGITS = set("0123456789")
NAME_MAX = 5


def build_fsm():
    trans = {}  # state -> {char: state}
    names = {}
    n = [0]

    def new(label):
        s = n[0]
        n[0] += 1
        trans[s] = {}
        names[s] = label
        return s

    def literal(start, text, label):
        s = start
        for i, ch in enumerate(text):
            nxt = new(f"{label}[{i + 1}]")
            trans[s][ch] = nxt
            s = nxt
        return s

    start = new("start")
    s = literal(start, '{"age":', "key age")
    # age: '0' | [1-9][0-9]?   (0-99, no leading zero: json.loads rejects 012)
    a_zero, a_one, a_two = new("age=0"), new("age 1 digit"), new("age 2 digits")
    trans[s]["0"] = a_zero
    for d in DIGITS - {"0"}:
        trans[s][d] = a_one
    for d in DIGITS:
        trans[a_one][d] = a_two
    after_age = literal(a_zero, ',"name":"', "key name")
    for src in (a_one, a_two):          # share the same continuation
        trans[src][","] = trans[a_zero][","]
    # name: 1..NAME_MAX letters, then '"}'
    prev = after_age
    letter_states = []
    for k in range(1, NAME_MAX + 1):
        ls = new(f"name {k} letters")
        for ch in LETTERS:
            trans[prev][ch] = ls
        letter_states.append(ls)
        prev = ls
    q = new('closing "')
    for ls in letter_states:
        trans[ls]['"'] = q
    accept = new("accept")
    trans[q]["}"] = accept
    return trans, names, start, accept


TRANS, STATE_NAMES, START, ACCEPT = build_fsm()


def walk(state, text):
    for ch in text:
        state = TRANS.get(state, {}).get(ch, -1)
        if state == -1:
            return -1
    return state


def allowed_by_walking(state):
    """The slow way: test every token in the vocabulary, character by character."""
    out = {}
    for t, tok in enumerate(VOCAB):
        if tok == EOS:
            if state == ACCEPT:
                out[t] = state
            continue
        nxt = walk(state, tok)
        if nxt != -1:
            out[t] = nxt
    return out


# Precompute the index once: FSM state -> {allowed token id: next state}.
t0 = time.perf_counter()
INDEX = {s: allowed_by_walking(s) for s in TRANS}
INDEX_MS = (time.perf_counter() - t0) * 1000
LIVE_STATES = [s for s in TRANS if INDEX[s]]

# ---------------------------------------------------------------------------
# The toy model
# ---------------------------------------------------------------------------
rng0 = np.random.default_rng(SEED)
BIGRAM = rng0.normal(0.0, 1.0, size=(V + 1, V))


def logits_at(prev_id, state):
    """The model's logits. `state` is where the schema FSM would be (DEAD = -1 once the text has
    already broken the format: then the model's JSON knowledge has nothing to point at)."""
    z = BIGRAM[prev_id].copy()
    if state != -1:
        for t in INDEX[state]:
            z[t] += KNOW
    return z / TEMP


def softmax(z):
    z = z - np.max(z[np.isfinite(z)])
    e = np.exp(z)
    return e / e.sum()


def track(state, tok_id):
    """Advance the FSM by one token (used to give the free model its JSON bonus too)."""
    if state == -1:
        return -1
    return INDEX[state].get(tok_id, -1)


def generate(rng, constrained, record=None):
    prev, state, out = BOS_ID, START, []
    for step in range(MAX_TOKENS):
        z = logits_at(prev, state)
        if constrained:
            mask = np.full(V, -np.inf)
            for t in INDEX[state]:            # one lookup, no vocabulary scan
                mask[t] = 0.0
            zm = z + mask
            p = softmax(zm)
        else:
            p = softmax(z)
        t = int(rng.choice(V, p=p))
        if record is not None:
            record.append(dict(step=step, prefix="".join(out), state=int(state), logits=z.tolist(), p=p.tolist(), pick=t))
        if t == EOS_ID:
            break
        out.append(VOCAB[t])
        state = track(state, t)
        prev = t
    return "".join(out)


def check(text):
    try:
        obj = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return False, False
    ok = (isinstance(obj, dict) and list(obj.keys()) == ["age", "name"]
          and isinstance(obj["age"], int) and not isinstance(obj["age"], bool) and 0 <= obj["age"] <= 99
          and isinstance(obj["name"], str) and 1 <= len(obj["name"]) <= NAME_MAX and obj["name"].isalpha())
    return True, ok


def fail_kind(text):
    s = text.lstrip()
    if not s.startswith("{"):
        return "text before the opening brace"
    if s.count("{") != s.count("}"):
        return "missing or extra brace"
    return "other broken JSON"


results = {}
samples = {}
for mode in ("free", "constrained"):
    rng = np.random.default_rng(SEED + 1)   # same sampling seed for both decoders
    parsed = schema = 0
    kinds = {}
    texts = []
    lens = []
    t0 = time.perf_counter()
    for i in range(N_GEN):
        txt = generate(rng, mode == "constrained")
        a, b = check(txt)
        parsed += a
        schema += b
        texts.append(txt)
        lens.append(len(txt))
        if not a:
            k = fail_kind(txt)
            kinds[k] = kinds.get(k, 0) + 1
    ms = (time.perf_counter() - t0) * 1000
    results[mode] = dict(json_valid=parsed, schema_valid=schema, n=N_GEN, fail_kinds=kinds, ms=round(ms, 1))
    samples[mode] = texts[:12]

# ---------------------------------------------------------------------------
# One masked step to show on screen: the first constrained step whose legal set is exactly
# the closing quote '"' and '"}' (the name is at its maximum length).
# ---------------------------------------------------------------------------
show = None
rng = np.random.default_rng(SEED + 1)
for i in range(N_GEN):
    rec = []
    generate(rng, True, rec)
    for r in rec:
        legal = sorted(INDEX[r["state"]])
        if [VOCAB[t] for t in legal] == ['"', '"}']:
            show = dict(generation=i, **r)
            break
    if show:
        break
assert show, "no step with only '\"' and '\"}' legal"
z = np.array(show["logits"])
p_before = softmax(z)
legal = set(INDEX[show["state"]])
z_masked = np.array([z[t] if t in legal else -np.inf for t in range(V)])
p_after = softmax(z_masked)
order = np.argsort(-p_before)
masked_step = dict(
    generation=show["generation"], step=show["step"], prefix=show["prefix"],
    state=STATE_NAMES[show["state"]],
    before=[dict(token=VOCAB[t], p=round(float(p_before[t]), 3), legal=bool(t in legal)) for t in order[:6]],
    after=[dict(token=VOCAB[t], p=round(float(p_after[t]), 3)) for t in sorted(legal, key=lambda t: -p_after[t])],
    legal_mass_before=round(float(sum(p_before[t] for t in legal)), 3),
    picked=VOCAB[show["pick"]],
    all_tokens=[dict(token=VOCAB[t], logit=round(float(z[t]), 3), p=round(float(p_before[t]), 4), legal=bool(t in legal)) for t in order],
)
# a few rows of the precomputed index, for the screen: FSM state -> allowed tokens
INDEX_ROWS = [dict(state=STATE_NAMES[s], allowed=[VOCAB[t] for t in sorted(INDEX[s])]) for s in TRANS
              if STATE_NAMES[s] in ("start", "age 1 digit", "name 5 letters", 'closing "')]

# slow-vs-lookup cost per step, in token checks (counts, not wall-clock)
chars_walked = sum(len(t) for t in VOCAB if t != EOS)
index_entries = sum(len(v) for v in INDEX.values())

summary = dict(
    seed=SEED, n=N_GEN, max_tokens=MAX_TOKENS, know=KNOW, vocab=VOCAB, vocab_size=V,
    multi_char_tokens=[t for t in VOCAB if len(t) > 1 and t != EOS],
    schema='{"age": integer 0-99, "name": string of 1-5 letters}',
    fsm_states=len(TRANS), fsm_live_states=len(LIVE_STATES), index_entries=index_entries,
    index_build_ms=round(INDEX_MS, 2), chars_walked_per_full_scan=chars_walked,
    free=results["free"], constrained=results["constrained"],
    free_rate=results["free"]["json_valid"] / N_GEN, constrained_rate=results["constrained"]["json_valid"] / N_GEN,
    samples=samples, masked_step=masked_step, index_rows=INDEX_ROWS,
    numpy=np.__version__,
)
(HERE / "cd_toy.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n")

lines = [
    f"cd_toy.py  numpy {np.__version__}  seed {SEED}  {N_GEN} generations per decoder  max {MAX_TOKENS} tokens  KNOW {KNOW}",
    f"schema {summary['schema']}",
    f"vocabulary {V} tokens; multi-character: {', '.join(repr(t) for t in summary['multi_char_tokens'])}",
    f"FSM: {len(TRANS)} states ({len(LIVE_STATES)} with at least one legal token); index {index_entries} (state, token) entries, built once in {INDEX_MS:.2f} ms",
    f"a full vocabulary scan walks {chars_walked} characters per step; the index is one lookup",
    "",
]
for mode in ("free", "constrained"):
    r = results[mode]
    lines.append(f"{mode:12s} json.loads valid {r['json_valid']}/{N_GEN} = {100 * r['json_valid'] / N_GEN:.1f} %   "
                 f"schema valid {r['schema_valid']}/{N_GEN}   failures {r['fail_kinds']}")
lines += ["", "first free samples:"] + [f"  {s!r}" for s in samples["free"][:8]]
lines += ["first constrained samples:"] + [f"  {s!r}" for s in samples["constrained"][:8]]
ms = masked_step
lines += ["", f"masked step: generation {ms['generation']}, step {ms['step']}, prefix {ms['prefix']!r} (FSM state: {ms['state']})",
          "  before the mask (top 6 of 30):"]
lines += [f"    {b['token']!r:9s} {b['p']:.3f}  {'legal' if b['legal'] else 'masked'}" for b in ms["before"]]
lines += [f"  legal tokens held {ms['legal_mass_before']:.3f} of the probability before the mask", "  after the mask, renormalised:"]
lines += [f"    {a['token']!r:9s} {a['p']:.3f}" for a in ms["after"]]
lines += [f"  sampled: {ms['picked']!r}"]
out = "\n".join(lines) + "\n"
(HERE / "cd_toy.out.txt").write_text(out)
print(out)
