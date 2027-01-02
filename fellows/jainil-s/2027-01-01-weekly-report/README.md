# Weekly report — 26 Dec 2026 – 1 Jan 2027

**Reporting period:** 26 December 2026 – 1 January 2027
**Fellow:** Jainil S. ([@jainil112](https://github.com/jainil112))
**Role:** Data Analytics Engineer
**Individual project:** Brutalist — weekly STEM/AI explainer and progress report
**Group project:** YouTube publishing notification pipeline, with [Akshay C.](../../akshay-c/)
**Project manager:** Tanmay S.

**Written:** 2 January 2027, covering the week just ended.

**Presentation.** No meeting was held this week — the Monday slot inside it
was cancelled and the next scheduled meeting is 4 January, outside this
period. [`slides.html`](./slides.html) is posted with this report because the
deck is required; it was written alongside the report, not presented.

---

## What I did

### 1. Reviews — none

**There were no videos left to review.** The Claude for Education playlist has
no new uploads and the existing ones have already been through in prior weeks.

This is the first week with zero reviews since 18 September. It is a fact
about the queue, not about the week's effort, and I would rather report it
plainly than pad a smaller number.

### 2. Delivered **three** STEM/AI explainers

The most in any week. Reviews had run out and the pipeline is blocked, so
explainers were the only workstream with anything in it.

| Reel | Master | Short | Gate V |
|---|---|---|---|
| [Your Unique Count Is A Guess](../2027-01-01-ai-your-unique-count-is-a-guess/) | [2:54.5](https://drive.google.com/file/d/1kFak51fjxQutwchkKYuRUav7K1z3OuDg/view) | [2:54.5](https://drive.google.com/file/d/1WtGi0ep5Fx1rDwT9lk_4o0rKzwD4p27A/view) | 0 / 0 |
| [Your Split Isn't Fifty-Fifty](../2027-01-01-ai-your-split-isnt-fifty-fifty/) | [2:42.3](https://drive.google.com/file/d/1y-iu_grTWzAK7n99SSAonaVZZDKmU6BV/view) | [2:42.3](https://drive.google.com/file/d/1JbsWUUYUPBTrSGEc4oxn618NDGq0tx52/view) | 0 / 0 |
| [Not Measuring Similarity](../2027-01-01-ai-not-measuring-similarity/) | [2:58.6](https://drive.google.com/file/d/1ShJUrd8hSgIO8EGtnBqvxfNRWUCWiX49/view) | [2:58.6](https://drive.google.com/file/d/1jvIvTEypjMyY76rYaSivc0C4cPnQUR1Z/view) | 0 / 0 |

**a. Your Unique Count Is A Guess.** Warehouses estimate distinct counts above
a few thousand rows. The estimate is under 1% off — but it is the *same* wrong
number every run, so the error never averages out, and a true **+1.00%**
day-over-day move gets reported as a **decline 13.8% of the time**.
[evidence](../2027-01-01-ai-your-unique-count-is-a-guess/distinct_evidence.py) ·
[FACTCHECK](../2027-01-01-ai-your-unique-count-is-a-guess/FACTCHECK.md)

**b. Your Split Isn't Fifty-Fifty.** With no experiment salt, **100.0%** of
users land in the same A/B arm across two experiments. A real **+5%** effect
then measures **+13.37%** — 2.7× the truth — and every health check passes.
[evidence](../2027-01-01-ai-your-split-isnt-fifty-fifty/split_evidence.py) ·
[FACTCHECK](../2027-01-01-ai-your-split-isnt-fifty-fifty/FACTCHECK.md)

**c. Not Measuring Similarity.** Skip the division by vector length and
precision@10 falls from **92.88%** to **35.50%**, the two rankings share
nothing for **64.8%** of queries, and **100%** of the dot product's results
come from the longest tenth of the corpus.
[evidence](../2027-01-01-ai-not-measuring-similarity/similarity_evidence.py) ·
[FACTCHECK](../2027-01-01-ai-not-measuring-similarity/FACTCHECK.md)

All three evidence scripts are numpy only and reproduce their results files
byte-for-byte.

### 3. Delivered one progress report video

*Nothing Left To Review* — 3840×2160 at 2:19.1 and 2160×3840 at 2:19.1, both
clean through Gate V. Not archived as a work folder.

**Renders:** [master 16:9](https://drive.google.com/file/d/1oGqUPtqGUUWAyQXAXTITFUpx59Hc-pE_/view) · [Short 9:16](https://drive.google.com/file/d/1WAYEcHtMIDvWL8fCWL24riiLGhbX68Ch/view)

### 4. Group project — still blocked

**No pipeline work this week.** The Monday slot inside this week was
cancelled; the next scheduled meeting is 4 January.

**This is the sixth consecutive week the adopt-versus-build question has been
open, and no pipeline code has shipped since 20 November.** I am not going to
present that as progress. What I will say is that the week was not idle: it
was three explainers and eight cuts, all clean.

*(Stated by me — no artifact in this repository.)*

**All eight cuts for this week:** [Drive folder](https://drive.google.com/drive/folders/1HsqJTosbeXwfefxgMoto2sIwH5madtUI)

## Where it resisted

- **Four beats were rebuilt after visual QC refused them**, three of those
  because I reasoned about a component's layout from its props instead of
  rendering it. One component turned out to be unusable at its own schema
  minimum.
- **A narration line overstated its own measurement** — "bigger than the
  change" where the spread is the same size as the change — and was caught
  in the prose pass, re-voiced and re-rendered before delivery.
- **One reel's corpus was re-tuned** after a first run produced a baseline too
  weak for the comparison to mean anything. The tuning widened the headline
  gap, so it is disclosed in that reel's FACTCHECK, README and registry row.
- **One reel landed at 2:59.8 against a 3:00 cap** and was trimmed to 2:42.3
  without cutting anything from the argument.

## Next steps

- 4 January: the next scheduled meeting.
- Close out adopt-versus-build.
- The explainer topic list is down to seven and needs refilling.

## Waiting for review / blocked

- **Blocked:** the pipeline, sixth week.
