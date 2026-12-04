# PEDAGOGY.md — The Matching Game (GATE P)

**Reel:** `hai-the-matching-game` · 16 beats · Bella (`af_bella`) · Humanitarians AI
**Audience:** children / complete beginners.
**Source:** a from-scratch CLIP notebook, 24 cells, NumPy only.

---

## 1. This reel teaches, with the notebook's own failure at its centre

The notebook does the honest thing: it reports zero-shot accuracy **separately** for
combinations the model trained on and combinations held out. That split is the reel's
spine, because it is where the interesting result lives.

## 2. Provenance

Every figure is parsed from the recorded outputs under **6 assertions**, three of which
encode the argument rather than just the values:

```python
assert COLOR_H > 85              # colour survives unseen mixtures
assert SHAPE_H < 60              # shape does not
assert COLOR_H - SHAPE_H > 30    # the gap IS the story
```

Parsed: 12,000 pairs · matching 1% → 54% · similarity 0.60 vs 0.14 ·
shape 91.2% → 50.0% · colour 99.5% → 93.0% · both 90.1% → 48.3% ·
chance 25% / 20% / 5%.

## 3. The spine

A child can follow this chain without any maths:

1. Pictures and sentences, jumbled, no labels anywhere.
2. The game: light up your own sentence, stay dark for everyone else's.
3. Arrows: a picture and its caption learn to point the same way (0.60 vs 0.14).
4. The payoff: ask anything by writing it as words — no retraining.
5. The catch: colour holds at 93%, shape falls to 50%.
6. The reason: it saw red circles and blue squares, never a red square.

B11 states the idea plainly — knowing the parts is not the same as knowing the
combinations — and B12 says why it matters: the failure looks exactly like the success
from outside.

## 4. Palette exception, stated on the record

This reel is **about recognising colour**, so the shape swatches use muted real hues
(`#C25B4E` red, `#6E8F62` green, `#5B7A99` blue, `#7E6A91` purple). Everything else stays
Claude cream and warm ink, and terracotta remains the only UI accent. The same
justification as the SERP link-blue used in an earlier reel: the colour is the subject
matter, not decoration.

## 5. Honesty notes

- The grid in B02 is a 6×6 schematic. The notebook trains on batches; the *mechanism*
  shown (diagonal bright, off-diagonal dark) is exact, the specific cells are not a replay.
- B03 says 1% is "pure luck". With the notebook's batch size that is approximately right;
  it is the notebook's own reported starting figure, not a computed chance level.
- The reel does not mention the modality gap, which the notebook raises but says is not
  visible at this scale. Left out rather than asserted.
- `BOTH_S` / `BOTH_H` (90.1% → 48.3%) are parsed and asserted but not spoken; the reel
  uses the cleaner colour-versus-shape split instead.

## 6. Verdict

```
VERDICT: PENDING — awaiting human sign-off.
```

Generated with `--no-gate`, on the record.
