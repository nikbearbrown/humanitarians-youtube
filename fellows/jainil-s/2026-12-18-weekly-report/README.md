# Weekly report — 12 Dec – 18 Dec 2026

**Reporting period:** 12 December – 18 December 2026 (week ending 18 Dec 2026)
**Fellow:** Jainil S. ([@jainil112](https://github.com/jainil112))
**Role:** Data Analytics Engineer
**Individual project:** Brutalist — weekly STEM/AI explainer and progress report
**Group project:** YouTube publishing notification pipeline, with [Akshay C.](../../akshay-c/)
**Project manager:** Tanmay S.

**Written:** 18 December 2026, in the week it covers. Not a backfill.

**Presentation.** I did not present this week — no meeting was held, so
nothing was presented. [`slides.html`](./slides.html) is posted with this
report because the deck is required from this week onward; it was written
alongside the report rather than shown to anyone.

---

## What I did

### 1. Reviewed 10 videos

Ten videos from the Claude for Education playlist, as every week. Logged in
the review sheet. *(Stated by me — the sheet is not in this repository.)*

### 2. Delivered one STEM/AI explainer — *Your Model Can't Beat Your Labels*

Wrong labels cap what your evaluation can report, and training to convergence
drags the model down to meet that cap after it already knew better.

| Cut | Resolution | Duration | Gate V |
|---|---|---|---|
| Master 16:9 | 3840×2160 | 2:45.5 | 16 frames, 0 blocker / 0 major |
| Short 9:16 | 2160×3840 | 2:50.0 | 18 frames, 0 blocker / 0 major |

- **The ceiling, measured rather than assumed.** Scoring the generating rule
  itself against corrupted test labels: 5% wrong caps a perfect model at 95%,
  20% caps it at 80%. Measured and closed form agree to **0.0014**.
- **Trained to convergence, the model lands at its label quality** — 76.28%
  clean accuracy at 20% noise, against an 80% ceiling.
- **The finding the reel exists for.** At 20% noise, 815 wrong labels in
  4,000, the model reaches **93.84%** clean accuracy by step 100 — fourteen
  points above the 80% its own test set could ever report. It then fits 98.4%
  of the wrong labels and falls to 76.28%, giving up **17.7 points**.

**Evidence:**
[work folder](../2026-12-18-ai-cant-beat-your-labels/) ·
[README](../2026-12-18-ai-cant-beat-your-labels/README.md) ·
[evidence script](../2026-12-18-ai-cant-beat-your-labels/label_noise_evidence.py) ·
[FACTCHECK](../2026-12-18-ai-cant-beat-your-labels/FACTCHECK.md) ·
[SCRIPT](../2026-12-18-ai-cant-beat-your-labels/SCRIPT.md) ·
[Gate V](../2026-12-18-ai-cant-beat-your-labels/qc/gate-v-report.md) ·
[Gate V, Short](../2026-12-18-ai-cant-beat-your-labels/qc/gate-v-report.short.md) ·
[Frictional log](../2026-12-18-ai-cant-beat-your-labels/FRICTIONAL.md)

**Renders:** [master 16:9](https://drive.google.com/file/d/1xGZoHVMuCtarm4p1Vtsvw7cJD6trXXvc/view) · [Short 9:16](https://drive.google.com/file/d/1ulEIM8bors2E4z2VGRo5jTWNChpitaAm/view)

### 3. Delivered one progress report video — *Not Convinced Yet*

3840×2160 at 2:41.3 and 2160×3840 at 2:45.8, both clean through Gate V. Not
archived as a work folder.

**Renders:** [master 16:9](https://drive.google.com/file/d/1CFgsVuiVqnN5mIytsnTPy-p-3DUDhK7C/view) · [Short 9:16](https://drive.google.com/file/d/1wnP05dqnJ2yDVlBYk-WKShyPUOAmP00x/view)

### 4. Brought this reporting folder up to date

Not project work, and this report does not present it as any. The reports for
the weeks ending 4 Dec and 11 Dec were written, labelled as backfills and
posted directly to `main`; the open pull request was closed; and this
folder's README was fixed to carry a separately labelled individual project, a
separately labelled group project and an explicit project manager.

The work had been happening. The record of it had not.

### 5. Group project — a provisional read, still undecided

No major pipeline work this week. Some small changes to my own copy for
convenience, which I would not call progress.

Akshay and I went through what the other team currently produces and arrived
at a view: **it looks like a poor fit for what our pipeline needs.** That is
about fit, not about the quality of their work — it was built for a different
question.

We are not acting on it yet. They have mentioned a **new log system** that we
have not seen, and committing before we have would mean committing twice.
**This is the fourth consecutive week the adopt-versus-build question has been
open**, and I would rather report that plainly than present an evaluation as a
decision.

*(Stated by me — the review produced no artifact in this repository. Nothing
about the other team's data contents, their identity, or the new log system
beyond its existence is reported here.)*

### 6. Two toolkit fixes, both found by accident

- **Beat-sheet props were being written from memory rather than read from the
  component schema.** Three keys were wrong. One crashed; the other two
  rendered *perfectly*, because the schema validator strips unknown keys and
  falls back to defaults — so two 4K masters compiled and passed visual QC
  with roughly a third of the writing in those beats simply absent.
- **A composer beat's channel handle defaulted to another channel's.** Both
  masters carried the wrong handle in a perfectly legible line of type, past
  every gate.

Wrote a preflight that validates every beat's props against the component
schema before a render is spent, and that errors when a handle prop is left at
its default. *(Stated by me — the toolkit is not in this repository.)*

**All four cuts for this week:** [Drive folder](https://drive.google.com/drive/folders/16YZ25nzUzGvFHPOSDsBKhusk97krD7cl)

## Where it resisted

- **Both failures above were silent successes**, which is the part worth
  recording. A crash gets fixed the same day. A plausible artifact that
  passes every automated check gets delivered. Both were caught only because
  I opened the contact sheet to diagnose an unrelated problem.
- **A rounding was corrected before recording.** The narration said
  "seventeen and a half points" where the caption said 17.7, and said the
  model "lands at roughly its label quality" where the gap at 30% noise is
  5.5 points.
- **One component was run at an item count it had never shipped at.** The row
  geometry was computed from the component's source before authoring rather
  than discovered at QC. It fit, with about nine percent of the frame spare.

## Next steps

- Meet the other team and see the new log system.
- Confirm scope with Tanmay S. as project manager.
- Close out adopt-versus-build.
- Publish the 20 Nov through 18 Dec video pairs.

## Waiting for review / blocked

- **Blocked:** adopt-versus-build, pending sight of the new log system.
- **Waiting:** first check-in with my new project manager.
