# FACTCHECK — Two Baselines

Commissioned topic: **"Optimizing media for a particular source using AI"**,
retitled.

One primary source, read by extracting the locally-saved PDF. SOURCES.md holds
the verbatim quotes.

---

## Every on-screen figure

| Figure | Beat | Source | Status |
|---|---|---|---|
| 564 bitstreams per source clip | B03 | §III-C | ✓ verbatim |
| 169,200 encoded video shots | B03 | §III-C | ✓ verbatim |
| 300 videos | B03 | §III-B | ✓ verbatim |
| "vast parameter space encompassing resolution, quality level, codec type" | B03 | §I | ✓ quoted |
| "without performing a costly, exhaustive search encoding" | B04 | abstract | ✓ quoted |
| "eliminating the need for exhaustive encoding" | B04 | §I | ✓ quoted |
| "circumvent computationally intensive brute-force approaches" | B04 | §II | ✓ quoted |
| accuracy 88% / 86% | B05 | §V results passage | ✓ verbatim |
| **+5.99% / +5.58% over the static ladder** | B05, B06, B09 | same passage | ✓ verbatim |
| **−1.77% / −2.54% BD-BR vs EEL** | B06, B09 | same passage | ✓ verbatim |
| "at the cost of a slight ... loss" | B06 | same passage | ✓ quoted |
| live features +4.95% / +5.54% software | B07 | §V | ✓ verbatim |
| live features +4.33% / +4.04% hardware | B07 | §V | ✓ verbatim |

**All paired figures are reported as YPSNR / VMAF**, in that order, which is the
paper's own convention. The narration names VMAF explicitly when quoting the
second number so the metric is never implicit.

**Both headline numbers describe the same model, in the same results passage:**
ExtraTrees Regressor on VoD-HandC features, HEVC software encoding. That is the
reel's thesis — a single method is simultaneously a ~5.6% gain and a ~2.5% loss,
depending on the baseline.

- `SL` (static ladder) = the one-size-fits-all approach it replaces → **gain**.
- `EEL` (exhaustive encoding ladder) = the brute-force optimum it approximates,
  and the paper's ground truth → **loss**.

---

## The central claim, and why it is safe to make

The reel states that the machine learning here optimises **the search**, not the
compression. That rests on three independent verbatim sentences from three
different sections (abstract, §I, §II), all saying the same thing: the purpose
is to avoid exhaustive encoding.

No sentence anywhere in the readable text claims learned prediction achieves
lower bitrate at equal quality *than exhaustive encoding*. The measured
relationship is the opposite — a small loss — which is exactly what B06 shows.

---

## The four limits, all on screen in B08

### 1. Netflix's own posts returned 403, twice

`netflixtechblog.com` refused both the per-title (2015) and shot-based (2018)
posts. Those are the origin of the famous "~20%" and "~28/34/38% at equal VMAF"
figures that circulate everywhere.

**None of those numbers appear in this reel.** Not in narration, not on screen,
not in a citation strip. Everything shown comes from the one paper I could
actually read. Secondary blogs restating Netflix were deliberately not used — a
restatement of an unreachable primary is not a source.

This cost the reel its most quotable figures, and the viewer is told so.

### 2. The paper's PDF would not render as text either

The fetch returned compressed binary. The locally-saved file was extracted with
`pdftotext -layout` and read from there — the same method used for the CFPB
report in the previous explainer.

### 3. One encoder, one model family

The quoted figures are HEVC software encoding with the ExtraTrees Regressor on
VoD-HandC features — the paper's strongest configuration. Other rows are worse;
the live-oriented features in B07 are the clearest example, and they are shown
precisely so the best case is not the only case.

### 4. The dataset is small, by the paper's own note

The paper observes its dataset "is still much smaller than the typical computer
vision datasets with millions of samples." That was read as a summary rather
than verbatim, so it is **paraphrased on screen as a limit, not quoted**.

---

## What the reel deliberately does NOT claim

- **That per-content encoding doesn't work.** B01 says plainly it does, and that
  this part is not controversial and not AI.
- **That ML makes video compress better.** The sources say the opposite about
  its purpose, and the measured comparison against exhaustive encoding is a small
  loss.
- **Any Netflix figure.** See limit 1.
- **A VVC number.** The paper's VVC text and table disagree (2.86%/3.70% versus
  2.685%/3.701%), so no VVC figure is used anywhere.
- **A compute-saving percentage.** The paper gives absolute extraction and
  prediction runtimes but no "X% fewer encodes" or speed-up against exhaustive
  encoding, so the reel quantifies the *problem* (169,200 shots) and not the
  saving.

---

## Scope decision, recorded before anything was built

"Optimizing media for a particular source" is read as the per-title/per-shot
ladder problem, which is where this question has real measurements. The
interesting finding is not that tailoring helps — it plainly does — but that the
AI contribution sits in a different place from where most summaries put it, and
that the same result reads as a win or a compromise depending on which of two
baselines is named.
