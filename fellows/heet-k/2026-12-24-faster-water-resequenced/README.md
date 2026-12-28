# One Short rebuilt to a new sequence, and the channel's data on the table

**Report by Heet K. · dated 25 December 2026 · for Week 30, 21–27 Dec 2026**

- **Project:** Medhavy
- **Project Manager:** [Jash S.](../../jash-s/)
- **Role:** AI Software Engineer · **GitHub:** [@heetkanani](https://github.com/heetkanani)
- **Channel:** [youtube.com/@MedhavyAI](https://www.youtube.com/@MedhavyAI)
- **Shorts (where all published video lands):** [youtube.com/@MedhavyAI/shorts](https://www.youtube.com/@MedhavyAI/shorts)
- **Status:** One Short re-cut to a new sequence and **sent to the professor —
  not yet verified by him, and not published.** The live upload on the channel
  is still the original cut. Nothing was replaced this week.
- **Presentation:** **No presentation — none is required for this work.** What
  I produce is YouTube video, not slide material, so it is reviewed with the
  professor rather than presented to the group. This week's cut went to him for
  review and his verdict has not come back.
- **The artifact:** [NOTES.md](NOTES.md) — the full beat-by-beat sequence, what
  changed from the upload, the known limits, and how to rebuild it.
- **Previous week:** [Theme 2 finished, channel data read](../2026-12-17-theme2-complete-and-channel-data/)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Dating:** written 25 Dec 2026, inside the week it describes; the week runs
  to 27 Dec.

## Summary of the week

Two pieces of work. One is a build, the other is a meeting, and this week they
are about the same subject.

1. **"Does Faster Water Mean Higher Pressure?" rebuilt to a new sequence**
   (20 hrs across four parts, below). The channel's existing explainer was
   re-cut so that the logo reads before the lesson starts, viewers are told in
   plain language what they will learn, **the phenomenon is shown before any
   equation**, and the whole thing closes on a one-sentence recap. Output is
   2160×3840, 30 fps, 111.1 s. **Sent to the professor. Not verified by him,
   and not uploaded.**
2. **Full-team meeting on the analytics side of the Medhavy channel changes**
   (2 hrs). This is where the analysis I emailed at the end of
   [Week 29](../2026-12-17-theme2-complete-and-channel-data/) was discussed.

**Week total 22.0 hrs.** The split: 11.0 designing and building the new
sequence, 4.0 new narration generated and matched to the original, 3.0 the 4K
rebuild plus timing verification and the write-up, 1.0 sending it for review,
1.0 self-review, 2.0 the meeting.

## Links to the work

| What | Where to see it |
|---|---|
| **The sequence itself, beat by beat** | [NOTES.md](NOTES.md) — timings, what's on screen, what's said |
| What changed from the live upload | [NOTES.md → "What changed from the upload"](NOTES.md) |
| The known limits of this cut | [NOTES.md → "Known limits"](NOTES.md) |
| How to rebuild it | [NOTES.md → "Rebuild"](NOTES.md) |
| The video this was re-cut from, as it stands live | [Does Faster Water Mean Higher Pressure?](https://www.youtube.com/shorts/P5afwrxSxrQ) |
| The analysis that was discussed in the meeting | [Week 29 folder](../2026-12-17-theme2-complete-and-channel-data/) |
| The channel's whole Shorts feed | [youtube.com/@MedhavyAI/shorts](https://www.youtube.com/@MedhavyAI/shorts) |
| The bookends used at both ends | [Medhavy intro/outro](../2026-09-17-outro-formats-and-video-fix/) |
| The week's frictional log | [FRICTIONAL.md](FRICTIONAL.md) |
| Hours for this week and every week | [HOURS.md](../HOURS.md) |

**Slides: none, and none are expected.** My work is video. The 4K master is
28 MB and is not in this tree — per the repo's
[source-in-GitHub, renders-in-Drive rule](../../README.md#github-for-source-and-assets-drive-for-renders),
what is committed here is [NOTES.md](NOTES.md), the specification the cut was
built from.

## Evidence for each claim

| Claim | What backs it | How to check it | Evidence class |
|---|---|---|---|
| The Short was re-cut into a new sequence — logo hold, learn card, phenomenon before equation, one-sentence recap | [NOTES.md](NOTES.md) | Open it: the beat table gives every timing and every new line of narration | **Committed file, checkable here** |
| The phenomenon now precedes the equation | [NOTES.md](NOTES.md) | The table shows the gauge drop at 31.9 s and the first equation at ~45.5 s; in the live upload those were ~52 s and ~27.5 s | **Committed file, checkable here** |
| The logo now holds 1.3 s instead of ~0.4 s | [NOTES.md](NOTES.md) | "What changed from the upload", first bullet | **Committed file, checkable here** |
| Three new narration lines were generated and loudness-matched | [NOTES.md](NOTES.md) | "Narration" bullet — Kokoro `am_michael`, matched to −23.8 LUFS | **Reported by me, specified in the committed file** |
| The output is 2160×3840, 30 fps, 111.1 s | [NOTES.md](NOTES.md) header | The master itself is not in this tree — the figures are from the build | **Reported by me — the render is not committed** |
| It was sent to the professor | [FRICTIONAL.md](FRICTIONAL.md) | **Nothing confirms this but my own account.** No reply has come back | **Reported by me — sent, not verified** |
| A meeting covered the analytics side of the channel changes | [FRICTIONAL.md](FRICTIONAL.md) | Discussed in the team meeting; no minutes exist and nothing was written down | **Reported by me — not documented anywhere** |
| The build used a purpose-written script, **not** the Brutalist tool or the automation skill | [NOTES.md → "Rebuild"](NOTES.md) | It names `build.py` and `make_voice.py` and nothing else. This corrects the Addams report — see below | **Committed file, checkable here** |

**Nothing this week is confirmed by anyone outside.** The cut is sent and
unanswered; the meeting left no record. That is the accurate state of it.

## What the new sequence does

| Time | Beat | New or original |
|---|---|---|
| 0.0–3.6 | Medhavy logo, held 1.3 s on the full wordmark | **Changed** — the hold was ~0.4 s |
| 3.6–9.8 | "What you'll learn" card, plain language | **New** |
| 9.8–31.9 | Lesson A — hook question, level pipe, narrowing | original |
| 31.9–41.9 | **The phenomenon** — gauges equal, then the middle one drops, equation label hidden | **New placement** |
| 41.9–98.0 | Lesson B — continuity, the force argument, Bernoulli | original |
| 98.0–106.1 | One-sentence recap | **New** |
| 106.1–111.1 | Medhavy outro | original |

Full detail, including every new line of narration, is in [NOTES.md](NOTES.md).

## Why this video, and what this is *not*

This is the same video that last week's channel analysis singled out —
[Week 29](../2026-12-17-theme2-complete-and-channel-data/) recommended it for a
**title and packaging test**, because it holds attention but is clicked rarely.

**This week's work is not that test.** The title is unchanged. What changed is
the structure of the video itself: how fast the logo reads, whether viewers are
told what they will learn, and whether they see the effect before they are given
the formula. Those are different levers, and conflating them would make both
unmeasurable. The title test from Week 29 remains unrun.

So the honest reading is: the data pointed at this video, and the first thing
built in response was a structural re-cut rather than the recommended packaging
change. Whether that was the right order is a fair question, and it is one of
the things the cut was sent for.

## Known limits, carried from the build

- **The lesson footage is upscaled from the 720p upload.** No original render of
  this explainer survives, so the re-cut is built on the published 720×1280
  file. Only the bookends are native 4K. Calling the output "4K" is accurate
  about the container, not about the source.
- **The gauges reset.** After the phenomenon beat, lesson B restarts with the
  gauges equal again. The line "Now let's see why." is written to cover the
  rewind; whether it actually does is a thing a viewer would have to tell me.

Both limits are written into [NOTES.md](NOTES.md) rather than left for someone
else to discover.

## Attribution — correcting this week's Addams report

The Week 30 Addams report says the Short was built "with the Brutalist tool,
driven by the skill Heet created plus its `CLAUDE.md`". **That is not what
happened, and the record here is the correct one.**

This cut was built by a purpose-written script — `build.py` and
`make_voice.py`, ffmpeg and PIL — written for this one re-cut. It does not call
the Brutalist tool and it does not use the
[physics-topic automation skill](../2026-11-26-automation-skill-built/). The
rebuild instructions in [NOTES.md](NOTES.md) name those two scripts and nothing
else.

The distinction matters: the automation skill takes a physics topic and
produces a video from nothing. This week took a video that already exists on
the channel and re-ordered it. Crediting the skill would claim a capability
this week did not exercise.

This is the second time an Addams report has mis-credited a tool — the Weeks
18–20 reports credited "the skill I created" for branding that was built with
`logo-motion`, an existing brutalist.art skill. Both corrections are recorded
rather than the reports being treated as authoritative. See the
[attribution note in the folder index](../README.md#scope-and-notes).

## A short week with one thing in it

| Week | Output | External state |
|---|---|---|
| [28](../2026-12-10-spin-angular-momentum/) | Theme 2 videos, first run | Self-reviewed, unsent |
| [29](../2026-12-17-theme2-complete-and-channel-data/) | Theme 2 completed; channel data analysed | Findings emailed, no reply |
| **30** | **One Short re-cut to a new sequence** | **Sent, not verified** |

Three weeks of volume, then one week on one video. The count is down on purpose:
the thing being tested is a format, and a format is tested on one video before
it is applied to fifteen. If the sequence holds up, it becomes how the next
theme is built; if it does not, one video was spent finding out.

**Four weeks now without an external confirmation.** Weeks 26 and 27 were
confirmed. Weeks 28 and 29 were self-reviewed. This week's cut is sent and
waiting. That is the longest unconfirmed run in this folder and it is worth
naming rather than burying.

## Hours

**Week 30 total: 22.0 hrs** — 11.0 designing and building the new sequence, 4.0
new narration generated and matched, 3.0 the 4K rebuild, timing verification and
write-up, 1.0 sending it for review, 1.0 self-review, 2.0 full-team meeting.
See [HOURS.md](../HOURS.md).
