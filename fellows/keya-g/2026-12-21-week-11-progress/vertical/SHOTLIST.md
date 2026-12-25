# SHOTLIST — Week 11 Progress

Typed work order. Eight beats: two registered Remotion compositions and six Manim scenes (`scenes.py`).
Narration is `SCRIPT.md` verbatim: B00 is section 1, B01-B06 are sections 2-7, BOUT is section 8. Same structure, style
and settings as the Week 10 progress video.

**Status: audio approved. Landscape scenes built (`scenes.py`) and 50% and 85% preview stills rendered (`_preview/stills/`), waiting for you to check them. No review cut or finals yet.**

## Rules for every visual

- Simple drawn graphics only. No photos or recordings of you, no person icons (people are cursors or dots), no company or
  tool logos, no screenshots of real apps or websites, no real codes, secrets or QR codes. The Humanitarians AI mark in
  the outro stays. Google, Microsoft and GitHub are plain text.
- Code boxes hold "#" marks, never digits. If a QR-style icon is drawn it cannot be scanned.
- On-screen words come from the narration and add no claim. No dates on screen.
- **Fill the frame (Gate V):** each phase is scaled to fill the stage.
- **Portrait (9:16):** native layouts, not a crop. Text at least 72 px at 2160×3840 and nothing below 86% of the height.
- **Boxes:** every box appears together with its text, never as an empty outline first.
- **Nothing touches or overlaps:** including labels, speech bubbles and their tails.
- **Gate T:** thick strokes for drawn marks near text; cards holding text use a soft border.
- Palette `humanitarians`, as in Week 10.
- BOUT is the only beat marked `sparse_by_design`.

## Beats

| Beat | Act | Lane | Asset | Planned visual | Length (s) |
|---|---|---|---|---|---|
| B00 | INTRO | remotion | `ClaudeComposerAsk` | Composer: "Hi, Keya", the ask types in, three result lines | 11.48 |
| B01 | CHOOSING A TOPIC | manim | `B01_ChoosingATopic` | Drawn topic cards; some crossed out (done by other fellows, not right); "tech or AI only"; a drawn phone with an authenticator app | 16.77 |
| B02 | READING | manim | `B02_Reading` | Drawn pages "Google", "Microsoft", "GitHub" in plain text; "TOTP" and the standard, with "30-second steps" and "shared secret" marked | 17.00 |
| B03 | TESTING IT MYSELF | manim | `B03_Testing` | A drawn phone with a code box; a drawn airplane (airplane mode on); the code box keeps making new codes | 8.60 |
| B04 | CHECKING THE FACTS | manim | `B04_CheckingTheFacts` | "GitHub keeps the secret" crossed out for "the website keeps the secret"; "network delay, not slow typing"; "need" crossed out for "depend on" | 18.13 |
| B05 | THE WEEK | manim | `B05_TheWeek` | "Monday" fellow meeting, dots at a table; two videos, each in "landscape" and "vertical" | 8.87 |
| B06 | THE TAKEAWAY | manim | `B06_Takeaway` | A phone with codes; "my phone makes them itself"; "a shared secret and the time" | 8.51 |
| BOUT | OUTRO | remotion | `LogoOutro` | Humanitarians AI mark and `@HumanitariansAI` handle | 4.37 |

Lengths are the measured narration (total 93.73 s). The cue times in `beat_sheet.json` are planned fractions; the `go()`
times in `scenes.py` will be word timings measured from the audio once you approve it.

## Listen for

- `B00`: "Keya" ("Kay-yeah"), "week eleven", "Brutalist".
- `B01`: the colon in "a clear rule for myself: tech or AI topics only".
- `B02`: "I **read**" as "red"; "hardest to read" as "reed"; "TOTP" letter by letter; "GitHub".
- `B03`: "airplane mode", "offline".
- `B04`: the quoted "GitHub keeps the secret", "the website keeps the secret", "depend on" and "need" should sound set apart.
- `B05`: "Monday fellow meeting".
- `B06`: "my phone makes them itself".
