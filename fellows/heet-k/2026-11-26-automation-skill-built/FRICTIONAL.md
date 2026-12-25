# Frictional log — the automation skill, built and confirmed

## 2026-11-29 — the plan from last week, standing up

> Written 2026-12-03 from the Week 26 report, four days after the week closed.
> Reconstructed rather than captured as it happened.

- **Confirmed:** the skill and the ~7 videos, by the professor
- **Hours:** Week 26 total 21.0 — 10.0 skill, 8.0 videos, 1.0 self-review, 2.0 meeting — [HOURS.md](../HOURS.md)
- **Published to:** [youtube.com/@MedhavyAI/shorts](https://www.youtube.com/@MedhavyAI/shorts)

**What I was working on.** Building the prompt-to-video automation I had only
scoped the week before — input the physics topic details, get a video — and
making ~7 more Quantum Computing & Information videos.

**What I tried, and what I expected.** I expected the build to spill into a
second week, the way the [QC&I skill](../2026-11-05-topic-videos-and-skill/) did
across Weeks 23 and 24. It did not. Ten hours and it was working, and it was
confirmed in the same week it was written. I had spent three hours the previous
week deciding what to build, and I now think that is why — the scoping week was
not a week of doing nothing.

**Where it resisted, and what I did next.**

- **I shipped a skill without first finishing the previous one.** The QC&I skill
  from Weeks 23–24 is still unfinished and goes unmentioned in this week's
  report. In [Week 25](../2026-11-19-catalogue-segregated-and-videos/) I wrote
  that scoping a second skill ahead of the first was a choice I should be able
  to defend and had not defended. I still have not. What I can say now is that
  the second one got built and confirmed in a week, and the first one has been
  open for four — which is an outcome, not an argument.
- **The confirmation arrived in the same week as the work.** Every earlier skill
  in this folder was held for at least a week before being shown. This one was
  built and sent inside the same seven days. That is the lesson from Week 25 —
  that holding produced no feedback and sending produced confirmations — applied
  rather than noted.
- **"Anyone can input the topic" is a claim I have not tested.** The skill is
  built so that someone else can drive it. Nobody else has driven it. The
  professor confirmed the skill; that is confirmation of the thing, not evidence
  that a second person has used it successfully.

**What Claude contributed, and what I accepted, changed or rejected.**

The videos were produced through the Medhavy pipeline and the brutalist
toolkit, as in previous weeks. The design of the skill — what counts as "topic
details", what the input contract is, what the skill does with it — is mine, and
is the part the confirmation is about.

**What I understand now, and what I still do not.**

I understand the difference between a skill that encodes a video and a skill
that encodes a *process*. [`sri-explainer`](../2026-08-24-sri-explainer-skill/)
turned one chapter into one video. The QC&I skill turned one topic into a
repeatable type. This one takes the topic as an argument, which means the
generator no longer knows what it is about in advance. That is the step from
automation-for-me to automation-for-anyone, and it is the first time I have
taken it.

What I do not know is whether it survives contact with someone other than me,
and what becomes of the QC&I skill now that a more general one exists and is
confirmed. The honest reading is that the general one may have made the specific
one redundant, and nobody has said so out loud — including me, until here.
