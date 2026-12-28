# PEDAGOGY — One File, Four Services

**Reel** `weekly_updates/2026-12-18-one-file-four-services/` · **slug** `claude-sai-one-file-four-services`
**Subject** Amazon S3, AWS Lambda, Amazon SQS, AWS Step Functions, from three AWS Blog posts · **week of** 2026-12-18
**Host** Sai, in his own name · **Voice** Kokoro `am_onyx` · **Length** ~1:43 ("a short video")
**Chassis** Remotion + five plates of the AWS Blog's own figures, no Manim, no equations, nothing paid

## The ONE idea

**Four AWS services each do one job: S3 stores the file, Lambda runs code when it arrives, SQS holds
the work until it can be done, and Step Functions runs the steps in order. Together they turn one
upload into finished work.**

Sai's brief (2026-12-18): "a short video simply explaining aws s3, sqs, lambda and step function. use
images from aws blog, do not use equations." Title and ONE idea are proposed here; he can overrule.

## Act structure

| Beat | Act | Pattern | Why |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | One upload, work happens with nobody pressing a button: what does each service do? |
| B01 | AMAZON S3 | plate · strip + 2 notes | Bucket + objects; the event is a note about the file (bucket, key, size), not the file. |
| B02 | AWS LAMBDA | plate · hero | Code that runs on an event; write it for one file, Lambda runs copies side by side. |
| B03 | AMAZON SQS | plate · stack2 | Without a queue events pile up; with SQS they wait and the function takes them at its pace. |
| B04 | AWS STEP FUNCTIONS | plate · tall | A real workflow: function, choice, wait-and-check loop, success or fail. |
| B05 | ALL FOUR TOGETHER | plate · tall | The Big Data post's pipeline: S3 → Lambda check → SQS → scheduled Step Functions → load. |
| B06 | OUR LAPTOP RUN | `ExecutedData` (4 rows) | Our port of B05 under moto: 5 in, 1 rejected, 4 queued, 4 in the workflow. |
| B07 | VERDICT | `ClaudeVerdictArtifact` | One line per service. |
| B08 | HANDOFF | `ClaudeComposerAsk` | Map a job you do by hand onto the four services. |
| B09 | OUTRO | `LogoOutro` | `@HumanitariansAI`. |

## Deliberate deviations

- **No `TypesetMath` beat** (guide §3/§8 MATH + EVIDENCE): Sai said "do not use equations". The reel has no
  mathematical notation, so MATH-TYPESETTING.md has nothing to govern. Recorded in `metadata.math_note`.
- **Five figure plates in a row** (ILLUSTRATE LAW, "no two consecutive body beats share a pattern"): the brief
  is the AWS Blog's images, one service per plate. Each plate shows a different figure in a different layout
  (strip + notes, hero, stack2, tall, tall); `build_beats.py` checks that no two adjacent beats show the same figure.
- **Order** S3 → Lambda → SQS → Step Functions (Sai listed SQS second): see SOURCES, honesty log.

## ILLUSTRATE LAW check

Claude UI at B00, B08 and the verdict only. Body: `plate ×5 → ExecutedData`. The AWS mark
(`icons/logos/aws/aws-01`) sits on every plate's kicker line; the figures carry the services' own icons.

## 9:16

All Remotion patterns have `*916` siblings; the five plates have re-composed portrait plates in `pantry/`.
Portrait-only edits: B04's `qc.contrast_regions` (portrait boxes, `fix_vertical.py`; run it after every
`shorts.py --vertical`). Known: the wide figures (B01, B03, B04, B05) are width-limited in portrait, so they
sit smaller with cream above and below; B04's state labels are small there and the narration carries them.

