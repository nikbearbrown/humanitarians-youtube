# FACTCHECK — Ep. 23, *Ask for the List.*

Every figure spoken or shown is **computed by this reel's own code** and
asserted before any plate is written:

```
python -I assets/gen_lit.py        # ten asserted claims, then five plates
python -I assets/litsearch.py      # the decision table, printed
```

If any assertion fails the generator raises and **writes no plate at all**.

---

## F1 — Two kinds of input, kept apart on purpose

**Order-of-magnitude facts about the literature** (publication rate, growth,
how much one person reads) are *stated inputs* chosen to be ordinary and
checkable. **Everything downstream of them is computed.** The reel never
attributes a figure to a named database, paper or product.

## F2 — Growth and the career total · C1, C2

25,000 refereed papers a year compounding at 3.5% doubles the rate every
**20.1 years** (asserted into 19.5–20.5) and totals **1,290,567** over 30
years (asserted into 1.25–1.35 M). Against 100 read a year that is
**0.232%** — asserted below 0.3%. The spoken "one point three million" and
"three thousand" are those figures.

## F3 — The retriever is one stated parameter, and the film says so

The rank of the paper you need is modelled as **geometric**: each successive
result is the right one with probability `g`, so `P(found by k) = 1-(1-g)^k`.
`g = 0.15` is "a decent retriever" and `g = 0.02` "a keyword search on the
wrong vocabulary". **These are assumptions of a worked example, not
measurements of any system**, and `SOURCES.md` repeats it. At `g = 0.15`
recall at 20 results is **96%** (asserted into 0.95–0.97).

What the model buys is a closed form to check against. What the episode
claims is the *shape* — that `k*` moves with `D` and collapses with `g` —
and that holds for any decreasing miss-probability curve.

## F4 — The cost equation, and the algebra behind B05 · C5

`C(k) = (1-g)^k · D + k · c`. The optimum is found by an **integer scan**,
and separately checked against the derivative's
`k* = ln(c / (-D ln(1-g))) / ln(1-g)` — asserted to agree **within one
result** at three different (g, D) pairs. So the equation B05 sets is the
equation the plates are drawn from.

**The superscript is load-bearing, not decorative.** Written flat as
`(1-g)k D`, the expression says the miss probability *grows* with k, the
exact opposite of the beat. `_sup()` sets a real raised exponent.

## F5 — The two optima · C4, C6, C8

Same retriever, `c = 0.5 h` per result:

| question | D | k* | expected cost |
|---|---|---|---|
| "has anyone done this?" | 2,000 h (a person-year) | **40** | **23.0 h** |
| "what is the best value?" | 4 h (an afternoon) | **2** | **3.9 h** |

Asserted exactly (`kb == 40 and ks == 2`). The spoken "twenty times the
reading" is 40 ÷ 2.

## F6 — The summary's price · C7 — and why it is not a scare · C8

k = 1 on the big question costs **1,700.5 expected hours** (asserted into
1700–1701), which is **74×** the cost of reading 40 (asserted > 70×).

**And on the small question k = 1 costs 3.90 h against the optimum's
3.89 h** — asserted to agree within 0.05 h. The reel says this out loud. The
claim is not "summaries are bad"; it is "a summary fixes k at 1, which is
right for small questions and catastrophic for large ones."

## F7 — The falsification · C9, C10

At `g = 0.02` the optimum moves to **217 results and 133 hours** — asserted
to be more than 5× the good retriever's bill. The spoken "nearly six times"
is 5.8×.

And at `g = 0` — the paper is not in the index — `best_k()` returns **0**,
asserted, and `C(50) > C(0)`: the curve only rises. `best_k()` is a scan
rather than the closed form **specifically so that this case returns an
answer** instead of a domain error, and the code says so.

## F8 — D is an input, and the reel is explicit about it

2,000 h and 4 h are **stated stakes**, not measured ones. That is the point
of the episode rather than a weakness in it: B07's closing line is *what a
miss costs is not in the literature*, and the verdict card repeats it. A
viewer is meant to substitute their own D.

## F9 — Every on-screen coordinate is derived, not eyeballed

The two minima in B06, the shallow minimum ringed in B09, and the panel
centres the B06 captions hang from are printed by `gen_lit.py`
(`MIN_BIG_DX/DY`, `MIN_SMALL_DX/DY`, `WEAK_MIN_DX/DY`, `PANEL_CX`) and
restated as constants in `scenes.py`.

## F10 — Two axis decisions that could have lied, and were made the other way

- **`growth.png` is linear.** On a log axis 3,000 would look like a
  respectable fraction of 1.3 million. Linear, the read line sits on the
  axis, which is the fact.
- **`cost.png`'s two panels do NOT share a y-scale, and the on-screen
  citation says so.** Shared, the right-hand panel is a flat line on the
  floor and its minimum — the whole point of that panel — is invisible. What
  the beat compares is *where along k* each minimum sits.
- **The left panel's cliff is STOPPED where it leaves the window, not
  clamped along the top**, so nothing is drawn at a value it does not have.

## F11 — What the reel does NOT claim

- It does not grade, name or benchmark any real literature tool or database.
- It does not claim language models hallucinate citations at any particular
  rate — that claim would need data this reel does not have, and it is not
  made.
- It does not claim summaries are useless; C8 is in the film precisely to
  stop that reading.
- It does not claim `g` is measurable from the outside. B09's point is that
  you often cannot tell which regime you are in — which is why it ends by
  sending you to a person.
