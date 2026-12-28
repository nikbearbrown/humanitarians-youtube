# SHOTLIST — Week 9 Progress

Typed work order. Eight beats. Two are registered Remotion compositions; six are Manim scenes in
`scenes.py`. Narration is `SCRIPT.md` verbatim: B00 is section 1, B01-B06 are sections 2-7, BOUT is section 8. Same
structure, style and settings as the Week 8 progress video.

**Status: both review cuts were approved. Both final masters are exported, verified and copied to the weekly submission
folder. Nothing is published. The Drive links are still to be added.**

## Rules for every visual

- Simple drawn graphics only. No photos or recordings of you, no person icons (people are cursors or dots), no company,
  tool or MBTA logos, no real app screenshots. The Humanitarians AI mark in the outro stays. Stripe, Square and PayPal are plain text.
- Nothing shows how the T's fare system works.
- No dates on screen: logs and reports use blank bars.
- **Fill the frame (Gate V):** each phase is scaled to fill the stage.
- **Portrait (9:16):** native layouts, not a crop. Text at least 72 px at 2160×3840 and nothing below 86% of the height.
- **Gate T:** thick strokes for drawn marks near text; cards holding text use a soft border.
- Palette `humanitarians`: ink `#2F2A26`, crimson `#E4572E`, teal `#1F4E5F`, slate `#29335C`, ground `#F3EBDD`.
  Gold is a fill only, never text.
- BOUT is the only beat marked `sparse_by_design`.

## Beats

| Beat | Act | Lane | Asset | What the viewer will see | Length (s) |
|---|---|---|---|---|---|
| B00 | INTRO | remotion | `ClaudeComposerAsk` | Composer: "Hi, Keya", the ask types in, three result lines | 11.22 |
| B01 | CHOOSING A TOPIC | manim | `B01_ChoosingATopic` | Drawn topic cards picked and set aside; "already done by other fellows", "too close to my earlier videos"; "interests me", "AI or STEM"; the pick moves until one is ticked | 21.42 |
| B02 | THE TOPIC | manim | `B02_TheTopic` | The explainer's title; a drawn phone touches a plain reader twice; "paid once" | 10.20 |
| B03 | READING THE DOCS | manim | `B03_ReadingTheDocs` | Drawn pages "Stripe", "Square", "PayPal", "other websites"; two requests with the same key tag reach a server box: "same payment" | 13.99 |
| B04 | KEEPING IT HONEST | manim | `B04_KeepingItHonest` | "how: unknown" in a drawn video frame; "can't" and "after 24 hours" crossed out; "don't keep every key forever" and "at least 24 hours" | 16.79 |
| B05 | REPORTING | manim | `B05_Reporting` | "Monday and Thursday" fellow meetings, "every week", dots at a table; a drawn weekly report with log and links; a presentation folder with a slide deck | 15.72 |
| B06 | THE TAKEAWAY | manim | `B06_Takeaway` | "choosing a topic" outweighs "making the video"; three ticks: "new for me", "nobody else has done it", "I can check every line" | 9.45 |
| BOUT | OUTRO | remotion | `LogoOutro` | Humanitarians AI mark and `@HumanitariansAI` handle | 4.25 |

Lengths are the measured narration (total 103.04 s). The B05 folder drawing follows the script; both folders exist.

## Listen for

- `B00`: "Keya" ("Kay-yeah"), "Brutalist".
- `B01`: "re-choosing", "AI or STEM".
- `B03`: "I **read**" as "red"; "Stripe, Square and PayPal".
- `B04`: "the T's"; the quoted "how: unknown", "can't" and "after 24 hours", which should sound set apart from the
  sentence around them.
- `B05`: "Monday and Thursday fellow meetings".

## Review cut checks

| Check | Landscape | Vertical |
|---|---|---|
| Gates A, W, B (6 Manim scenes) | pass | pass, with the portrait safe area |
| Gate V on the compiled cut (16 frames) | 0 blockers, 0 major | 0 blockers, 0 major |
| Gate T, full, with pixel checks | pass, 0 fails | pass, 0 fails |
| `build-state.json` | `review`, 8 of 8 filled, hashes match | `review`, 8 of 8 filled, hashes match |

Review cuts: `week-9-progress-slate.mp4` (3840×2160) and `vertical/week-9-progress-vertical-slate.mp4` (2160×3840),
both 103.17 s. BOUT is marked `sparse_by_design`; the compiled cut applies it.

## Portrait notes

- `vertical/scenes.py` holds native 9:16 layouts with the same cues and the same on-screen wording, with more line breaks.
  Pairs and rows mostly stack top to bottom.
- B01: fewer small topic cards (landscape 18, vertical 15); the final row of cards is a stack.
- B03: two drawn lines per page, a plain "server" box and no arrows.
- B04: the crosses sit on the corner of each old word box, with no arrows; "changed to match the sources" takes the
  heading's place at the end (landscape: under the boxes).
- B06: no balance beam; the heavier choice is the bigger box.
- The bookends use `ClaudeComposerAsk916` and `LogoOutro916` with the same props.

## Cue times

Scene cues come from word timings measured on the current audio (faster-whisper). Some elements arrive a little before
their words so a phase is not half empty at a check point. If any beat's audio is regenerated, re-measure and update the
`go()` times in `scenes.py`.

## Final masters

| Format | Submission file | Size and length | SHA-256 |
|---|---|---|---|
| 16:9 | `week-9/landscape/WeekNineProgress_KeyaG.mp4` | 3840×2160, 103.17 s | `f6b12bba5d04c9937914532c8ed33acae5578224c543a8d3554b7decb4c242de` |
| 9:16 | `week-9/vertical/WeekNineProgress_KeyaG.mp4` | 2160×3840, 103.17 s | `26c262870035bbeddcd44bdc7a5091be0412cb2ad9ca01b8533058049787f411` |

Both finals pass Gate V (0 blockers, 0 major) and full Gate T (0 fails).

## Not yet done

- Drive upload and links in README.
