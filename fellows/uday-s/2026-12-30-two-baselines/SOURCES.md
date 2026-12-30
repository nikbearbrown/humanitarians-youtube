# SOURCES — Two Baselines

Commissioned topic: **"Optimizing media for a particular source using AI"**,
retitled under the standing permission to make the title professional and
correct.

Read as: tailoring the encoding ladder to the specific content being encoded —
the per-title / per-shot problem — and what machine learning contributes to it.

## Primary — and the only source any figure comes from

| # | Source | Access | Used for |
|---|---|---|---|
| 1 | **"Convex Hull Prediction Methods for Bitrate Ladder Construction: Design, Evaluation, and Comparison", arXiv:2310.15163v4** | the PDF fetch returned unreadable binary; the locally-saved file was **extracted with `pdftotext -layout`** and read as text | B03–B08 |

### Exactly what it states — verbatim

**What learned prediction is for** (three separate statements):

> "Several techniques have been proposed to predict content-based ladders
> without performing a costly, exhaustive search encoding." — abstract

> "These techniques aim to predict per-scene or per-shot convex hulls,
> eliminating the need for exhaustive encoding." — §I

> "To circumvent computationally intensive brute-force approaches for finding
> optimal content-aware bitrate ladders" — §II

And why the search is expensive:

> "remains computationally expensive due to the vast parameter space
> encompassing resolution, quality level, codec type, and more." — §I

**The scale of the ground truth:**

> "This process generated 564 bitstreams per source content, totaling 169,200
> encoded video shots." — §III-C

Dataset: "300 videos", of which "120 uncompressed video sequences" including
Netflix Chimera, and "The remaining 180 sequences were thoughtfully selected
from the YouTube-UGC dataset" (§III-B).

**The headline result** (ExtraTrees Regressor, VoD-HandC features, software
encoding, reported as YPSNR / VMAF):

> "the ExtraTrees Regressor model achieves an average accuracy of 88%/86% in
> predicting cross-over bitrates, resulting in a gain of 5.99%/5.58% over the
> static approach at the cost of a slight BD-BR loss of 1.77%/2.54% compared to
> the EEL method using software encoding"

`SL` is the static one-size-fits-all ladder; `EEL` is the exhaustive encoding
ladder, which the paper also uses as ground truth.

**The lighter, live-oriented features:**

> "resulting in an average BD-BR gain of 4.95%/5.54% with software encoding and
> 4.33%/4.04% with hardware encoding"

## Could NOT be read — and what that removed

**Netflix's own technology-blog posts**, both returned **HTTP 403**:

- `netflixtechblog.com/per-title-encode-optimization-7e99442b62a2`
- `netflixtechblog.com/optimized-shot-based-encodes-now-streaming-4b9464204830`

These are the source of the widely-quoted "~20% for per-title" and "~28/34/38%
for per-shot at equal VMAF" figures. **None of those numbers appear anywhere in
this reel**, and B08 says so on screen. Every figure shown comes from source #1
instead.

Secondary blogs restating those Netflix figures (Fora Soft, Mux, Streaming
Learning Center) were seen in search results and **not used**: a secondary
restatement of an unreachable primary is not a source.

## Recorded as partially-read

Sections IV–VI of the paper were initially available only as a model-written
summary, which flagged an internal mismatch between a VVC figure in the text
(2.86%/3.70%) and in the table (2.685%/3.701%). **No VVC figure is used.** The
HEVC software-encoding figures quoted above were subsequently read verbatim from
the local extraction, which is why they are on screen and the VVC ones are not.

## Not used

No vendor, product or service is named as a recommendation, and no claim is made
about any specific streaming platform's current practice.
