# CHECKS-REPORT — weekly-recap-jobs-changing

## Chassis

User asked for a "CLI Explainer" (about 3 minutes, no longer). Built on the
`cli-explainer` spine: B00 cold open with intro → ASK → CODE → OUTPUT (x4 parts) → CHANGE →
CODE → OUTPUT → closing line → HANDOFF → OUTRO, matching `weekly-recap-we-ask` and the
earlier recaps. The PROBLEM beat of the earlier recaps is dropped so the recap stays well
inside the 3-minute limit; the intro, the checklist idea and the four parts are all still
there. Total 153.1 s (2:33). The 16:9 carries the required revision cycle; the 9:16 keeps
every beat.

## Disclosed deviations

1. **Voice/branding** — af_bella (Kokoro) + @HumanitariansAI instead of the skill's
   default voice/handle; this was the user's request.
2. **Register** — professional, polite, simple (user request), not the Teardown
   register; no overhyping.
3. **Pacing** — the brief asked for about 30 to 40 seconds per part. Measured: writing
   40.3 s, video production 21.6 s, weekly meeting and Homes of Hope 24.4 s, organization
   9.5 s. The writing part uses its full allotment; the others are shorter because the
   user's own summaries are short (the organization part is two sentences), and padding
   them to 30 seconds would have made the recap feel padded, which the user's revision
   prompt warns against. The whole recap is under the limit.
4. **Parts three and four** — the user's four parts were: writing, video production,
   weekly meeting with Homes of Hope, and organization (GitHub). Homes of Hope is covered
   inside part three, as the brief asks, with no detail beyond "we reviewed the progress".
5. **Output beat is four beats** — the "run" output is split into one beat per part
   (B03–B06) so each part has the screen to itself and the narration does not move too
   fast; all four are Manim SHOW beats timed to the audio.
6. **Revision** — v1 → v2 adds a status to each part (published, produced, attended,
   pushed) and prints a count ("4 of 4 parts done"), so the update is honest about what is
   done.
7. **Pipeline** — run.sh / compile.py / static_scene_check.py /
   manim_layout_audit.py / final_frame_check.py, as on every reel this session.
8. **Visuals** — all generated; no footage, no photos of children or real people, no
   real platform or company logos (user instruction). The Homes of Hope progress graphic is
   a blank checklist: it carries the user's label but no data.
9. **Self-reported claims** — every item is the user's own account; see FACTCHECK.md. The
   GitHub push in particular could not be confirmed by this toolkit.

## PROOF GATE

13 beats classify SHOW (Manim beats name their on-screen artifact in `visual_intent`) or
CARD/CODE bookends (Remotion composer/code/outro). Arc: framework ✓ (the four-part
checklist in B00/B01) · worked example ✓ (B03–B06, one per part) · falsifiability ✓
(B07–B09: the status revision shows what is done) · scaffolded viewer task ✓ (B11 handoff
prompt) · four bookends ✓ · no-source-no-verdict ✓ (FACTCHECK.md: all items are the user's
self-report; no outside statistics are used).

## GATE A / GATE B (before any pipeline run)

GATE A: zero ERROR on all six scenes (B10 WARN: text-only, expected). GATE B: all six
CLEAN in 16:9 and in 9:16. Fixes found by the gates and by viewing preview frames: the
shared helper block was missing the `reveal` function (the first gate run on B05 errored);
in 16:9, the "progress reviewed" chip overlapped the checklist title (moved to the card's
lower right), the part-three heading touched the calendar and the checklist card (both moved
down), and the part-one takeaway chip touched the article card (moved down); in 9:16, the
part-four tags ran past the bottom safe edge (re-spaced).

## GATE V (frame check on the compiled cut)

16:9: BLOCKER=0, MAJOR=5 ("content fills too little of the screen" notes on the lighter
frames; accepted, since nothing is clipped or overlapping). 3840x2160, 153.1 s (2:33).

9:16: BLOCKER=0, MAJOR=9 (the same underfill notes); 2160x3840, 157.6 s (2:37) including a
4.5 s silent end card, all 13 beats kept. One viewed-frame fix after the first render: the
part-one article card touched the "published" chip, so the card was moved down and that scene
re-rendered.
