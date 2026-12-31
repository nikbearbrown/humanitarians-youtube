# SHOTLIST — Week 12 Progress

Typed work order. Eight beats: two registered Remotion compositions and six Manim scenes (`scenes.py`).
Narration is `SCRIPT.md` verbatim: B00 is section 1, B01-B06 are sections 2-7, BOUT is section 8. Same structure, style
and settings as the Week 11 progress video.

**Status: both review cuts approved; 16:9 and 9:16 finals exported.**

## Rules for every visual

- Simple drawn graphics only. No photos or recordings of you, no person icons, no company or tool logos, no screenshots
  of real apps or websites, no real student essays. The detector website you used is never named. OpenAI, Turnitin and
  Stanford are plain text. The Humanitarians AI mark in the outro stays.
- Essay, paragraph and article text is grey bars. On-screen words come from the narration and add no claim. No dates.
- Every box appears together with its text. Nothing touches or overlaps: every line and box has a clear gap. Labels
  appear as the narration says them.
- **Portrait (9:16):** native layouts, not a crop. Text at least 72 px at 2160×3840 and above 86% of the height. The
  large first-beat handle is off in vertical; the outro handle stays where the toolkit puts it (about 93%), as you chose
  for the explainer.
- **Fill the frame (Gate V).** BOUT is the only beat marked `sparse_by_design`.

## Beats

| Beat | Act | Lane | Asset | Planned visual | Length (s) |
|---|---|---|---|---|---|
| B00 | INTRO | remotion | `ClaudeComposerAsk` | Composer: "Hi, Keya", the ask types in, three result lines | 11.33 |
| B01 | WHY THIS TOPIC | manim | `B01_WhyThisTopic` | A drawn assignment page goes to a plain box "Turnitin: check for AI use"; "how did that check work?"; "can a tool really tell?" | 12.93 |
| B02 | READING | manim | `B02_Reading` | Three drawn pages in plain text: "OpenAI", "Turnitin: false positives", "Stanford study"; then "perplexity: how surprising the word choices are" | 17.92 |
| B03 | TESTING IT MYSELF | manim | `B03_Testing` | "my spring sentence" and an unnamed gauge "85% AI"; "a paragraph written entirely by AI" (grey bars) and "85.6% AI" | 14.40 |
| B04 | CHECKING THE FACTS | manim | `B04_CheckingTheFacts` | Three wording changes, old struck through and new beside it; then the "Turnitin" card is cut | 24.19 |
| B05 | THE WEEK | manim | `B05_TheWeek` | Two videos, "explainer" and "progress update", each in "landscape" and "vertical" | 6.29 |
| B06 | THE TAKEAWAY | manim | `B06_Takeaway` | "my sentence: 85% AI"; "can't see who wrote the words"; "many guess from how predictable they are" | 9.83 |
| BOUT | OUTRO | remotion | `LogoOutro` | Humanitarians AI mark and `@HumanitariansAI` handle | 4.20 |

Lengths are the measured narration (total 101.09 s). The cue times in `beat_sheet.json` are planned fractions; the
`go()` times in `scenes.py` are word timings measured from the audio. The on-screen words in B04
and B06 follow the narration, so they change if you change those lines.

## Listen for

- `B00`: "Keya" ("Kay-yeah"), "week twelve", "Brutalist".
- `B01`: "Turnitin".
- `B02`: "I **read**" as "red"; "OpenAI's"; "Turnitin's"; "perplexity".
- `B03`: "85 percent", "85.6 percent".
- `B04`: the quoted old and new wordings should sound set apart.
- `B06`: "85 percent".
