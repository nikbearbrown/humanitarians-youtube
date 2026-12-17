# SHOTLIST — Week 10 Progress

Typed work order. Eight beats: two registered Remotion compositions and six Manim scenes (`scenes.py`).
Narration is `SCRIPT.md` verbatim: B00 is section 1, B01-B06 are sections 2-7, BOUT is section 8. Same structure, style
and settings as the Week 9 progress video.

**Status: landscape review cut approved. Vertical review cut built (`vertical/week-10-progress-vertical-slate.mp4`), waiting for you to watch it. No finals yet.**

## Rules for every visual

- Simple drawn graphics only. No photos or recordings of you, no person icons (people are cursors or dots), no company or
  tool logos, no real app or ad screenshots. The Humanitarians AI mark in the outro stays. Apple, Google and Amazon are plain text.
- On-screen words come from the narration and add no claim. No dates on screen.
- **Fill the frame (Gate V):** each phase is scaled to fill the stage.
- **Portrait (9:16):** native layouts, not a crop. Text at least 72 px at 2160×3840 and nothing below 86% of the height.
- **Gate T:** thick strokes for drawn marks near text; cards holding text use a soft border.
- Palette `humanitarians`, as in Week 9.
- BOUT is the only beat marked `sparse_by_design`.

## Beats

| Beat | Act | Lane | Asset | Planned visual | Length (s) |
|---|---|---|---|---|---|
| B00 | INTRO | remotion | `ClaudeComposerAsk` | Composer: "Hi, Keya", the ask types in, three result lines | 11.37 |
| B01 | CHOOSING A TOPIC | manim | `B01_ChoosingATopic` | Drawn phone and feed; "is my phone always listening?"; drawn folders, none with this video; a small drawn neural network | 19.18 |
| B02 | READING | manim | `B02_Reading` | Drawn pages "Apple", "Google", "Amazon" with "Hey Siri", "Hey Google", "Echo"; an assistant waiting for its wake word | 14.27 |
| B03 | CHECKING THE FACTS | manim | `B03_CheckingTheFacts` | "recording" crossed out for "doesn't send"; "microphone" crossed out for "voice assistant"; a line about a light taken out | 17.05 |
| B04 | HOLDING TO THE RULES | manim | `B04_HoldingToTheRules` | A vertical video with one check skipped; "no skipped checks except the outro"; the same check passing | 13.29 |
| B05 | THE WEEK | manim | `B05_TheWeek` | "Monday and Thursday" meetings, "every week", dots at a table; two videos, each in "landscape" and "vertical" | 11.31 |
| B06 | THE TAKEAWAY | manim | `B06_Takeaway` | "a simple question", "careful reading"; "a check is only useful if I don't skip it" | 7.83 |
| BOUT | OUTRO | remotion | `LogoOutro` | Humanitarians AI mark and `@HumanitariansAI` handle | 4.20 |

Lengths are the measured narration (total 98.50 s). Cue times in the beat sheet are planned fractions; the `go()` times in `scenes.py` are word timings
measured from the current audio (faster-whisper).

## Listen for

- `B00`: "Keya" ("Kay-yeah"), "week ten", "Brutalist".
- `B01`: "is my phone always listening?" should sound like a question.
- `B02`: "I **read**" as "red"; "Hey Siri", "Hey Google", "Echo".
- `B03`: the quoted "Recording", "doesn't send", "microphone" and "voice assistant" should sound set apart.
- `B04`: "Claude Code".
- `B05`: "Monday and Thursday fellow meetings".
