# PEDAGOGY — Replay Before You Switch

**Reel** `weekly_updates/2026-12-11-replay-before-you-switch/` · **slug** `claude-sai-replay-before-you-switch`
**Subject** Netflix Tech Blog, "Migrating Critical Traffic At Scale with No Downtime — Part 1" (Gala, Fernandez-Ivern, Rokkam Pratap, Shah; May 4 2023) · **week of** 2026-12-11 (built 2026-12-14)
**Host** Sai, in his own name · **Voice** Kokoro `am_onyx` · **Length** ~1:34 (Sai asked for close to 1:30)
**Chassis** Remotion + three plates of the post's own figures, no Manim, nothing paid

## The ONE idea

**Before a new system takes real users, Netflix sends it copies of real traffic and compares
its answers with the old system's, after clearing out the differences that aren't bugs.**

Sai's brief (2026-12-14): "lets work on doing two videos for 12-11", this post for one of them,
"use images in the blog. make it close to 1:30 min". He saved the page (Web Page, Complete); the
text and five figures come from that copy. Title and ONE idea are proposed here; he can overrule.

## Act structure

| Beat | Act | Pattern | Why |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | How do you prove a rewrite answers like the old system before anyone depends on it? |
| B01 | REPLAY TESTING | plate · hero | The post's framework figure: production traffic → existing + new pathways → capture → compare → report. |
| B02 | ONE NUMBER | `TypesetMath` (2 rows) | Pairs join on a shared ID; match rate = matching / compared; mismatch rate = (compared − matching) / compared. |
| B03 | CLEAR THE NOISE | plate · strip + 2 notes | The analysis figure (join, check lineage, normalize, diff, record). Notes: what lineage and normalizing remove. |
| B04 | OUR TOY RUN | `ExecutedData` (3 rows) | Our run: raw diff 9962 → after normalizing 133 → after lineage check 16, all the planted bug. |
| B05 | WHO MAKES THE COPY | plate · stack2+1 | Device-driven → server-driven → dedicated replay service (their three figures). |
| B06 | VERDICT | `ClaudeVerdictArtifact` | One page. |
| B07 | HANDOFF | `ClaudeComposerAsk` | Give an assistant two responses; ask which differences are noise and which are bugs. |
| B08 | OUTRO | `LogoOutro` | `@HumanitariansAI`. |

## ILLUSTRATE LAW check

Claude UI at B00, B07 and the verdict only. Body: `plate → TypesetMath → plate → ExecutedData → plate`.
No two adjacent body beats share a pattern. Netflix's mark (`icons/logos/netflix/netflix-01`, new,
LOGO LAW) sits on every plate's kicker line.

## 9:16

All Remotion patterns have `*916` siblings; the three plates have re-composed portrait plates in
`pantry/`. Portrait-only edits: none. Known: B03's portrait plate is mostly cream above and below the
strip figure (a 4:1 drawing in a 9:16 frame); the two notes carry the words.

