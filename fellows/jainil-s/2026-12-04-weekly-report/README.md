# Weekly report — 28 Nov – 4 Dec 2026

**Reporting period:** 28 November – 4 December 2026 (week ending 4 Dec 2026)
**Fellow:** Jainil S. ([@jainil112](https://github.com/jainil112))
**Role:** Data Analytics Engineer
**Individual project:** Brutalist — weekly STEM/AI explainer and progress report
**Group project:** YouTube publishing notification pipeline, with [Akshay C.](../../akshay-c/)
**Project manager:** Sanjana R.

**Written:** 18 December 2026. **This report is a backfill** — the work was
done and delivered in the week it covers, but this report file was written
afterwards. The work folder and its `FRICTIONAL.md` were written at the time
and are the contemporaneous record.

**Presentation.** I met my team this week and presented the pipeline work live
as a walkthrough. I did not present from slides. The deck in this folder
([`slides.html`](./slides.html)) was written on 18 Dec 2026 to meet the
`slides.html` requirement and was **not** the artifact shown at the meeting.

---

## What I did

### 1. Reviewed 10 videos

Ten videos from the Claude for Education playlist, as every week. Logged in
the review sheet. *(Stated by me — the sheet is not in this repository.)*

### 2. Delivered one STEM/AI explainer — *Ten Dimensions In A Thousand*

The curse of dimensionality in vector search: distance concentration follows
the **intrinsic** dimension of the data, not the number of columns it is
stored in — so the famous result is true for random data and misleading for
real embeddings.

| Cut | Resolution | Duration | Gate V |
|---|---|---|---|
| Master 16:9 | 3840×2160 | 2:20.2 | 16 frames, 0 blocker / 0 major |
| Short 9:16 | 2160×3840 | 2:20.2 | 14 frames, 0 blocker / 0 major |

Measured on 2,000 seeded points, numpy only — distances, the random-subspace
embedding and the two-NN estimator all written by hand:

- Uniform random data: the nearest point is **1.1%** as far as the farthest at
  2 columns, **88.7%** at 1,000. The famous result, confirmed.
- At a **fixed 512 columns**, varying only the data's intrinsic dimension:
  **45.3%** at 10 real dimensions, **83.2%** at 512. Same storage, same index,
  same query — completely different search.
- A two-NN estimator recovers the intrinsic dimension from the vectors alone,
  with no labels: **9.8** when the truth is 10.

**Evidence:**
[work folder](../2026-12-04-ai-ten-dimensions-in-a-thousand/) ·
[README](../2026-12-04-ai-ten-dimensions-in-a-thousand/README.md) ·
[evidence script](../2026-12-04-ai-ten-dimensions-in-a-thousand/dimension_evidence.py) ·
[FACTCHECK](../2026-12-04-ai-ten-dimensions-in-a-thousand/FACTCHECK.md) ·
[SCRIPT](../2026-12-04-ai-ten-dimensions-in-a-thousand/SCRIPT.md) ·
[Gate V report](../2026-12-04-ai-ten-dimensions-in-a-thousand/qc/gate-v-report.md) ·
[Gate V report, Short](../2026-12-04-ai-ten-dimensions-in-a-thousand/qc/gate-v-report.short.md) ·
[Frictional log](../2026-12-04-ai-ten-dimensions-in-a-thousand/FRICTIONAL.md)

**Renders:** [master 16:9](https://drive.google.com/file/d/1ks2xiDbP_qRFz-UxRz6zI0K7thaBlT-4/view) · [Short 9:16](https://drive.google.com/file/d/1J6dhO02DFfLBWH3bdawqEvEjAoG1ULta/view)

### 3. Delivered one progress report video — *Before We Automate It*

The week's progress update, 3840×2160 at 2:03.5 and 2160×3840 at 2:03.5, both
clean through Gate V. Not archived as a work folder.

**Renders:** [master 16:9](https://drive.google.com/file/d/13U6U5fobO4DTqzSkJbkVowUH8QcYIFDx/view) · [Short 9:16](https://drive.google.com/file/d/1rXFBF0hegiYppZQW_nTGOz8ibzWQ2sf9/view)

### 4. Group project — two meetings, and a rethink

No pipeline code was written this week. What happened was alignment and
discovery, and this report says so rather than dressing it as build work.

- **Meeting 1**, with my project manager and Akshay: the completion of phase 1
  and the current state of the pipeline. Phase 1 was reported done, and still
  triggered by hand, on 20 Nov 2026 — unchanged since.
- **Meeting 2**, with the team that runs the checks a video passes before it
  is published to YouTube: whether their data could drive the notifications
  instead of the manual trigger.

**Outcome: nothing was decided.** Because that upstream data exists, Akshay
and I will consider an approach simpler than phase 1's rather than continuing
to trigger by hand. That is future tense, and this report keeps it that way.

*(Stated by me — the meetings produced no artifact in this repository. Nothing
about the other team's data contents or identity is reported here.)*

**All four cuts for this week:** [Drive folder](https://drive.google.com/drive/folders/1TYjDg8O_8AdzYgBAd0VHg4i3pzNpNAbi)

## Where it resisted

- **Two candidate beats for the explainer were built, measured and thrown
  away.** A query-perturbation stability test came back non-monotonic
  (92% / 97% / 86%) and int8 quantisation barely moved recall (99.1% → 98.3%).
  I wanted one of them to work; neither did, so the video claims no practical
  cost it could not measure. Both are recorded in FACTCHECK rather than
  quietly dropped.
- **The chart could not be drawn with the literature's metric.** The standard
  contrast ratio spans 136 down to 0.13 across this sweep and will not fit a
  linear axis. I switched to `nearest / farthest` — the same measurement,
  bounded 0 to 1 — and both the README and FACTCHECK state what was swapped
  and why. A metric changed for legibility is fine; a metric changed for
  magnitude is not, and the distinction is only visible if you say which you
  did.
- **The estimator is worse than I wanted, in both directions**, drifting low
  above ~25 dimensions and inflating below ~5. Showing only the range where it
  looks excellent would have been true-by-selection. The chart that shipped
  includes where it degrades.

## Next steps

- Decide how, or whether, to use the upstream team's data.
- Publish the 20 Nov, 27 Nov and 4 Dec video pairs.

## Waiting for review / blocked

- **Blocked:** nothing decided on the pipeline's input source.
