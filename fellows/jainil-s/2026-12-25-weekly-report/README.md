# Weekly report — 19 Dec – 25 Dec 2026

**Reporting period:** 19 December – 25 December 2026 (week ending 25 Dec 2026)
**Fellow:** Jainil S. ([@jainil112](https://github.com/jainil112))
**Role:** Data Analytics Engineer
**Individual project:** Brutalist — weekly STEM/AI explainer and progress report
**Group project:** YouTube publishing notification pipeline, with [Akshay C.](../../akshay-c/)
**Project manager:** Tanmay S.

**Written:** 25 December 2026, in the week it covers. Not a backfill.

**Presentation.** I did not present this week — no meeting was held.
[`slides.html`](./slides.html) is posted with this report because the deck is
required, and it was written alongside the report rather than shown to anyone.
My next meeting with my project manager is Monday.

---

## What I did

### 1. Reviewed 10 videos

Ten videos from the Claude for Education playlist, as every week. Logged in
the review sheet. *(Stated by me — the sheet is not in this repository.)*

### 2. Delivered **two** STEM/AI explainers, not one

The pipeline is blocked, so I put the week into a second explainer rather
than into waiting. That is the reason there are two, and I would rather say
that than present it as extra output.

**a. *It Only Happens At Scale*** — detection by sampling. A rare defect does
not start at scale; it was always there at the same rate and the test was
never big enough to meet it.

| Cut | Resolution | Duration | Gate V |
|---|---|---|---|
| Master 16:9 | 3840×2160 | 2:46.6 | 16 frames, 0 blocker / 0 major |
| Short 9:16 | 2160×3840 | 2:46.6 | 16 frames, 0 blocker / 0 major |

The headline: after 1,000 clean test rows you have ruled out nothing worse
than **1 in 334**, which permits about **1,196 failures a week** at 400,000
rows. Every figure closed form and confirmed by a 200,000-run simulation,
worst disagreement 0.0006.

[work folder](../2026-12-25-ai-only-happens-at-scale/) ·
[evidence](../2026-12-25-ai-only-happens-at-scale/rare_event_evidence.py) ·
[FACTCHECK](../2026-12-25-ai-only-happens-at-scale/FACTCHECK.md) ·
[Gate V](../2026-12-25-ai-only-happens-at-scale/qc/gate-v-report.md) ·
[Frictional](../2026-12-25-ai-only-happens-at-scale/FRICTIONAL.md)

**Renders:** [master 16:9](https://drive.google.com/file/d/1WL0R7zyRzCrAIyqKLb90-yQQJh_qyD25/view) · [Short 9:16](https://drive.google.com/file/d/11dTALeyHLUsTlK8okDYqAUmMyRPWjLIo/view)

**b. *Five Queries, Five Numbers*** — five correct queries over one frozen
table returning five different totals.

| Cut | Resolution | Duration | Gate V |
|---|---|---|---|
| Master 16:9 | 3840×2160 | 2:45.5 | 16 frames, 0 blocker / 0 major |
| Short 9:16 | 2160×3840 | 2:45.5 | 16 frames, 0 blocker / 0 major |

**91,065 to 173,091 — a 90% spread.** The finding I did not plan: the
timezone decision, the one every team argues about, is worth **37 orders out
of 99,516**. What a row *means* — order, or line on an order — is worth
**+74%**, and nobody raises it.

[work folder](../2026-12-25-ai-five-queries-five-numbers/) ·
[evidence](../2026-12-25-ai-five-queries-five-numbers/query_spread_evidence.py) ·
[FACTCHECK](../2026-12-25-ai-five-queries-five-numbers/FACTCHECK.md) ·
[Gate V](../2026-12-25-ai-five-queries-five-numbers/qc/gate-v-report.md) ·
[Frictional](../2026-12-25-ai-five-queries-five-numbers/FRICTIONAL.md)

**Renders:** [master 16:9](https://drive.google.com/file/d/1UIBOhcEEL02ndbXKoV6e7fNa8Zv3x76S/view) · [Short 9:16](https://drive.google.com/file/d/1WJNVo2BH2mQdWZ1ykXg6JPezPDtyWuG8/view)

### 3. Delivered one progress report video — *Blocked, With A Meeting Booked*

3840×2160 at 2:02.9 and 2160×3840 at 2:02.9, both clean through Gate V. Not
archived as a work folder.

**Renders:** [master 16:9](https://drive.google.com/file/d/15a6-nHW53O0uFHXAffYpOenrXMQdtVIp/view) · [Short 9:16](https://drive.google.com/file/d/16yajepuSPkp3WgwXFEcl495iwJUetcGl/view)

### 4. Group project — blocked, with a meeting on Monday

**No pipeline work this week.** The work is blocked.

My project manager has said to contact the other team. I am meeting him on
**Monday** to decide how we proceed, and he may have something to share from
a conversation with that team — may, because that has not happened yet
either. None of that is a decision; it is a plan to make one.

**This is the fifth consecutive week the adopt-versus-build question has been
open, and no pipeline code has shipped since 20 November.** I am not going to
present that as progress. What I will say is that blocked is not idle: this
week was ten reviews and six cuts, all clean through visual checks.

*(Stated by me — no artifact in this repository. Nothing about the other
team's data, identity or work quality is reported.)*

### 5. Toolkit fixes found during the builds

Three, all in shared components, all backward-compatible:

- A bar component could only print one decimal place, so order counts
  rendered as `99516.0` beside a chart printing `99516`.
- The same component's portrait twin needed the same fix — a master that
  renders and a Short that does not, caught before any portrait frame was
  spent.
- A rail component's accent note was positioned without wrapping, so a long
  note on the last stage ran off the frame and refused the compile.

*(Stated by me — the toolkit is not in this repository.)*

**All six cuts for this week:** [Drive folder](https://drive.google.com/drive/folders/1uNO8RREQahHpa8V-wMVHaFkIhmkKGVQf)

## Where it resisted

- **A planned result came back as a null and I kept it.** The timezone lever
  moves the answer by 0.04%. Clustering the orders near month-end boundaries
  would have broken the cancellation and produced a tidier beat. I did not do
  it, because constructing data to produce a result is the thing these reels
  argue against.
- **One claim in that reel is reasoning, not measurement**, and it says so on
  screen: a month-end volume spike would break the cancellation, and I did
  not test that case.
- **I offered a duplicate topic last week and the check that should have
  caught it ran too late.** From this week, candidate topics are checked
  against all shipped registry rows before they are offered, not after being
  asked. Two candidates were withdrawn this week by that check.

## Next steps

- Monday: meet my project manager and decide how to proceed.
- Make contact with the other team, as advised.
- Close out adopt-versus-build.

## Waiting for review / blocked

- **Blocked:** the pipeline. Meeting booked for Monday.
- **Waiting:** my first check-in with my project manager.
