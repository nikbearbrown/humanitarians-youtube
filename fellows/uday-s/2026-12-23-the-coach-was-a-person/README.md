# The Coach Was A Person

**Fellow:** Uday Sonawane
**Date:** 2026-12-23
**Format:** `ai-explainer` spine (Brutalist)
**Runtime:** ~4:06 (245.55s measured) · 10 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Topic:** AI · personal finance
**Deliverable (local):** `SpendingAI_UdaySonawane_12_23_2026.mp4`

## The title is the finding

Commissioned as *"Managing spending with help of AI"*, retitled under the
standing permission to make a title professional and correct.

The brief assumes AI is the instrument. The instrument with randomised,
dollar-level evidence behind it is **a human coach** — and the AI-specific
literature currently amounts to a registered design with no results. Dressing
the coaching numbers in AI language would be misattributing somebody else's
finding, so the video separates the two instead.

## What this video is about

B01 splits "managing spending" into three different things — information, a
tool, and coaching — because the evidence is about only the third.

**The framework (B02) — three questions for any intervention claim:**

1. Who or what delivered it?
2. Behaviour, or dollars?
3. Are there results for the thing being sold?

B03 reports what a randomised evaluation measured at two coaching programmes:
32% more savings deposits, **+$1,187** in savings balance, **−$633** of
past-due debt in collections, **+21** credit-score points, and at the second
programme **−$10,644** of total debt — set against an average client income of
$22,110, which is the context that makes those numbers large.

**B04 is the hero**, and it is a definition rather than a figure. The report
describes coaching as asking questions, co-developing a plan, *"holding clients
accountable to their financial plans"* over time, and **not** promoting
specific financial products. That is a relationship, not a feature — which is
exactly what makes the substitution question hard.

## The beat about a paper that is not cited

B05 is the decision not to use the one paper that matches the commissioned
topic exactly: *"Effects of AI Personalized Financial Coaching on Savings and
Debt Outcomes in United States Households"* (2026).

**No figure from it appears anywhere in this video**, for two independent
reasons. It reports no results — its abstract describes a three-arm RCT design
and an analysis plan, with no sample size and no effect sizes. And the venue
could not be established as sound: no publisher named, no ISSN or indexing
shown, an author-paid charge, and adult-content and gambling spam injected into
the footer of every page that loaded.

Either reason alone would be enough. The beat shows the assessment rather than
silently omitting the paper, because "I found the study you are thinking of, and
here is why it is not evidence" is more useful than leaving a gap.

## What the video cannot do, on screen

B06 carries four limits. The one that matters most is a **403**.

*"Can a mobile-app-based behavioral intervention teach financial skills to
youth?"* is reported to have found no significant change in shopping
strategies, budgeting habits or savings behaviour. The publisher refused the
request, so it was not read — and therefore **not cited in either direction**.

The consequence is stated plainly in the video: it contains evidence for human
coaching and none for apps, and **that asymmetry reflects what could be
reached, not a finding that apps do not work.**

B06 also names the two things easy to lose in a summary — that the credit for
these figures belongs to the Urban Institute evaluation CFPB is reporting, and
that the effects are intention-to-treat, measured on clients randomly assigned
to be *offered* coaching.

## Sourcing

One primary source, and every figure comes from it. Full ledger in
[`SOURCES.md`](./SOURCES.md).

- Consumer Financial Protection Bureau, *Financial coaching: A strategy to
  improve financial well-being* (October 2016), reporting the randomised
  evaluation by Theodos et al. (2015), Urban Institute.

The fetch returned PDF binary rather than text, so the file was extracted
locally with `pdftotext -layout` and read as text. Every quote comes from that
extraction, not from search-result snippets.

No vendor, product, bank or app is named, tested or rated, and nothing here is
financial advice.

## No charts, deliberately

There is **no bar set anywhere in this episode.** The figures are
heterogeneous — a percentage of deposits, a dollar balance, a dollar debt
change, a credit-score delta — and come from two different programmes. Drawing
them on a shared scale would imply a comparison that does not exist, so they
are labelled figure rows, each keeping its own unit.

Same judgement as the previous explainer, where three trial results were shown
as an ordered card gradient rather than on one axis.

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan (source of truth) |
| `README.md` | This file |
| `SOURCES.md` | The primary source, verbatim quotes, and what was excluded and why |
| `FACTCHECK.md` | Claim-level verdicts, every on-screen figure |
| `CHECKS-REPORT.md` | PROOF gate, with the teaching arc |
| `SHOTLIST.md` | Per-beat shot plan |
| `PROMPTS.md` | Reproducible prompts used to build the video |
| `scenes.py` | Authored Manim scenes |
| `layout_audit.md` / `.json` | Frame-level layout audit |

Not tracked here (gitignored, local only): `clips/`, `media/`, `manim/`,
`pantry/`, `_qc/`, `mp3/`, `qc-sheet.png`, and the masters.

**No `BUILD-LOG.md` in this package**, as with the other recent videos.

## Toolkit (rebuild)

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install
./setup
```

Audio-first, Kokoro-only, no API keys. Full prompt path is in `PROMPTS.md`.

## Publishing

Not authorized by this package. The master stays local until a human decides to
share or upload.
