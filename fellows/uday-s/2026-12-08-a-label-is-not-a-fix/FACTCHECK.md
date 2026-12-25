# FACTCHECK — A Label Is Not A Fix

Commissioned topic: **"having AI as Oncall to instantly address the issues and
bugs customers face"**, retitled.

Two primary sources, both Microsoft, both read directly. SOURCES.md carries the
verbatim quotes.

---

## Every on-screen figure

| Figure | Beat | Source | Status |
|---|---|---|---|
| 0.766 | B03 | RCACopilot §5.3 | ✓ verbatim — **labelled Micro-F1 on screen**, not "accuracy" |
| root-cause **category** prediction | B03 | §5.3, §4.2 | ✓ the task, stated explicitly |
| 653 incidents, one service, one year | B03 | §5.1 | ✓ verbatim (Microsoft's Transport service) |
| 75/25 train-test split | B03 | §5.1 | ✓ verbatim |
| label presented to engineers for review | B03, B08 | §4 | ✓ verbatim |
| **163 of 653 — 24.96% — a new root-cause category** | B04 | §3 | ✓ verbatim |
| 107,000 incidents, 2020-01-01 → 2021-09-30 | B05 | Roy §5.1 | ✓ verbatim |
| 97 hand-labelled predictions | B05, B07 | Roy §6.1 | ✓ |
| 39% (CoT, RB k=10), 35% (ReAct) | B05 | Roy §6.1 | ✓ verbatim |
| 40% / 12% / 4% hallucination | B06 | Roy §6.1 | ✓ verbatim |
| "highest precision … cost of lower overall accuracy" | B06 | Roy §6.1 | ✓ quoted |
| 66% of ReAct's errors are lack of information | B06 | Roy §6.1 | ✓ verbatim |
| diagnostic collection in use 4+ years | B08 | RCACopilot abstract | ✓ verbatim |

---

## The four limits, all on screen in B07

### 1. The same paper calls 0.766 two different things

RCACopilot's **abstract**: *"RCACopilot achieves RCA accuracy up to 0.766."*
Its **§5.3**: *"a micro F1-score of 0.766."*

For single-label multi-class classification Micro-F1 is mathematically equal to
plain accuracy, so the two are not in conflict — but "RCA accuracy" reads, to
anyone skimming, as *accuracy at doing RCA*, which is not what was measured.
**The reel puts "Micro-F1" on screen and says the task is category prediction.**

### 2. No category count, so no guessing baseline

The paper never states how many root-cause categories the classifier chooses
among. Without that, no random/majority baseline can be computed, so the reel
makes **no claim** about what guessing would score. The reported ML baselines
(FastText 0.076, XGBoost 0.022, GPT-4 Prompt 0.026, GPT-4 Embed 0.257) are in
SOURCES.md but are not the same thing as a chance baseline.

### 3. Roy et al. describes its own dataset two ways

The HTML **abstract** says the incidents were *"collected at a large IT
corporation."* **§7 and §8** of the same paper say Microsoft. Same paper, two
descriptions. The reel says Microsoft and shows the discrepancy.

### 4. n = 97, and the automatic metrics cannot measure what matters

The 39% rests on **97 hand-labelled examples**. The authors are explicit that
their automatic metrics could not do this job (§5.6): they *"are not able to
accurately measure factual accuracy or conclusively establish semantic
equivalence."* The hand-labelling is the honest part of the paper and also its
smallest sample. B07 shows both halves.

---

## What the reel deliberately does NOT claim

- **That either system fixes anything.** Neither paper claims it. RCACopilot
  outputs a category label for human review; Roy et al. outputs a predicted root
  cause. The title is the thesis.
- **That AI on-call does not work.** B08's excitement line is specific and
  sincere: the *diagnostic collection* module has been deployed at Microsoft for
  over four years, and assembling the evidence a human needs is real value.
- **That 39% is bad in absolute terms.** Naming a specific free-text root cause
  from an incident report is extremely hard; the reel reports the number and its
  sample size and lets it stand.
- **That abstention is a defect.** B06 frames ReAct's "insufficient evidence"
  behaviour as the *reason* its hallucination rate is low, and the authors' own
  sentence about lower overall accuracy is quoted rather than paraphrased. An
  agent that declines to guess is the one you would rather have on call.
- **Anything about a specific vendor, product, SLA, or customer outcome.** None
  tested.
- **Anything about response time.** No timing figure from either paper appears;
  the preprint reporting "90 minutes to under 5" was not verifiable and is
  excluded entirely.

---

## Scope decision, recorded before anything was built

The brief asked about AI on-call *instantly addressing* customer issues. B01
splits on-call into six jobs and shows that "address" means diagnose **and**
mitigate, while the published evidence measures diagnosis alone. That reframing
is the honest answer to the brief, and every figure after it is scoped to
diagnosis.
