# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 13 of 15 — STEM topic
**Topic:** AI overthinking — when should a reasoning model stop?

| | |
|---|---|
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1YCCzTDUYAD7oMaKjbV11Um6pLdbNCrm5?usp=sharing) |
| Video | 16:9, 11 beats — ~3:10 by script estimate; the audio pass sets the real length |
| Series | *Infra with Simblex* — inference mechanics |
| Commit | [`5ceae8c`](https://github.com/nikbearbrown/mycroft/commit/5ceae8c18c3ebe8723bb6d9adf5bf86c9d80db49) |
| Weekly progress | [REPORT.md](../11202026mycroft-serve-real-request/REPORT.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

**Sources.** Both papers were fetched and read directly for this topic, not recalled.

- *Stop Spinning Wheels: Mitigating LLM Overthinking* — [arXiv:2508.17627](https://arxiv.org/html/2508.17627v1)
- *Dynamic Early Exit in Reasoning Models* (DEER) — [arXiv:2504.15895](https://arxiv.org/pdf/2504.15895)

---

## The one idea

A reasoning model's accuracy rises as it generates more chain-of-thought — up to a point the first paper names the **Reasoning Completion Point**. Past that point, extra reasoning does not merely cost more tokens for no gain. It can make the answer *worse*: the model reaches a correct answer, keeps reflecting out of habit, and talks itself out of it.

The fix is not a shorter fixed budget. It is watching the model's own signals for the moment it has already decided, and stopping there.

## Where the stopping point sits

The first paper splits a reasoning trace into three stages:

| Stage | What is happening |
|---|---|
| Insufficient exploration | The model has not reasoned enough to answer well yet |
| Compensatory reasoning | More thinking is genuinely still helping |
| Reasoning convergence | The answer is already set — the Reasoning Completion Point |

Overthinking is what happens in the third stage. Everything generated there is, at best, paid for and unused.

## The evidence

One model, one hard benchmark — Qwen3-32B on AIME24:

| | Tokens | Accuracy |
|---|---|---|
| Full reasoning | 12,197 | 72.44% |
| Stopped at the Reasoning Completion Point | 8,592 | 73.37% |

Thirty percent fewer tokens, and accuracy went **up**. That is the part worth sitting with: this is not the expected "same accuracy, cheaper" trade. Both numbers improved at once.

## Why it happens

The researchers went back and located where the errors actually appeared on hard benchmark questions. The initial reasoning was rarely the problem. The model reached a correct answer, then kept reflecting, and the mistake was introduced *during that extra reflection* — overturning an answer that was already right.

So overthinking is not a story about new errors creeping in. It is a story about correct answers being lost.

There is a harsher version of the same failure, where the reflection never converges on anything at all: repetitive reflection looped without landing on an answer on roughly 1.11% of AIME24 questions and 6.67% of AIME25 — the harder set. Harder problems, more loops.

## Two ways to know when to stop

Two different teams found two different signals, and both work without retraining the model.

| Watch the exit token's rank | Watch the trial answer's confidence |
|---|---|
| Check how highly the model itself ranks the "done thinking" token at each step | At natural pause points, prompt for a trial answer |
| A top-5 rank is a strong signal it believes it is finished | Score that answer by the model's own token confidence |
| Training-free — it only reads probabilities the model already produces | Above threshold, stop; below it, keep reasoning |

Both read signals the model was emitting anyway. Neither requires a second model or a labelled answer key.

## The payoff, aggregated

Across eleven models, the direction holds every time:

- chain-of-thought length down **19.1% to 80.1%**
- accuracy up **0.3 to 5.0 points**
- one pilot found that about **75%** of problems already had a correct answer at some earlier exit point

## What it does not say

The stopping point moves with the model and with the problem. There is no single fixed token count that fits all of them — which is exactly why both methods are adaptive signals rather than budgets.

That is the line this topic ends on, because it is the one that generalises: the useful instrument is a signal the system is already producing, not a number chosen in advance.

## Why this topic, this sprint

Sprint 13 spent its week on a budget that was set too low and a truncation nobody could see. This topic is the same question asked from the other end: what does it cost when a model is allowed to generate *more* than it needed? The project's own instinct — cap the output, measure against the cap — is the right one for detecting truncation and the wrong one for knowing when a model is finished thinking. Those are two different problems, and conflating them is easy.
