# Frictional log: How Shazam Finds a Song

_Drafted by Claude on 2026-12-12 from this week's chat and the build log. Tanishaa: read it and correct anything that is not what happened._

## 2026-12-12 — Building "How Shazam Finds a Song"
- **Working on:** a STEM explainer (week of 2026-11-27) on how an app names a song from a noisy clip.
- **Tried:** chose Shazam from four options. Expected noise to break the match quickly.
- **Resisted:**
  - The first mini-Shazam matched the wrong song, because all the test tunes sounded alike (same key, tempo and timbre).
  - Noise then flooded the peak picker, until it kept only the strongest 8 peaks each second.
  - Ode to Joy repeats itself, so its matches split into two lines.
  - In the build, small arrows failed the text-size check, and the sound rings touched the frame edge.
- **Contributions:**
  - **Claude:** built and ran the demo, checked the script against Wang's paper, wrote the scenes (`ShzScenes.tsx`) and ran the build, applying my earlier rules (on-screen words match Bella's, nothing appears before she says it).
  - **Me:** I chose the topic and approved the script. _[Tanishaa: add what you reviewed or changed after watching.]_
- **Understand now:** the fingerprint isn't the sound. It's the timing between the loudest points, which is why noise doesn't ruin it but a cover does. **Still unsure:** _[Tanishaa: what is still unclear to you?]_
