# FACTCHECK — Faster At What, Exactly?

Commissioned topic: **"enabling faster game development as well as browser
gaming because of efficiency of coding with AI"**, retitled.

Three randomised controlled trials, read directly. SOURCES.md holds the verbatim
quotes.

---

## Every on-screen figure

| Figure | Beat | Source | Status |
|---|---|---|---|
| 55.8% faster | B03, B07 | Peng et al., abstract + intro | ✓ verbatim |
| 95% CI 21–89% | B03 | Peng et al., intro + results | ✓ verbatim |
| 95 recruited via Upwork | B03, B08 | Peng et al. | ✓ verbatim |
| HTTP server in JavaScript | B03, B07 | Peng et al., abstract | ✓ verbatim |
| 35 completed across both groups | B08 | Peng et al., results | ✓ |
| ~21% faster | B04, B07 | Paradis et al., abstract | ✓ verbatim |
| β1 = −0.24, 95% CI [−0.51, 0.03], p = 0.086, NS | B04, B08 | Paradis et al. §VI-C | ✓ verbatim |
| "not statistically significant at the p<0.05 level" | B04 | Paradis et al. §VI-C | ✓ quoted |
| 96 Google engineers | B04 | Paradis et al., abstract | ✓ verbatim |
| 474 lines of code to start | B04, B07 | Paradis et al., task description | ✓ verbatim |
| **+19% completion time** | B05, B06, B07 | METR, abstract | ✓ verbatim |
| 16 developers, 246 tasks, mature projects | B05 | METR, abstract | ✓ verbatim |
| 5 years each, 59% of the repo's lifetime | B05 | METR §2.1 | ✓ verbatim |
| 23,000 stars average | B05 | METR, introduction | ✓ verbatim |
| forecast 24% faster | B06 | METR, abstract | ✓ verbatim |
| believed 20% faster afterwards | B06 | METR, abstract | ✓ verbatim |
| economists 39%, ML experts 38% shorter | B06 | METR, abstract | ✓ verbatim |

**Direction and wording.** METR reports a percentage change in **time**, not in
speed, and says so explicitly. The reel therefore says "19% **more time**" and
never "19% slower-speed", because those are different quantities.

---

## The four limits, all on screen in B08

### 1. A confidence interval I could not read, so did not show

The METR HTML body was readable only to roughly the first 20% — abstract,
introduction, and §2 up to §2.4. The appendix that defines the interval method
was not reachable, and a re-fetch returned the same truncation.

An interval for the 19% exists. **It is not in this reel**, because I could not
read its bounds. Showing the point estimate bare is the honest option; inventing
or importing bounds is not.

Also unread, and therefore unquoted: the paper's explanation of which factors
drove the slowdown, and its §4.1 caveats. Both would have strengthened the reel.

### 2. Google's interval is not on the percentage scale

Their reported CI is on the regression coefficient of a log-time model:
β1 = −0.24, 95% CI [−0.51, 0.03]. Transforming that to a percentage range is my
arithmetic, not theirs. **The reel shows their coefficient and their own
sentence about non-significance, and no converted percentage.**

### 3. The 55.8% is conditional on finishing

Peng et al. recruited 95 and **35 completed** the task and survey across both
groups; the results section states the figure is "Conditioning on completing the
task". The headline is real and the attrition is large, and B08 shows both.

### 4. None of these three trials is a game

No engine, no asset pipeline, no console certification, no performance work on
target hardware. **The reel's placement of game development at the
mature-codebase end of the gradient is an inference, not a finding**, and B08
says on screen that the step is mine.

---

## What the reel deliberately does NOT claim

- **That the trials contradict each other.** B07's argument is the opposite:
  ordered by how much code already existed, they line up. That ordering is the
  reel's synthesis and is presented as such.
- **Anything about browser gaming.** The brief's second half is about what
  browsers can run — WebGPU, WebAssembly, graphics APIs — and **no source on any
  of that was gathered**. B01 separates the two claims and states that this reel
  answers only the first. Implying an answer from coding-speed evidence would be
  the central error available in this topic.
- **That AI coding assistance does not work.** B03 reports the large positive
  result first, in full, with its interval, and B09's excitement line is about
  prototyping specifically.
- **That the slowdown generalises.** METR's own introduction says the results
  "do not imply that current AI systems are not useful in many realistic,
  economically relevant settings." The reel's claim is narrower: in the one
  trial run on mature code the measured sign was negative.
- **Any figure for how much of shipping is typing.** B02 asks the question; no
  source answers it, so the reel asks it and does not quantify it.

---

## Scope decision, recorded before anything was built

The brief asserts a causal chain — AI coding efficiency, therefore faster games,
therefore browser gaming. A reel that accepted the premise would be an
advertisement. Instead B01 splits the two claims, the body measures the first
across three trials, and B09 answers the second by saying which kind of question
it is. That is the honest answer to the brief and the one the sources support.
