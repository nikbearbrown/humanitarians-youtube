# Jainil S.

**Agreement end date (per Fellows roster):** January 31, 2027

**Role:** Data Analytics Engineer  
**GitHub:** [@jainil112](https://github.com/jainil112)  
**Individual project:** [Brutalist](#individual-project--brutalist) — one STEM/AI explainer and one progress report every week, as a 4K master and a 9:16 Short  
**Group project:** [YouTube publishing notification pipeline](#group-project--youtube-publishing-notification-pipeline) — with [Akshay C.](../akshay-c/)  
**Project manager:** Tanmay S. *(from 14 Dec 2026, per the handoff of 12 Dec; no fellows folder in this repo yet. Sanjana R. through 11 Dec 2026.)*

- **Channel:** [@HumanitariansAI](https://www.youtube.com/@HumanitariansAI)
- **Drive (renders):** [all weeks](https://drive.google.com/drive/folders/1TE1Tsb9a2cinvKQfFg5C7Pj_7idTJWQr) — the mp4s are not in this repository, per the GitHub-for-source / Drive-for-renders rule.
- **Kokoro voice:** `am_onyx` ("Onyx") — declared as `voice_kokoro` in every beat sheet here.
- **Reporting period covered here:** 18 Sep 2026 – 1 Jan 2027

## Weekly reports

Dated weekly reports. Each says what I personally did that week, links the
evidence, and points to the Frictional log of the work it covers.

| Week ending | Report | Deck | Status |
|---|---|---|---|
| [1 Jan 2027](./2027-01-01-weekly-report/) | [report](./2027-01-01-weekly-report/README.md) | [slides](./2027-01-01-weekly-report/slides.html) | Posted in-week |
| [25 Dec 2026](./2026-12-25-weekly-report/) | [report](./2026-12-25-weekly-report/README.md) | [slides](./2026-12-25-weekly-report/slides.html) | Posted in-week |
| [18 Dec 2026](./2026-12-18-weekly-report/) | [report](./2026-12-18-weekly-report/README.md) | [slides](./2026-12-18-weekly-report/slides.html) | Posted in-week |
| [11 Dec 2026](./2026-12-11-weekly-report/) | [report](./2026-12-11-weekly-report/README.md) | [slides](./2026-12-11-weekly-report/slides.html) | **Backfilled** — posted 18 Dec 2026 |
| [4 Dec 2026](./2026-12-04-weekly-report/) | [report](./2026-12-04-weekly-report/README.md) | [slides](./2026-12-04-weekly-report/slides.html) | **Backfilled** — posted 18 Dec 2026 |

**Weeks before 4 Dec 2026 have no separate report file.** Each of those weeks
is documented by its dated work folder below and that folder's
`FRICTIONAL.md`, written at the time. I did not write standalone weekly
reports before this; I am not back-writing narratives for weeks I did not
report, because a reconstruction made now is not the dated record the
requirement asks for. The work folders and their logs *are* contemporaneous
and stand as the evidence for those weeks.

## Individual project — Brutalist

One STEM/AI explainer and one progress report every week, each delivered as a
16:9 master at 3840×2160 and a 9:16 Short at 2160×3840. The explainers are
archived here; the progress reports are internal to the pipeline work and are
not archived as work folders.

Every explainer ships its own measurement rather than a citation — a seeded
script in the folder regenerates every number on screen.

## Group project — YouTube publishing notification pipeline

Joint work with [Akshay C.](../akshay-c/): notifying fellows when their video
is published to YouTube. Phase 1 was completed and proven end to end on
20 Nov 2026 and is still triggered by hand. Since then the work has been
choosing the automation's input source rather than writing more of it — see
the weekly reports above.

## Work folders

Each piece of work gets its own dated, lowercase-kebab subfolder —
`YYYY-MM-DD-short-slug/` — holding its `beat_sheet.json`, README, sources and
build assets.

| Folder | Track | Thesis |
|---|---|---|
| [`2026-09-18-ai-accuracy-is-lying-to-you`](2026-09-18-ai-accuracy-is-lying-to-you) | educational (STEM / AI) | A 95%-accurate model on a rare event can be worthless — accuracy rewards the majority answer |
| [`2026-09-18-dae-the-numbers-arent-final-yet`](2026-09-18-dae-the-numbers-arent-final-yet) | independent research (data analytics engineering) | A metric is a draft that keeps being revised; comparing a fresh number to a settled one measures the settling, not performance |
| [`2026-09-25-ai-why-it-cant-count-letters`](2026-09-25-ai-why-it-cant-count-letters) | educational (STEM / AI) | It cannot count the letters in a word because it never receives letters — text is split into tokens first |
| [`2026-09-25-dae-your-test-set-saw-the-future`](2026-09-25-dae-your-test-set-saw-the-future) | independent research (ML evaluation) | A random split on time-ordered data trains on the future and tests on the past — silently |
| [`2026-10-02-ai-lost-in-the-middle`](2026-10-02-ai-lost-in-the-middle) | educational (STEM / AI) | Where a fact sits in a long context changes how reliably it is used — the middle is the weakest position |
| [`2026-10-02-dae-your-feature-importance-is-lying`](2026-10-02-dae-your-feature-importance-is-lying) | independent research (ML interpretability) | Importance measures what a model would miss, not what matters — duplicate a signal and you hide it |
| [`2026-10-09-ai-only-half-the-curve`](2026-10-09-ai-only-half-the-curve) | educational (STEM / AI) | The overfitting curve you were taught is the left half — past the interpolation threshold, test error spikes and then falls below the classical best |
| [`2026-10-16-ai-the-tails-go-first`](2026-10-16-ai-the-tails-go-first) | educational (STEM / AI) | Train a model on its own output and the average stays fine while the rare cases vanish — permanently |
| [`2026-10-16-ai-same-prompt-different-answer`](2026-10-16-ai-same-prompt-different-answer) | educational (STEM / AI) | The model draws rather than picks; temperature reshapes the distribution, and even temperature 0 is only as stable as the arithmetic |
| [`2026-10-23-ai-it-was-still-learning`](2026-10-23-ai-it-was-still-learning) | educational (STEM / AI) | A network can memorise its training set thousands of steps before it learns the rule — and every held-out signal says failure in between |
| [`2026-10-30-ai-both-sides-passed`](2026-10-30-ai-both-sides-passed) | educational (STEM / AI) | A record can be valid leaving one service and valid entering the next, and still mean something different at each end |
| [`2026-11-06-ai-significant-on-tuesday`](2026-11-06-ai-significant-on-tuesday) | educational (STEM / AI) | Checking an A/B test until it reads significant turns a 5% error rate into 25% — and every test stopped early overstates the effect by construction |
| [`2026-11-13-ai-every-group-the-other-way`](2026-11-13-ai-every-group-the-other-way) | educational (STEM / AI) | A total and every group inside it can point in opposite directions, and every one of those numbers is correct |
| [`2026-11-20-ai-it-tested-clean`](2026-11-20-ai-it-tested-clean) | educational (STEM / AI) | A model can be correct, untouched and converged, and still collapse in production because one feature is computed differently at serving than at training |
| [`2026-11-27-ai-confidently-out-of-date`](2026-11-27-ai-confidently-out-of-date) | educational (STEM / AI) | A stale retrieval index does not fail loudly — a word whose meaning moved returns confident results from the wrong neighbourhood at a similarity score that barely drops |
| [`2026-12-04-ai-ten-dimensions-in-a-thousand`](2026-12-04-ai-ten-dimensions-in-a-thousand) | educational (STEM / AI) | Distance concentration follows the intrinsic dimension of the data, not the number of columns it is stored in — so the famous curse is true for random data and misleading for real embeddings |
| [`2026-12-11-ai-every-step-worked`](2026-12-11-ai-every-step-worked) | educational (STEM / AI) | End-to-end success is the product of per-step success, so a hundred steps that each work 99% of the time give a pipeline that works 37% of the time — and retries help only in proportion to how many failures are transient |
| [`2026-12-18-ai-cant-beat-your-labels`](2026-12-18-ai-cant-beat-your-labels) | educational (STEM / AI) | Wrong labels cap what your evaluation can report, and training to convergence drags the model down to meet that cap — after it already reached fourteen points above it |
| [`2026-12-25-ai-only-happens-at-scale`](2026-12-25-ai-only-happens-at-scale) | educational (STEM / AI) | A rare defect does not start at scale; the test was never big enough to meet it, and a clean run on 1,000 rows is compatible with about 1,200 failures a week |
| [`2026-12-25-ai-five-queries-five-numbers`](2026-12-25-ai-five-queries-five-numbers) | educational (STEM / AI) | Five correct queries over one frozen table return five different totals, and the decision teams argue about is worth 0.04% while the one nobody raises is worth 74% |
| [`2027-01-01-ai-your-unique-count-is-a-guess`](2027-01-01-ai-your-unique-count-is-a-guess) | educational (STEM / AI) | Warehouses estimate distinct counts, the error is the same every run so it never averages out, and a true +1% day-over-day move reads as a decline 13.8% of the time |
| [`2027-01-01-ai-your-split-isnt-fifty-fifty`](2027-01-01-ai-your-split-isnt-fifty-fifty) | educational (STEM / AI) | An unsalted hash puts every user in the same A/B arm forever, inflating a real +5% effect to +13.37% while every health check passes |
| [`2027-01-01-ai-not-measuring-similarity`](2027-01-01-ai-not-measuring-similarity) | educational (STEM / AI) | Drop the division by vector length and your search ranks by document length, with 100% of results drawn from the longest tenth of the corpus |

**Video files are not in this repo.** They are delivered separately. Everything
here is the record of how they were built and why each claim in them holds.

Each work subfolder contains:

- `beat_sheet.json` — the master cut (16:9). Source of truth: narration,
  scenes, props and measured durations.
- `beat_sheet.short.json` — the derived 9:16 cut.
- `README.md` — what the video argues, its beats, and how to reproduce it.
- `SCRIPT.md` — narration as delivered.
- `FACTCHECK.md` · `SOURCES.md` — every claim with its verdict and source,
  including what was deliberately cut as unsourceable.
- `SHOTLIST.md` · `PROMPTS.md` — the typed work order.
- `STATUS.md` · `ToDo.md` — build ledger.
- `qc/` — GATE V reports plus frame evidence from the finished files.

Shared documents are stored **once** per piece of work rather than duplicated
per cut. Only the beat sheet and the QC artifacts differ between a master and
its Short.

### Conventions

- Every factual claim traces to a row in `FACTCHECK.md`. A claim that cannot be
  sourced is cut, not softened into something vaguer.
- A Short is a derived cut, never a centre-crop — beats are re-laid-out through
  dedicated portrait compositions.
- Audio is generated first and its measured durations are the master clock;
  visuals conform to the audio, never the reverse.

## Frictional log

Every work subfolder here carries its own `FRICTIONAL.md` — a dated record of the process
behind that specific piece of work, kept beside the evidence it describes: what was tried
and expected, where it resisted and what was done next, what Claude or another person
contributed and what was accepted, changed or rejected, and what is now understood or
still open. Append as you go; never rewrite an earlier entry. It is not graded and not a
performance review. See <https://www.humanitarians.ai/fellows> for what an entry contains.
