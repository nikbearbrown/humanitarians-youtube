# SHOTLIST — Week 8 Progress

Typed work order. Seven beats. Two are registered Remotion compositions; five are Manim scenes in `scenes.py`.
Narration is `SCRIPT.md` verbatim: B00 is section 1, B01-B05 are sections 2-6, BOUT is section 7. So script section 5,
the "pre-zels" line, is beat **B04**. Same structure, style and settings as the Week 7 progress video.

**Status: both review cuts were approved. Both final masters are exported, verified and copied to the weekly submission
folder. Nothing is published. The Drive links are still to be added.**

## Rules for every visual

- Simple drawn graphics only. No photos or recordings of you, no person icons (people are cursors or dots), no app,
  company or tool logos, no BTS images, no screenshots. BTS is plain text.
- **Fill the frame (Gate V):** each phase is scaled to fill the stage.
- **Portrait (9:16):** native layouts, not a crop. Text at least 72 px at 2160×3840 and nothing below 86% of the height.
- **Gate T:** thick strokes for drawn marks near text; no thin ticks or outlines; cards holding text use a soft border.
- Palette `humanitarians`: ink `#2F2A26`, crimson `#E4572E`, teal `#1F4E5F`, slate `#29335C`, ground `#F3EBDD`.
  Gold is a fill only, never text.
- BOUT is the only beat marked `sparse_by_design` (same reason as your other progress videos).
- No dates on screen or in files written for this video.

## Library check

| Need | Result |
|---|---|
| Cold open | **Hit:** `ClaudeComposerAsk`, `ClaudeComposerAsk916` (as in Week 7) |
| Outro | **Hit:** `LogoOutro`, `LogoOutro916` (as in Week 7) |
| Topic row, drawn pages, waiting-room door, queue and raffle, unavailable page, article with struck lines, sound wave, tickets and dots | Custom Manim, the same notes-style cards as Week 7. `./art scenes` was not searched again for these body cards. |

## Beats

| Beat | Act | Lane | Asset | What the viewer sees | Length (s) |
|---|---|---|---|---|---|
| B00 | INTRO | remotion | `ClaudeComposerAsk` | Claude composer: "Hi, Keya", the ask types in, three result lines | 11.26 |
| B01 | THIS WEEK'S VIDEO | manim | `B01_ThisWeeksVideo` | The explainer's title; a row of drawn topic cards "system design series" with the newest added; "BTS" as plain text beside a drawn queue | 14.46 |
| B02 | RESEARCH | manim | `B02_Research` | Drawn pages "posts and websites"; a waiting-room door lets a few dots through; "first in first out" dots leave in order; "random" a raffle drum picks one ball | 12.16 |
| B03 | CHECKING EVERY LINE | manim | `B03_Checking` | "nothing goes in without being checked"; a drawn "help page" marked "unavailable"; "other sources" beside it; a drawn "news article" opened by a cursor, "not named"; "tour name" and "number of shows" crossed out in "my script", "removed" under the panel | 16.04 |
| B04 | LISTENING | manim | `B04_Listening` | A sound wave "listening still matters"; "pre-zels" crossed out; "presales" ticked; "fixed before building" with a drawn video frame | 6.66 |
| B05 | THE TAKEAWAY | manim | `B05_Takeaway` | "every day, each topic": cards "film as code", "AI and STEM", "my own taste"; "a queue can't make more tickets" with dots, a door and three drawn tickets; one dot gets through; "making these videos feels a bit like that": "time is limited", "what matters most", "check it carefully" | 20.91 |
| BOUT | OUTRO | remotion | `LogoOutro` | Humanitarians AI mark and `@HumanitariansAI` handle | 4.18 |

Lengths are the measured narration (total 85.67 s).

## Cue times

Scene cues come from word timings measured on the approved audio (faster-whisper). Some elements arrive a little before
their words so a phase is not half empty at a check point. If any beat's audio is regenerated, re-measure and update the
`go()` times in `scenes.py`.

## Review cut checks

| Check | Landscape | Vertical |
|---|---|---|
| Gates A, W, B (5 Manim scenes) | pass | pass, with the portrait safe area |
| Gate V on the compiled cut (14 frames) | 0 blockers, 0 major | 0 blockers, 0 major |
| Gate T, full, with pixel checks | pass, 0 fails | pass, 0 fails |
| `build-state.json` | `review`, 7 of 7 filled, hashes match | `review`, 7 of 7 filled, hashes match |

Review cuts: `week-8-progress-slate.mp4` (3840×2160) and `vertical/week-8-progress-vertical-slate.mp4` (2160×3840),
both 85.79 s. BOUT is marked `sparse_by_design`; the compiled cut applies it.

## Portrait notes

- `vertical/scenes.py` holds native 9:16 layouts with the same cues. Pairs and rows stack top to bottom.
- Fewer drawings to keep text large: B02 two research pages (landscape three), B03 one page into the rule check
  (landscape one in and one out), B05 two tickets (landscape three).
- Shorter wording: B03 "opened myself" (landscape "I opened it myself"). B05 opens with the heading "getting more
  familiar" (landscape "every day, each topic" with "getting more familiar" below).
- B02 and B05 stack the topic, ticket and idea cards vertically; the waiting-room door lies flat.
- The bookends use `ClaudeComposerAsk916` and `LogoOutro916` with the same props.

## Listen for

- `B00`: "Keya", "Brutalist".
- `B01`: the explainer's title, "BTS".
- `B02`: "first in, first out".
- `B04`: **"pre-zels" must sound wrong and "presales" right** ("PREE-sales").
- `B05`: "AI and STEM".

## Final masters

| Format | Submission file | Size and length | SHA-256 |
|---|---|---|---|
| 16:9 | `week-8/landscape/WeekEightProgress_KeyaG.mp4` | 3840×2160, 85.79 s | `9c023659ba43091610d1af5d753b0e0a30428f9167a49aafbab4e6445d4fa777` |
| 9:16 | `week-8/vertical/WeekEightProgress_KeyaG.mp4` | 2160×3840, 85.79 s | `48e3028867ba5416229346d9d5cc149b811d317219b2a0c50a3e52b877592be0` |

Both finals pass Gate V (0 blockers, 0 major) and full Gate T (0 fails).

## Not yet done

- Drive upload and links in README.
