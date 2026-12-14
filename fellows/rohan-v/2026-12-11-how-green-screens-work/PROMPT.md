# PROMPT — "How Green Screens Work"

The brief, and how each constraint was resolved.

## Constraints given

Rohan V., for the week of 7–11 Dec: "Let's make the videos for this week. Give me options. Also one video can be
about my weekly progress." From the options he picked this explainer, how green screens work. It pairs with this
week's progress video, "Finishing the We Will Be Music Video".

Hours for the week: 20 (Rohan's own figure, given 2026-12-11). Built and dated 2026-12-11, on time.

## How each constraint was resolved

| Constraint | Resolution |
|---|---|
| A STEM topic, plain and for beginners | alpha, a hard key, colour difference, spill, why green, and lighting, each fixing what the last left |
| Required opening line, AI disclosure | B00, verbatim; disclosure on screen ("Narration: AI voice (Kokoro af_bella), script by Rohan V.") |
| Executable evidence | `greenscreen.py` builds a made-up shot with known alpha, a simulated sensor, two keyers, spill suppression, a scarf test and an uneven-light test; every measured number in B01–B06 is the run's |
| Honest numbers | both keyers tuned by sweep (best case for each); 24.5 levels said as 24 (rounded down); "why green" claims the channel noise only, since the key itself was not cleaner on green in this test |
| No person named (fellows-repo rule) | no inventors or film-makers named in narration, on screen or in the docs; sources are cited by organisation and patent number |
| No person filmed | the subject is a drawn silhouette; no footage |
| HyperFrames + three.js | B01–B06 are HyperFrames compositions with three.js stages showing the run's own images; B00, B07, B08 stay on the channel's Remotion cards (`ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro`); three.js 0.187.0 (MIT) vendored in `week-16/_vendor` |
| Nothing on C: (standing rule) | HyperFrames' temporary frames go to `D:/Rohan/Claude/HyperFrames/tmp` |
| 4K, both aspects, native 9:16 | 3840×2160 and 2160×3840; every HyperFrames beat has its own portrait composition |
| Phone layout (Rohan's week-11 rule) | no overlapping panels or text; phone pane labels shortened ("RIGHT ANSWER", "GREENER") where they touched |
| No surname | "Row-Haan" in narration, "Rohan V." on screen |
