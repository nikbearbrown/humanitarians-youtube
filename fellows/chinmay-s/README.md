# Chinmay S.

**Agreement end date (per Fellows roster):** February 20, 2027

**Role:** Developer
**Project:** Brutalist explainers — technical teardowns and kid-friendly cuts of
from-scratch ML notebooks, built with Claude on a free-only local toolkit (Kokoro TTS,
Remotion, Manim; no API keys).
**GitHub:** [@Chinmay1220](https://github.com/Chinmay1220)

## What's in this folder

18 video projects, each in a dated `YYYY-MM-DD-short-slug/` subfolder holding its
`beat_sheet.json`, README, gate paperwork, build sources and `FRICTIONAL.md`.

Master MP4s are **not** committed — this repository keeps large distribution media out of
Git. The beat sheet is the source of truth and each reel rebuilds from it.

| Date | Project | Runtime | Beats |
|---|---|---:|---:|
| 2026-08-10 | [The Jobs Nobody Could Find](2026-08-10-jobs-nobody-could-find/) | 6:08 | 26 |
| 2026-08-11 | [Indexed or Invisible](2026-08-11-indexed-or-invisible/) | 10:52 | 42 |
| 2026-08-11 | [Shipped, Then Blocked](2026-08-11-shipped-then-blocked/) | 2:58 | 14 |
| 2026-09-09 | [The Test That Couldn't Fail](2026-09-09-the-test-that-couldnt-fail/) | 5:48 | 26 |
| 2026-09-09 | [Your Eval Is Lying to You](2026-09-09-your-eval-is-lying/) | 5:57 | 26 |
| 2026-09-21 | [The Variable That Vanished](2026-09-21-the-variable-that-vanished/) | 5:31 | 26 |
| 2026-09-25 | [The Test Where Everybody Got Zero](2026-09-25-everybody-got-zero/) | 4:01 | 22 |
| 2026-10-12 | [Finishing Your Sentences](2026-10-12-finishing-your-sentences/) | 4:17 | 21 |
| 2026-10-12 | [Static Into Pictures](2026-10-12-static-into-pictures/) | 4:16 | 23 |
| 2026-10-19 | [Teaching a Machine to Be Nice](2026-10-19-teaching-a-machine-to-be-nice/) | 5:05 | 22 |
| 2026-10-26 | [Practising In Its Sleep](2026-10-26-practising-in-its-sleep/) | 4:55 | 18 |
| 2026-11-03 | [The Matching Game](2026-11-03-the-matching-game/) | 4:09 | 16 |
| 2026-11-11 | [The Forger and the Detective](2026-11-11-the-forger-and-the-detective/) | 4:15 | 16 |
| 2026-11-21 | [The Sticker](2026-11-21-the-sticker/) | 5:17 | 17 |
| 2026-11-28 | [The Team of Specialists](2026-11-28-the-team-of-specialists/) | 4:33 | 16 |
| 2026-12-04 | [Making It Small](2026-12-04-making-it-small/) | 5:16 | 17 |
| 2026-12-07 | [Finding the Right Page](2026-12-07-finding-the-right-page/) | 6:16 | 19 |
| 2026-12-08 | [Guessing What Comes Next](2026-12-08-guessing-what-comes-next/) | 5:32 | 17 |

Two strands run through these. The **teardowns** check a notebook's own claims by
re-running its code — three of them found real defects, and the figures on screen are
recomputed at build time under assertions rather than transcribed. The **kid-friendly
cuts** carry the same findings in plain words and cartoon metaphor, with no technical
content softened into being wrong.

The five reels added in November and December 2026 — CLIP, GANs, LoRA,
Mixture-of-Experts and model compression — share a deliberate habit: each is built
around the place where its notebook's result contradicts the technique's own marketing.
LoRA forgot *more* than full fine-tuning did. The Mixture-of-Experts model does not beat
the dense one, only costs less. CLIP holds colour at 93% and drops shape to a coin flip.
Those are the beats the reels lead with, and each is pinned by an assertion in the build
script so the argument fails loudly if the data stops supporting it.

The two December reels keep that habit on retrieval and decoding. **Finding the Right
Page** opens on a retrieval setup that scores 0% — chunking a product catalogue one
sentence at a time strips the product name off every chunk, so nothing can be found at
all — then shows the keyword searcher and the meaning searcher failing in opposite
places, and ends on the measured result that a better searcher alone still lets the model
invent a price for a product that does not exist; only the careful prompt takes that to
zero. **Guessing What Comes Next** gives the guessing job to a deliberately terrible
draft model and asserts that the finished text is byte-identical either way — the point
being that speculative decoding buys speed without spending any accuracy, which is the
one claim worth proving rather than asserting.

## Frictional log

Every work subfolder here carries its own `FRICTIONAL.md` — a dated record of the process
behind that specific piece of work, kept beside the evidence it describes: what was tried
and expected, where it resisted and what was done next, what Claude or another person
contributed and what was accepted, changed or rejected, and what is now understood or
still open. Append as you go; never rewrite an earlier entry. It is not graded and not a
performance review. See <https://www.humanitarians.ai/fellows> for what an entry contains.
