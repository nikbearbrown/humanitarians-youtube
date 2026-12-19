# Weekly report — 5 Dec – 11 Dec 2026

**Reporting period:** 5 December – 11 December 2026 (week ending 11 Dec 2026)
**Fellow:** Jainil S. ([@jainil112](https://github.com/jainil112))
**Role:** Data Analytics Engineer
**Individual project:** Brutalist — weekly STEM/AI explainer and progress report
**Group project:** YouTube publishing notification pipeline, with [Akshay C.](../../akshay-c/)
**Project manager:** Sanjana R. for the week itself; Tanmay S. from 14 Dec 2026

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

### 2. Delivered one STEM/AI explainer — *Every Step Worked*

Compounding reliability in multi-step pipelines: end-to-end success is the
**product** of per-step success, so the per-step number everyone quotes is
never the number that matters.

| Cut | Resolution | Duration | Gate V |
|---|---|---|---|
| Master 16:9 | 3840×2160 | 2:26.8 | 16 frames, 0 blocker / 0 major |
| Short 9:16 | 2160×3840 | 2:31.3 | 18 frames, 0 blocker / 0 major |

Every figure is computed **twice** — once in closed form, once by Monte Carlo
over 200,000 simulated runs. Worst disagreement across the whole results file:
**0.0048**.

- 99% per step: 5 steps finish 95.1% of the time, 20 steps 81.8%, 50 steps
  60.5%, **100 steps 36.6%**.
- To finish 95% of runs across 20 steps, every step must manage **99.74%** —
  about one failure in 390. Across 100 steps, **99.95%** — about one in 1,950.
- Three retries take 100 steps from 36.6% to effectively 100% **if every
  failure is transient**; to 60.6% when half are permanent; and back to
  **36.6%** when none of them are.

**Evidence:**
[work folder](../2026-12-11-ai-every-step-worked/) ·
[README](../2026-12-11-ai-every-step-worked/README.md) ·
[evidence script](../2026-12-11-ai-every-step-worked/reliability_evidence.py) ·
[FACTCHECK](../2026-12-11-ai-every-step-worked/FACTCHECK.md) ·
[SCRIPT](../2026-12-11-ai-every-step-worked/SCRIPT.md) ·
[Gate V report](../2026-12-11-ai-every-step-worked/qc/gate-v-report.md) ·
[Gate V report, Short](../2026-12-11-ai-every-step-worked/qc/gate-v-report.short.md) ·
[Frictional log](../2026-12-11-ai-every-step-worked/FRICTIONAL.md)

**Renders:** [master 16:9](https://drive.google.com/file/d/1S0X5OIBi54POPJzqUsdd4um9xI6wy3q8/view) · [Short 9:16](https://drive.google.com/file/d/1j6GHm2STwcHo7pTQ58SoABtiU8w63OpX/view)

Re-running `reliability_evidence.py` reproduces `reliability_results.json`
byte-for-byte (seed `20261211`, numpy only).

### 3. Delivered one progress report video — *Adjacent Problems*

The week's progress update, 3840×2160 at 2:07.5 and 2160×3840 at 2:12.0, both
clean through Gate V. Not archived as a work folder — the `work-` track
reports position rather than teaching a method.

**Renders:** [master 16:9](https://drive.google.com/file/d/1tiTkpP-8f3hsRyb64TdMrdXKMQuTVte4/view) · [Short 9:16](https://drive.google.com/file/d/1wKjKPhr7HG5FELAIa27a5x3gLdsVpDfE/view)

### 4. Group project — evaluated an upstream data source

No pipeline code was written this week, and this report does not present the
week as build work.

Two people are building a **video quality-check pipeline that runs before a
video is uploaded to YouTube**. Our pipeline starts the moment it is uploaded.
The two efforts touch at exactly one point — the upload — and everything they
learn about a video happens immediately before the event that triggers ours.

This week Akshay and I **reviewed that team's data and their techniques** to
work out whether to use their data as our input or build our own collection.

**That question is open, and this is the third consecutive week it has been
open.** I am stating that rather than presenting the evaluation as a decision.
No pipeline code has shipped since 20 Nov 2026; two of the three weeks since
were spent choosing what to build. My position is that we are ready to
automate and are choosing the input first, which I think is the right order.

*(Stated by me — the collaboration and the review produced no artifact in this
repository. Nothing about the other team's data contents, their identity, or
any judgement of their work is reported here, because none of that was mine to
report.)*

### 5. Fixed two toolkit bugs found during the build

Both in the Brutalist toolkit's `shorts.py`, both found because the 9:16
compile was refused:

- **The silent endcard was never waived through visual QC.** A waiver for it
  had been added to the QC gate weeks earlier, but nothing ever set the flag
  on the beat, so every Short was refused. The workaround — deleting the beat
  — also makes the compile pass, so the endcard had been silently *absent*
  from delivered Shorts rather than present. Fixed at the generator.
- **The endcard was drawn at 1080×1920 and upscaled into a 4K Short.** The
  compiler warned about this on every Short and nothing ever acted on the
  warning. Every length is now a fraction of the canvas.

*(Stated by me — the toolkit is not in this repository.)*

**All four cuts for this week:** [Drive folder](https://drive.google.com/drive/folders/14P71_H49rk2MI6ApHTgayCHL_lLCHXiw)

## Where it resisted

- **I rejected the first three explainer topics offered to me** as not
  understandable enough. All three named a statistical fallacy in the title;
  the replacements name the problem instead. The rule that came out of it:
  the title states the symptom the viewer has already met, the body supplies
  the name. Recorded in the
  [Frictional log](../2026-12-11-ai-every-step-worked/FRICTIONAL.md).
- **A rounding that flattered the argument was caught before recording.** The
  first draft said "one in 400" and "one in 2,000" where the exact figures are
  390 and 1,950 — a 2.5% overstatement in a video whose whole argument is that
  the demand is harsher than you think. Both now say "about", with the exact
  figures in the README and FACTCHECK.
- **The progress video's first audio pass came in at 2:00.6** against a 2:00
  floor. Six-tenths of a second is not margin, so two beats were extended with
  real content rather than shipped on a coin-flip.
- **The whole explainer rests on failures being independent across steps**,
  which real pipelines are not. That assumption is stated on its own rather
  than buried, and the video does not model correlated failures.

## Next steps

- Decide adopt-versus-build on the upstream data source. This is the blocker.
- Publish the 20 Nov, 27 Nov, 4 Dec and 11 Dec video pairs.
- Confirm scope with Tanmay S. as the new project manager.

## Waiting for review / blocked

- **Blocked:** the adopt-versus-build decision on the other team's data.
- **Waiting:** nothing from my project manager at the time of writing.