**Vertical status (2026-12-14): built, not exported.** `vertical/` is rendered and the slate compiled
(its 18 GATE V BLOCKERs are the slate's own timecode burn-in, §9 #13). `./art final --height 3840` exits 2 on
GATE T §8.1 (72 px floor at 2160×3840): B02 `TypesetMath916` 31 px, B04 `ExecutedData916` 36 px, B08
`LogoOutro916` 29 px, all stock portrait components. The 12-04 verticals stopped at the same gate. Waiting
on Sai's call.

## Evidence and honesty

- **What we ran is ours, not Netflix's.** `evidence/replay_test.py` is a toy of the post's own playback
  example: 200 titles, 9 device types, 10,000 requests with popular titles and devices far more common
  than rare ones, an old service and a rewrite. The rewrite returns lists unsorted, audio as key-value
  pairs (the post's own example of an intended change), its own timestamps, and **one planted bug**: its
  device table misses one rare old TV (`tv-2014`), so that TV is offered codecs it can't play. Between the
  production call and the replay (30–90 simulated minutes later), 8 titles gain a language or an encode.
- **Result** (`replay_test.out`, seed 1211, deterministic): 10,000 production and 9,962 replay responses
  (38 lost on the replay stream), 9,962 joined. Raw diff: 9,962 mismatches (every pair; timestamps).
  After normalizing: 133 (117 from changed catalog data + 16 real). After the lineage check (135 pairs
  discarded): 16, all `tv-2014`, i.e. every request from that TV (16 of 10,000). Match rate 9,811 / 9,827
  = 0.9984.
- **The planted bug is planted.** The narration says so twice ("one planted bug", "the planted bug").
  The run shows the post's steps can isolate a bug; it does not measure how often real rewrites have one.
- **Step order.** The post's figure runs join → check lineage → normalize → diff. B04 reports the counts
  normalize-first, then lineage, so each step's effect is visible; the final set is the same either way
  (the script checks `final ⊆ normalized ⊆ raw`).
- **B05's history is the post's own order:** "We have tried different approaches … device, server, and
  via a dedicated service"; "The latest approach that we have used is … a separate dedicated service."
  "At the viewer's expense" paraphrases "wasting device resources … risk of impact on device QoE".
- **B00:** "rebuilds the systems behind its play button" = the post's summary: "an extensive
  re-architecture of the edge APIs that drive the playback component of our product".
- **Figures** © Netflix (page metadata: ALL_RIGHTS_RESERVED); used credited on Sai's instruction,
  the terms he set for the 11-20 Netflix reel. Credit line on every plate and in DESCRIPTION.md.
- Not covered (on purpose, for length): load testing, stateful systems, live comparison, Part 2.

## Review checklist

- [ ] Credit line legible on every plate
- [ ] "Toy replay on a laptop" visible on B04; "planted" said twice
- [ ] B02 and B04 checked in both aspects (FACTCHECK.md)
- [ ] Title "Replay Before You Switch" OK with Sai

## Narration (spoken, with measured timings)

<!-- NARRATION:BEGIN (generated by fill_narration.py) -->

### B00 · ASK — `ClaudeComposerAsk` · 9.7s measured (31 words)

> Netflix rebuilds the systems behind its play button while people keep
> watching. This is Sai. How do you prove the new one answers like the old,
> before anyone depends on it?

### B01 · REPLAY TESTING — `image plate · hero` · 10.6s measured (27 words)

> Their answer: replay testing. Netflix copies real production requests down two
> paths, the existing system and the new one, then captures both answers,
> compares them, and reports.

### B02 · ONE NUMBER — `TypesetMath` · 12.5s measured (37 words)

> Each copy shares an ID with its original, so the two answers join into a pair.
> The headline number: matching pairs over compared pairs. Fix what doesn't
> match, and replay until the mismatch rate is acceptably low.

### B03 · CLEAR THE NOISE — `image plate · strip` · 13.6s measured (41 words)

> But correct answers rarely match byte for byte. Timestamps differ, lists come
> back reordered, and the catalog can change between calls. So each pair's
> lineage, a checksum of the data behind it, is checked, and both are normalized
> before the diff.

### B04 · OUR TOY RUN — `ExecutedData` · 15.2s measured (46 words)

> We built a toy version on a laptop: ten thousand requests, an old service, and
> a rewrite with one planted bug. A raw diff flagged every pair. Normalizing
> left one hundred thirty-three. The lineage check left sixteen, all from one
> rare old TV: the planted bug.

### B05 · WHO MAKES THE COPY — `image plate · stack2+1` · 12.8s measured (36 words)

> Who makes the copies? First, the device sent every request twice, at the
> viewer's expense. Then a server forked them, tangling replay code with
> business logic. Now a separate service replays logged requests, apart from
> both.

### B06 · VERDICT — `ClaudeVerdictArtifact` · 9.5s measured (26 words)

> So: passing your tests doesn't prove a rewrite. Copy real traffic, clear the
> noise, compare every answer, and move users only when no mismatch is
> unexplained.

### B07 · HANDOFF — `ClaudeComposerAsk` · 7.1s measured (23 words)

> Your turn. Give an assistant two responses that should mean the same thing,
> and ask which differences are noise and which are bugs.

### B08 · OUTRO — `LogoOutro` · 2.7s measured (5 words)

> Replay before you switch. Sai.

**Total: 272 words** → 93.6s measured (1:33). Audio remains the master clock.

<!-- NARRATION:END -->

---

VERDICT: __________ — reviewer: ___ date: ___
