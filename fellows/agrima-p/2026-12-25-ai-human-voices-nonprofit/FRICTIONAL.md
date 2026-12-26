# FRICTIONAL - AI and Human Voices: A Balanced Path for Nonprofit Storytelling

**Built and delivered 2026-12-25.** Week: 21-25 December 2026 (the week of the matching Weekly Work Recap, where Agrima reports publishing this article; Agrima to confirm). Written from the build record in this folder (CHECKS-REPORT.md, FACTCHECK.md, RENDER-GATE.md, beat_sheet.json) and the build session. Append your own entries below; do not rewrite earlier ones.

## What was tried and expected

- Asked for a Deep Explainer, exactly 4:00, in 16:9 and 9:16 (4K, same script and timing), opening with "Hi, I'm Agrima", warm and balanced, from the supplied article on how lower-cost AI video may support, not replace, the people behind a nonprofit's mission. Visuals: generated or abstract only (vertical frames, bars, icons, a balance scale, overlapping circles), no logos, no brand names on screen except the sources note in the last 8 seconds, no real people or recognizable faces, hedged language, my own views labeled as opinion, and a gate file marked pass before rendering.

## Where it resisted, and what was done next

- **The length:** the narration at first ran about 175 s, leaving a lot of dead air against the brief's six windows. I added article-faithful sentences, slowed the voice to 0.85 and split the closing question into two beats; the rest is short silent pauses between beats, so the total is exactly 240.000 s in both files.
- **No brand names on screen:** the toolkit's usual cold open is a Claude-style composer that shows a product name, so every beat, including the cold open, is a plain Manim scene.
- **The gate:** RENDER-GATE.md is written by a real check script and read PASS (28 checks) before rendering. Its first version flagged cue words in the scene code as on-screen brand names, which they were not; I fixed the script to ignore them rather than the checks.
- **Layout:** the render gates caught labels outside the safe area, two left-aligned labels in the possibilities scene, and content crossing the left and right title-safe edges in the first two scenes. All fixed and re-rendered. One 9:16 render also crashed when I ran both 4K renders at once; I ran them one after the other.
- **A logic slip:** in the holiday-ad scene I first drew the "recall" bar below the average line, which contradicts "above average"; both bars now run past it.

## What Claude contributed, and what Agrima decided

- Claude: the beat sheet and narration from the article, 15 scenes in each format timed to the voice, the checks, the paperwork and the fixes above.
- Agrima: the article, the beats and windows, the voice and tone, the sources note, the generated-visuals-only rule, and the labeling of opinion. Accepted as written.

## What is understood, and what is still open

- The figures and claims are the article's; none was re-checked against the original sources.
- Company-reported figures (the cost claim, Meta's results, AI dubbing) are flagged on screen and aloud; the comfort bars are schematic, not data.
- The 9:16 is the full 4:00, so it is over the 3:00 Shorts cap (upload as a regular vertical video). "Captions" are on-screen labels, not subtitles.
- The frame check lists "content fills too little of the screen" notes (2 on the 16:9, 8 on the 9:16); accepted since there are no blocking defects (BLOCKER=0).
- Not pushed to GitHub yet.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
