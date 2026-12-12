# Friction log — Sprint 13 STEM topic

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Topic:** AI overthinking — when should a reasoning model stop?
**Commit:** [`5ceae8c`](https://github.com/nikbearbrown/mycroft/commit/5ceae8c18c3ebe8723bb6d9adf5bf86c9d80db49)
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)

---

## 1. A vivid example dropped because the fetch was a summary, not the text

The overthinking paper has a qualitative walkthrough of a model talking itself in circles — a count of reflections on a specific AIME24 question, an answer drifting to one value, a final sum landing somewhere else. It is the single most watchable thing in either paper.

It came back as a model-generated summary of a page section that did not load verbatim. So it is out.

**Why I held the line.** The underlying finding — reflection introduces errors into already-correct answers — is confirmed in text that did load, and the topic keeps it. The specific numbers are not. Using them would have meant stating invented specifics as fact in a video whose entire argument is that a model's extra confident-sounding output is where the errors come from. The irony would have been the least of the problem.

**Cost of the decision.** The "why it happens" section is now an assertion with a mechanism and no scene. It is the weakest part of the topic and it is weak on purpose.

## 2. The counterintuitive result is the one that sounds like a mistake

The headline is that cutting reasoning short made accuracy go *up*. Every instinct a viewer has says that is a trade-off being described badly — fewer tokens, so surely slightly worse answers, and the speaker is glossing over it.

Stating it once does not land. The version that works states the two numbers, then names the thing the viewer is about to assume and refuses it: this is not a trade, both numbers improved. Then it explains why that is possible — because the extra reasoning was overturning correct answers, so removing it removes a source of error rather than a source of quality.

**What I would carry forward.** When a real result contradicts the audience's default model, the explanation has to spend a beat on *why the default is wrong*, not just assert the result harder.

## 3. A tension with this project's own method, which I decided not to paper over

Mycroft's answer to runaway output is a per-task ceiling — Sprint 13 set `max_tokens_override` to 1,024 for `contradiction_report`, from three measured runs. This topic's conclusion is that a fixed token budget is the wrong instrument, and names "token-conditional control" as the baseline both adaptive methods beat.

Those are not actually the same claim, and the report says so rather than quietly dropping one of them:

- A ceiling exists so truncation is **detectable**. Raise every tier's budget and you stop being able to see it at all — that is Sprint 13's own finding.
- An adaptive stop signal exists so a model stops when it is **finished**. That is a different question, and a budget answers it badly.

**Why it is logged here anyway.** I nearly wrote the topic as "and this is why Mycroft's budget approach is right," which would have been a comfortable, wrong conclusion. The honest version is that the project has no instrument for the second question, and nothing in the repo measures reasoning length against answer quality.

## 4. Two papers, two vocabularies, one explanation

One paper reasons in stages and a named completion point; the other in early-exit decisions and trial-answer confidence. They describe compatible mechanisms in non-overlapping language, and the aggregate numbers (eleven models, 19.1–80.1%) come from the second while the stage model and the AIME figures come from the first.

Keeping the attribution straight while presenting it as one idea took more passes than the content warranted. The resolution was to let the first paper own the *diagnosis* and the second own the *scale*, and never blend a figure from one into a sentence about the other.

## 5. Named baselines left on the floor

The DEER paper compares against token-conditional control, chain-of-draft, no-thinking, and a method that stops when three consecutive trial answers agree. All four are interesting and none are in the topic — the runtime does not hold them.

**Open.** That last one — agreement between consecutive trial answers — is the closest thing in either paper to a cheap self-consistency check, and it is the obvious part two.

---

## Carried from the sprint itself

The sprint's own friction is logged separately in [the weekly progress friction log](../11202026mycroft-serve-real-request/FRICTIONAL.md): a budget override that reached the plan and not the call, a correct answer rejected twice against the wrong contract, and a token ceiling set from three samples that proved wrong one sprint later.
