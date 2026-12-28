# PROMPTS — "Finishing the We Will Be Music Video" (weekly progress)

What was asked of Claude this week, and the design intent per visual. No image, video or music model generated
anything for this video. (The We Will Be film itself was made with Suno and Midjourney by the team, but none of its
imagery appears here.) B00, B07 and B08 are the channel's Remotion cards. B01–B06 are HyperFrames compositions drawn
from the final motion-lyrics project's own files.

## What was asked of Claude (paraphrased)

| When | Rohan asked | What came of it |
|---|---|---|
| 2026-12-11 | One video can be about my weekly progress: I built the final version of the We Will Be music video for Homes of Hope with my motion-lyrics skill; our video editor cut it; three of us made the assets in Midjourney; I made the song in Suno; we wrapped it today | this video |
| Options | Angle: motion-lyrics in production | the film follows the skill's steps on the real project |
| Options | Lyric text only, none of the Midjourney imagery | only the song's own words appear on screen |
| Credits | Credit the teammates by role | "our video editor", "three of us" |
| Kannada and Tamil | Include that I'm also making those versions; native Kannada and Tamil speakers are giving feedback on pronunciation and translation; the songs are done but don't sound as natural as the Hindi | B06 |
| Flagged lines | (answered) the 33 "check" lines were checked by eye and kept | B04 |
| Hours | 20 for the week | — |

## The renderer gate

| Need | Closest available | Verdict |
|---|---|---|
| the 99 lines, one aligned line pair, the review colours, drawn from the project's JSON | `HaiProgressRoadmap` covers a roadmap only | HyperFrames + three.js → `build_hf.py` + `hyperframes/scenes/B0x.js` |
| Hindi, Kannada and Tamil script on screen | — | HTML text in the system's Indic fonts (Nirmala UI) |
| the opening, the advice card, the outro | `ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro` | reused as-is |
