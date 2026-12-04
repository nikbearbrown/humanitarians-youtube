# PROMPT — "How QR Codes Work"

The brief, and how each constraint was resolved.

## Constraints given

Rohan V., for the week of 2026-11-23 to 2026-11-27 (late: built 2026-12-03): one tech explainer. He asked for
variety in the topics offered, then picked "How QR codes work" from the list. He asked for HyperFrames again
("remember we used hyperframes and stuff?"), as in weeks 12 and 13, asked to skip the weekly slides for now, and
asked that this late week be made too.

Hours: 20 for the week (Rohan's own figure, given 2026-12-03). Built 2026-12-03.

## How each constraint was resolved

| Constraint | Resolution |
|---|---|
| A tech topic, explained for beginners | what the squares of a QR code are for (corner squares, timing, alignment, format, data), how the link's bytes are laid into the grid (two columns at a time from the bottom right), why masks are tried and scored, how spare bytes (Reed-Solomon) repair damage, why a logo in the middle still scans, and where the code came from |
| Required opening line, AI disclosure | B00, verbatim; disclosure on screen ("Narration: AI voice (Kokoro af_bella), script by Rohan V.") |
| Executable evidence | `qr.py` is a from-scratch QR encoder (byte mode, versions 1–6, levels L/M/Q/H, all eight masks scored by the four penalty rules) for one message, the channel URL `https://www.humanitarians.ai` (28 bytes); OpenCV's `QRCodeDetector` decodes its codes and OpenCV's own encoder builds the identical grid at 4/4 levels; whole codewords are then destroyed at random (seeded) and a centre square is blanked, per level. Every number in B01–B05 is the run's |
| The run's numbers are about four codes, not about QR codes in general | the narration says "mine", "my link", "my highest-level code", "when I destroyed"; the four codes are different sizes (L 25×25, M 29×29, Q 29×29, H 33×33), so B01–B03 and B06 draw the level-M code and B04–B05 the level-H code, matching what each line says (FACTCHECK rows 7, 22) |
| No person named (fellows-repo rule) | the code's designer is not named or mentioned; B06 names only the company, Denso Wave, "a Toyota group parts maker" |
| HyperFrames + three.js, as asked | B01–B06 are HyperFrames compositions with three.js stages; B00, B07, B08 stay on the channel's Remotion cards (`ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro`); three.js 0.187.0 (MIT, the version approved in week 12) is vendored in `week-14/_vendor` and ships in `hyperframes/assets/` with its licence |
| No real-world data | the message is the channel's own URL; the codes are clean synthetic images (8 px per module, 4-module quiet zone) read by OpenCV, with no camera, print, blur or tilt; the film never says the percentages hold for printed codes |
| Safety advice that is sourced | B06 ends on the FTC's advice in plain words: "a QR code is just a link in disguise, check where it goes before you tap" |
| Nothing on C: (standing rule) | HyperFrames' temporary frames go to `D:/Rohan/Claude/HyperFrames/tmp` (`hfkit.py`, `snap.sh`) |
| Typeset math | none on screen: numbers only; the arithmetic is in FACTCHECK |
| 4K, both aspects, native 9:16 | 3840×2160 and 2160×3840; every HyperFrames beat has its own portrait composition |
| Phone layout (Rohan's week-11 rule) | no overlapping panels or text on the phone; where the column ran past the 0.86 H safe line, text was removed and the room used to space the panels (B01 drops the 29 × 29 stat, B02 shortens the header note, B03 shows the scores as a 3×3 chip grid and drops the winner stat, B05 drops the area note) |
| LOGO LAW | Denso Wave is named on screen (B06) without its mark; no logo was downloaded (FEEDBACK) |
| Weekly slides | skipped this week, at Rohan's request |
| The late week is not backdated | every doc says the week it is for and the day it was built (2026-12-03) |
| No surname | "Row-Haan" in narration, "Rohan V." on screen and in these docs |
