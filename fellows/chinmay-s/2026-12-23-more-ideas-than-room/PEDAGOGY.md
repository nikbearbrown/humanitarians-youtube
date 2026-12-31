# PEDAGOGY.md — More Ideas Than Room (GATE P)

**Reel:** `hai-more-ideas-than-room` · 11 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch reproduction of *Toy Models of Superposition* plus a sparse
autoencoder trained on the toy model's own activations — 20 features, 5 hidden
dimensions, a sparsity dial and an L1 sweep, NumPy only.

---

## 1. This reel teaches

Superposition — why a single neuron in a real model rarely means one clean thing — and
sparse autoencoders, the main tool for undoing it.

The reel is built around three measured findings, the last of which is uncomfortable:

1. **Only the data changed.** The same architecture keeps **5** features when every
   feature is always on, and all **20** when each is on 1% of the time. Not a different
   model. Not a bigger model. The same one, trained on data with different statistics.
2. **From the inside it looks like nonsense.** Each of the 5 slots responds strongly to
   **10–14** unrelated features. There is no name you could give any of them, and that
   is not a failure of imagination — the features are stored as directions, and the
   directions do not line up with the slots.
3. **The best reconstruction is not the true answer.** At the cheapest sparsity penalty
   the SAE leaves **0.1%** of the variance unexplained and recovers **30%** of the true
   features. At the penalty that recovers **100%**, **14.5%** goes unexplained. Faithful
   and interpretable pull in different directions.

Finding 3 is the spine. A kid-friendly explainer would end on "it found all twenty".
This one spends its longest beat (B06) on the sweep that shows what that number cost.

## 2. Provenance

Every on-screen figure is parsed from the notebook's **own recorded outputs** under
**12 assertions**, nine of which encode the argument rather than a value:

```python
assert DENSE_ROW[2] == M_DIM          # dense: it keeps exactly as many as it has room for
assert SPARSE_ROW[2] == N_FEAT        # sparse: ALL of them, in far fewer dimensions
assert SPARSE_ROW[2] > 3 * M_DIM      # genuine over-packing, not rounding
assert all(a[2] <= b[2] for a, b in zip(KEPT, KEPT[1:]))    # sparser never keeps fewer
assert all(n["count"] > 1 for n in NEURONS)                 # no slot means one thing
assert min(n["count"] for n in NEURONS) >= M_DIM * 2        # every slot thoroughly mixed
assert RECOVERED == REPRESENTED == N_FEAT
assert ACTIVE_PER < DICT_SIZE / 10                          # the dictionary really is sparse
assert CORR_MIN > 0.85
assert TIDIEST["found"] < TRUEST["found"] / 2   # ← best reconstruction finds fewest true features
assert TRUEST["missed"] > 10 * TIDIEST["missed"]
assert WORST["found"] <= TRUEST["found"]        # and pushing further is worse again
```

`TIDIEST` and `TRUEST` are derived from the sweep rather than hard-coded — the script
picks the row with the least unexplained variance and the row with the most features
recovered, then asserts they are **different rows**. If a rerun ever made them the same
row, the build fails rather than the reel quietly losing its point.

The polysemanticity grid in B04 shows the notebook's **own printed feature lists** per
neuron, not a schematic: each terracotta square is a feature index the notebook recorded
as strongly driving that slot.

**Values on screen:** 20 features into 5 dimensions · features kept at 100% / 30% / 10%
/ 3% / 1% activity = **5 / 10 / 14 / 16 / 20** · slots respond to **12 / 13 / 10 / 10 /
14** features · SAE recovers **20 of 20** at cosine > 0.9 · **1.96** of 40 dictionary
entries active per input against **1.1** truly active · correlation median 0.94, min 0.90 ·
the λ sweep **0.003 / 0.01 / 0.03 / 0.1 / 0.3 / 1.0** → drawers **8.17 / 8.26 / 6.54 /
5.85 / 1.93 / 0.85**, unexplained **0.1% / 0.1% / 0.4% / 3.1% / 14.5% / 47.7%**,
recovered **30% / 35% / 35% / 75% / 100% / 95%**.

## 3. How the ideas are carried

| Real concept | What a child sees |
|---|---|
| features as directions in activation space | twenty things it might need to notice |
| the dimension budget | five slots to notice them with |
| feature importance weighting | it keeps the ones that matter most and bins the rest |
| sparsity | how often each thing actually comes up |
| superposition as an optimal strategy | a bet that two rare things rarely turn up together |
| interference | they trip over each other when both arrive at once |
| polysemantic neurons | open one slot and it answers to twelve unrelated things |
| an overcomplete dictionary | forty drawers for five slots |
| the L1 penalty | you get charged for every drawer you open |
| L0 / active features per input | how many drawers it opens to explain one thing |
| the sparsity–fidelity frontier | the tidiest rebuild and the truest answer are different rows |
| no ground truth in real models | you cannot score it, you can only test it |
| feature steering | turn a drawer up and see if the machine does what you predicted |

## 4. Honesty notes

- **The headline is 100%, and the reel refuses to end there.** B06 is the longest
  animated beat in the reel and exists solely to show that the 100% holds at exactly one
  setting, and that 14.5% of the variance goes unexplained at that setting. The verdict
  card's last two lines are the trade, not the win.
- **This is a toy with a known answer, which is the point and also the limit.** We can
  score recovery only because we built the features. B07 says plainly that in a real
  model that column cannot be drawn at all, and describes what researchers do instead.
- **The Golden Gate example in B07 is named without being measured.** It is described as
  something somebody found in a very large machine, with no figure attached, because this
  notebook measured nothing about production models.
- **"All 20 recovered" is of the 20 the toy model actually represents.** At 1% activity
  those happen to be the same number, and the script asserts
  `RECOVERED == REPRESENTED == N_FEAT` so the two can never silently diverge. Features a
  model never represented cannot be recovered, and that is correct behaviour, not a miss.
- **The sweep's λ = 1.0 row recovers 95%, not 0%.** The reel says it "starts switching
  off things it needed" and reports nearly half the variance unexplained — it does not
  claim recovery collapses, because it does not.
- **The shelf diagram in B01 and the drawer diagram in B05 carry no numbers.** They are
  schematics of the squeeze and of an overcomplete dictionary. Every scene with a figure
  (B02, B04, B05's readouts, B06) is parsed.
- **Cosine > 0.9 is the notebook's own recovery threshold**, not one chosen here, and the
  reel phrases it as "pointing almost exactly the right way" rather than implying exact
  identity.

## 5. Why this notebook was worth a reel

Superposition is usually explained as a curiosity about neurons. Reproduced from
scratch, it turns into something better: a demonstration that a model's internal mess is
a *rational response to its data*, and then a demonstration that our main tool for
cleaning that mess up has a dial on it with a real cost. The second half is the part
that usually gets left out of explainers, and it is the habit B09 asks the viewer to
copy — find the dial you turned to get your best number, and say what went down while
that went up.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
