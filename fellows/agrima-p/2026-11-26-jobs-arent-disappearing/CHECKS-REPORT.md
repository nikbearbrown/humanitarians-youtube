# CHECKS-REPORT — jobs-arent-disappearing

## Chassis

User asked for a "Deep Explainer" at exactly 4:00 with no footage. The toolkit's
`deep-explainer` skill targets 5–10 minutes and requires ~20–25% pantry/archival
stills — both conflict. Built on the `ai-explainer` chassis (cold open → presenter
intro → body → sources note → handoff → outro), matching `we-ask-the-ai-now`,
`real-art-new-light` and `foundation-search-research`. Disclosed in beat_sheet.json
metadata.note.

## Disclosed deviations

1. **Voice/branding** — af_bella (Kokoro) + @HumanitariansAI, per the user's request
   for the most natural-sounding female voice.
2. **Self-intro** — "Hi, I'm Agrima" lives in its own B00B beat (ai-explainer
   convention), which also serves as the one-breath summary.
3. **Register** — warm, simple, friendly; hopeful but fair, per the user's request, not
   the default Teardown register.
4. **Pacing** — the brief asked for about 25–30 seconds per numbered part. Measured:
   opening 18.5, big picture 27.5, KPMG groups 21.7 plus how they worked 27.2 (the
   third part is the heart of the piece, so it has two beats: 48.9 s together), experts
   22.5, workers and employers 27.7, skills we stop using 19.4, what to do 20.1, closing
   21.0. The KPMG part runs well over its 25–30 s so that the three groups and what set
   them apart each get the screen to themselves; the other parts run at or under, so
   that everything lands on 4:00 (239.3 s).
5. **Numbers on screen** — the article is number-heavy, so the user's crowding note was
   applied where a beat felt full: the sample sizes and industry counts, the full lists
   of roles and skills, and the survey window are on screen or dropped, not narrated.
   Every figure the user listed is still on a card with its source chip. The three KPMG
   groups, the 71% vs 38% gap and the 78 million net are the largest items on screen.
6. **Pipeline** — run.sh / compile.py / static_scene_check.py /
   manim_layout_audit.py / final_frame_check.py, as on every reel this session.
7. **No logos** — the World Economic Forum, KPMG, IBM and McCombs appear only as plain
   text; all people are generic figures.
8. **Narration trims** — 294.6 s first pass to 239.3 s; see FACTCHECK.md. Two
   attributions first trimmed ("which the authors call", "at least some") were restored
   after re-reading the article.
9. **Strikethrough** — the closing scene's "work is disappearing" first used a line
   through the text; the layout audit rejected a line over a label, so it is now a
   dim line with a small red cross beside it.
10. **9:16 cut** — the parent is over the 3:00 Shorts cap, so the short drops the cold
    open (B00), the opening illustration (B01), expert skills (B05) and skill erosion
    (B07): 11 beats, 179.3 s with a silent end card. The sources note still names only
    claims that remain in the cut (the illustration line is left off the card).

## PROOF GATE

All 14 beats classify SHOW (each Manim beat names its on-screen artifact in
`visual_intent`; composer/outro beats carry their prompts). Arc: framework ✓ (B03/B04, the
three groups and what sets them apart) · worked example ✓ (B01 the desk illustration, B08
the four ideas) · evidence ✓ (B02–B07, each figure sourced and labeled) · falsifiability /
caution ✓ (B02 employers' expectations, B04 one firm of early-career professionals, B05
opinions not rules, B06 IBM commissioned, B08 the author's own, B10 sources note, B01
illustration) · scaffolded viewer task ✓ (B11) · four bookends ✓ · no-source-no-verdict ✓
(every figure traced in FACTCHECK.md).

## GATE A / GATE B (before any pipeline run)

GATE A: zero ERROR; B00B WARN (text-only, expected). GATE B: all eleven landscape scenes and
all eight portrait scenes CLEAN after fixes found by the gates and by viewing preview
frames: B05's source chip ran past the right safe edge and the B06 and B08 titles ran
past the left edge (moved and resized); in B06 the caption touched the 71% label; in B07
two chips sat too close and the pencil needed to move up; in B08 the check marks overlapped
the longest rows (text narrowed); in the 9:16, the B02 skills heading touched its first chip,
the B03 subtitle touched the 50.1% label, and the B04 last card touched the closing banner.
The pipeline's own Gate B then rejected the strikethrough in B09 (item 9); fixed and
re-rendered.

## GATE V (frame check on the compiled cut)

16:9: the first compile found 6 blocking edge-bleed defects (the source chip in B02 and B06
and the "my own ideas" chip in B08 ran past the right title-safe edge). The chips were
narrowed and moved in (B05's near the edge too), the four scenes were re-rendered and the
cut recompiled: BLOCKER=0, MAJOR=5 ("content fills too little of the screen" notes on the
lighter frames; accepted, since nothing is clipped or overlapping). 3840x2160, 239.3 s.

9:16: BLOCKER=0, MAJOR=8 (the same underfill notes); 2160x3840, 179.3 s (2:59), including
a 4.5 s silent end card.
