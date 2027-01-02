# Chinmay S.

**Agreement end date (per Fellows roster):** February 20, 2027

**Role:** Developer
**Project:** Brutalist explainers — technical teardowns and kid-friendly cuts of
from-scratch ML notebooks, built with Claude on a free-only local toolkit (Kokoro TTS,
Remotion, Manim; no API keys).
**GitHub:** [@Chinmay1220](https://github.com/Chinmay1220)

## What's in this folder

23 video projects, each in a dated `YYYY-MM-DD-short-slug/` subfolder holding its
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
| 2026-12-14 | [The Straight Road](2026-12-14-the-straight-road/) | 5:24 | 14 |
| 2026-12-16 | [Learning by Falling Over](2026-12-16-learning-by-falling-over/) | 5:22 | 13 |
| 2026-12-21 | [A Memory That Never Grows](2026-12-21-a-memory-that-never-grows/) | 4:20 | 11 |
| 2026-12-23 | [More Ideas Than Room](2026-12-23-more-ideas-than-room/) | 4:49 | 11 |
| 2026-12-28 | [A Map With No Holes](2026-12-28-a-map-with-no-holes/) | 5:01 | 11 |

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

The five reels added at the end of December 2026 take the same habit into territory
where the embarrassing result is the *whole* lesson. **The Straight Road** trains a
flow-matching model on lines that are all dead straight, then measures the road it
actually takes and finds it bends — 0.682 where a ruler would score 1.0 — because an
average over every possible ending cannot point anywhere but the middle. Straightening
it fixes the one-step case outright, and the reel then prints the row nobody puts on a
slide: given a hundred steps the straightened model is *worse* than the one it copied,
0.0018 against 0.0015, because it learned to imitate a road instead of the pictures.

**Learning by Falling Over** lets the cleverest of three reinforcement learners come
last, and names the notebook's own unfair setup rather than claiming the result is
about the algorithms. **A Memory That Never Grows** shows a state space model holding a
sequence in one fixed-size suitcase — 0.25 MB where attention needs 15,625 MB at a
million tokens — while keeping the one-layer, one-head caveat on screen so the chart
cannot be read as a clean win. **More Ideas Than Room** packs twenty features into five
dimensions and then finds that the sparse autoencoder which reconstructs best recovers
the *fewest* true features, so the number everyone reports is the one that misleads.
**A Map With No Holes** ends on the trade in plain sight: the sharper copier is the one
that cannot draw, and the tidier map is the one you can actually walk across.

## Frictional log

Every work subfolder here carries its own `FRICTIONAL.md` — a dated record of the process
behind that specific piece of work, kept beside the evidence it describes: what was tried
and expected, where it resisted and what was done next, what Claude or another person
contributed and what was accepted, changed or rejected, and what is now understood or
still open. Append as you go; never rewrite an earlier entry. It is not graded and not a
performance review. See <https://www.humanitarians.ai/fellows> for what an entry contains.