**Vertical status (2026-12-18): built, not exported.** `vertical/` is rendered and the slate compiled (its 20
GATE V BLOCKERs are the slate's own timecode burn-in, guide §9 #13). `./art final --height 3840` exits 2 on
GATE T §8.1 (72 px floor at 2160×3840): B06 `ExecutedData916` 36 px, B09 `LogoOutro916` 29 px, both stock
portrait components. Same block as the 12-04 and 12-11 verticals; waiting on Sai's call.

## Evidence and honesty

- **What we ran:** `evidence/pipeline.py`, a laptop-sized port of the Big Data post's chain against moto 5.2.7
  (boto3 1.45.3, Python 3.11.5). Five CSV files go into `received/`; S3's real event notifications feed a
  verify function that checks the header and moves each file to `accepted/` or `rejected/`; `accepted/`
  notifies the SQS queue; a Step Functions state machine (run by moto's interpreter) reads the queue, checks
  there is something to load, and builds a manifest.
- **Result** (`pipeline.out`, deterministic): 5 uploaded, 1 rejected (`orders-03.csv`, wrong columns), 4
  messages queued, execution SUCCEEDED through `Read queue → Any files? → Build manifest`, manifest of 4.
- **Limits, said on screen as "moto standing in for AWS":** the verify function is local Python (not Lambda),
  the workflow reads SQS directly (the post uses a Lambda), there is no schedule and no Redshift.
- **Figures** © Amazon Web Services; used credited on Sai's instruction. Credit on every plate and in DESCRIPTION.md.
- Not covered (for length): costs and pricing, SNS/EventBridge in their own right, FIFO queues, dead-letter queues.

## Review checklist

- [ ] Credit line legible on every plate
- [ ] B04's state labels readable at 1080p
- [ ] "moto standing in for AWS" visible on B06
- [ ] Title "One File, Four Services" OK with Sai

## Narration (spoken, with measured timings)

<!-- NARRATION:BEGIN (generated by fill_narration.py) -->

### B00 · ASK — `ClaudeComposerAsk` · 9.1s measured (29 words)

> Upload one file, and a lot can happen with nobody pressing a button. This is
> Sai. Four AWS services do most of that work. What does each one do?

### B01 · AMAZON S3 — `image plate · strip` · 11.8s measured (37 words)

> Amazon S3 stores files. You put a file, called an object, into a bucket. When
> one arrives, S3 can send an event: a short note naming the bucket, the file
> and its size, not the file itself.

### B02 · AWS LAMBDA — `image plate · hero` · 11.2s measured (35 words)

> That note can start AWS Lambda, which runs your code when something happens.
> You write the steps for one file. When many arrive, Lambda runs more copies at
> once, with no server to keep running.

### B03 · AMAZON SQS — `image plate · stack2` · 11.2s measured (37 words)

> But when many files land at once, events can pile up, and some fail. Amazon
> SQS adds a queue in between. Each event waits there as a message, and the
> function takes work at its own pace.

### B04 · AWS STEP FUNCTIONS — `image plate · tall` · 11.8s measured (33 words)

> For a job with several steps, AWS Step Functions runs a workflow. This one
> calls a function, branches when there's nothing to load, waits and checks
> again, and ends in success or failure.

### B05 · ALL FOUR TOGETHER — `image plate · tall` · 14.1s measured (42 words)

> Here are all four in one AWS example. A file lands in S3, and a Lambda
> function checks it. Good files send a message to SQS. Every five minutes, Step
> Functions starts a workflow that collects those messages and loads the data.

### B06 · OUR LAPTOP RUN — `ExecutedData` · 12.7s measured (41 words)

> We ran a small copy of this chain on a laptop, with a free tool called moto
> standing in for AWS. Five files went in. The check rejected one. Four messages
> waited in the queue, and the workflow listed all four.

### B07 · VERDICT — `ClaudeVerdictArtifact` · 10.7s measured (31 words)

> So: S3 keeps the files, Lambda runs the code, SQS holds the work, and Step
> Functions runs the steps in order. One job each, and together, one upload
> becomes finished work.

### B08 · HANDOFF — `ClaudeComposerAsk` · 8.1s measured (26 words)

> Your turn. Describe a task you repeat every time a file arrives, and ask an
> assistant which part is storage, code, a queue, or a workflow.

### B09 · OUTRO — `LogoOutro` · 2.8s measured (5 words)

> One file, four services. Sai.

**Total: 316 words** → 103.4s measured (1:43). Audio remains the master clock.

<!-- NARRATION:END -->

---

VERDICT: __________ — reviewer: ___ date: ___
