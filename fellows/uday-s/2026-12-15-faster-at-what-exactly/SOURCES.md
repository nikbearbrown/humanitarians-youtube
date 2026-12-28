# SOURCES — Faster At What, Exactly?

Commissioned topic: **"enabling faster game development as well as browser
gaming because of efficiency of coding with AI"**, retitled under the standing
permission to make the title professional and correct.

Three randomised controlled trials, all read directly. No vendor page, no blog,
no press release, no literature-review summary.

## Primary

| # | Source | Access | Used for |
|---|---|---|---|
| 1 | **Peng, Kalliamvakou, Cihon, Demirer — "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot"**, arXiv:2302.06590 | HTML v1, full body | B03, B07, B08 |
| 2 | **Paradis et al. (Google) — "How much does AI impact development speed? An enterprise-based randomized controlled trial"**, arXiv:2410.12944 | HTML v1, full body in two passes | B04, B07, B08 |
| 3 | **Becker, Rush, Barnes, Rein (METR) — "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity"**, arXiv:2507.09089 | abstract in full; HTML v1 body **partial** (see B08) | B05, B06, B07, B08 |

### #1 Peng et al. — verbatim

> "The treatment group, with access to the AI pair programmer, completed the
> task 55.8% faster than the control group."

> "the treated group completed the task 55.8% faster (95% confidence interval:
> 21-89%)."

> "Recruited software developers were asked to implement an HTTP server in
> JavaScript as quickly as possible."

> "We recruited 95 professional programmers through Upwork, a freelancing
> platform."

45 treated / 50 control; **35 completed** the task and survey across both
groups, and the Results section notes the figure is "Conditioning on completing
the task". p = 0.0017. The success-rate difference was **not** significant
(95% CI [-0.11, 0.25]).

### #2 Paradis et al. — verbatim

> "Our best estimate of the size of this effect … stands at about 21%, although
> our confidence interval is large."

> "estimate of experimental condition on best-fit Model 2, β1 = −0.24; 95%CI =
> [−0.51,0.03], p=0.086, NS"

> "the estimate is not statistically significant at the p<0.05 level"

> "Our randomized controlled trial with 96 full-time Google software engineers"

The task began from an existing changelist of "ten files and 474 lines of code"
and was designed to take no more than three hours. The authors caution: "we
cannot assume that the effect size obtained in our lab study will necessarily
apply more broadly".

### #3 Becker et al. (METR) — verbatim

> "allowing AI actually increases completion time by 19%"

> "Before starting tasks, developers forecast that allowing AI will reduce
> completion time by 24%."

> "After completing the study, developers estimate that allowing AI reduced
> completion time by 20%."

> "This slowdown also contradicts predictions from experts in economics (39%
> shorter) and ML (38% shorter)."

> "16 developers with moderate AI experience complete 246 tasks in mature
> projects"

> "on average, they have 5 years of experience working on their repository,
> representing 59% of that repository's lifetime."

Randomisation is **per task**: "These issues are then randomized to one or the
other condition via a simulated fair coin flip." Repos average 23,000 stars. The
paper's own precision, which the reel adopts: the quantity reported is the
percentage change in **time**, not in speed — hence "19% more time".

## Deliberately NOT used

- **Any confidence interval for the 19%.** The METR HTML cut off before the
  appendix that defines the interval method, so although an interval exists it
  was not read and **no interval is shown beside that figure**. B08 says so.
- **A percentage conversion of Google's interval.** Their CI is on the
  regression coefficient, not on the percent scale. Converting it would be my
  arithmetic, so the reel shows their coefficient and their words instead.
- **Anything about browser gaming.** The brief's second half is a
  platform-capability question — what browsers can run — and no source on WebGPU,
  WebAssembly or browser graphics availability was gathered. B01 states that the
  reel is not answering it rather than implying an answer.
- **The pooled multi-firm trial figures** (≈4,867 developers, +26%) and the
  various literature reviews. Seen in search results, not read at source,
  therefore absent.
- Any named game, engine, studio or AI product. None tested.

## The step that is mine, not the sources'

**None of the three trials studies game development.** No engine, no asset
pipeline, no console certification. B07's placement of game development at the
mature-codebase end of the gradient is an inference from the trials' own
moderator — how much code already existed — and B08 states on screen that the
inference is mine.
