# PROMPTS — Five Papers, One Lesson

No slot in this reel is open: every beat is rendered by the pipeline (Manim or Remotion), so there
are no pantry or image-generation prompts to fill. This file records the prompts that were actually
used or shown.

## B00 — the ask shown in the Claude composer (on screen)

```
claude "read the results.json of my five AI-in-finance videos and pull one number from each"
```
Its answer lines on screen are fields of `code/results.json` (written by `code/series_summary.py`),
not model output.

## B10 — the hesitant writer (on screen)

Typed line: "Five papers taught five lessons." — "five lessons" is deleted and replaced by "one lesson".

## B80 — Your turn (on screen and read aloud)

```
Here is one result from my model: [paste it]. Check it four ways. Was it scored on data the
model never trained on? How many versions did I try first? What does each kind of mistake cost,
and what happens on a bad day? Can I name the reasons behind one decision? Mark each pass or
fail, then tell me the one fix to make first.
```
What it produces: a pass/fail line for each of the four habits from B50 (held-out data, trials
counted, cost and risk, explanation) and one concrete first fix for your own result. It is a
checklist to start from, not a verdict on your model.

## Build brief (the request this film was made from, paraphrased)

Weekly progress video for Boopesh M., week of Dec 6–12, 2026 (finished on 12 Dec 2026, New York time, 13 Dec in UTC; formerly described as the day after
the week ended): a short literature review of the
five AI-in-finance explainers (Oct 24 – Nov 22). What each paper argued; one number each from our
own seed-locked runs, read from each folder's results.json by a new script; the shared lesson;
what comes next (this week's paper, DeMiguel, Garlappi & Uppal 2009, named but none of its
numbers shown). Keep each paper's read status from its FACTCHECK.md. Boopesh's part: his fellows
folder was merged on 2026-11-24 (PR #446), nothing else about Nov 22 – Dec 5. 16:9 2:00–2:40 and a
native 9:16 Short 0:40–0:60, both under 3 minutes; keep it simple.
