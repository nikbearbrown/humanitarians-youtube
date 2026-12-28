# FACTCHECK — fixing-the-agents-mistakes-and-testing-it-again · 9:16

The portrait cut makes **exactly the same claims, from exactly the same numbers**, as the
16:9 master. Its beat sheet is derived from the landscape sheet by `make_vertical.py`,
which changes three things and copies everything else byte for byte:

- `metadata.aspect_ratio` 16:9 → 9:16
- `metadata.slug` gains a `-916` suffix so the two masters never collide
- `shot.remotion.pattern` `<pattern>` → `<pattern>916`

Narration text, measured durations and **every prop** — which is to say every figure on
every frame — are carried across unchanged. The narration mp3s are copied, not
regenerated, so the two cuts are literally the same edit and no number can differ between
them.

**The authority for every claim is therefore `../FACTCHECK.md`, all 34 rows.** Nothing is
restated here, because a second copy of the numbers is a second thing that can fall out of
step with the source.

## What this cut has to be checked for separately

Not the figures — the layout. A portrait frame is narrower, and the defects it produces are
its own:

| Check | Why it is portrait-specific | Result |
|---|---|---|
| B04's two intervals clear the dashed zero rule | the plot is 955px wide instead of 1825 | verified by eye at 4K |
| B04's range strings stay inside the frame | the positive side is ~340px; a nowrap string ran off the right edge in the first cut | fixed, then verified |
| B06's cause brackets stay inside the frame | beside the bars they ran off the right edge | moved below the chart |
| B05's two verdict chips still read differently | chips stretched to full width inside a flex column | fixed with `alignSelf` |
| B08 is legible at all | it is the densest foot in the reel | read first, before the landscape cut |
| no beat is underfilled | a 1920px-tall column spreads content further than a 1080px one | B07's card absorbs the slack; B08's blocks claim height |

See `../CHECKS-REPORT.md` §5 for the eight layout defects found by reading frames, and
`SHOTLIST.md` here for what each beat re-lays out.
