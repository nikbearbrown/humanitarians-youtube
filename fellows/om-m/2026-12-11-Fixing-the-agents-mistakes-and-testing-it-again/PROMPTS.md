# PROMPTS — fixing-the-agents-mistakes-and-testing-it-again

AI Debt Tracker, week 9. GATE F expects beat-prefixed prompts for every **open slot** — a
beat whose picture has to be sourced or generated rather than drawn by the build.

## There are no open slots in this reel

All twelve beats resolve to a rendered Remotion composition. There are no slates, no
stills to source, no AI video beats and nothing to prompt for.

| Kind of open slot | Count | Why |
|---|---|---|
| Slates awaiting a picture | 0 | every beat carries a `shot.remotion.pattern` and all 24 renders reported `ok:` |
| Stock / archive stills | 0 | nothing in this reel is photographic |
| Smithsonian / pantry fetches | 0 | the week's evidence is numeric and is drawn, not photographed |
| Higgsfield AI video beats | 0 | Fellow Tier is free by default; no beat was offered to the optional path |
| Manim beats | 0 | `run.sh` reports "no Manim beats in this reel's beat sheet" |

**Spend on this reel is `$0.00`.** Kokoro, Remotion and ffmpeg all run locally.

## Why the four PNGs in this folder are not slots

`adt-w9-fixes.png`, `adt-w9-dev.png`, `adt-w9-test.png` and `adt-w9-gains.png` (and their
SVGs) are the author's own saved figures. They are **reference** — the numbers in
`figdata.json` were transcribed and re-derived from them — and are deliberately **not**
slotted as media. Every body beat rebuilds its figure as a native animated scene, because
a still of a chart cannot reveal in time with the narration, cannot re-time itself when a
beat is re-voiced, and cannot be re-laid out for the 9:16 cut. Lifting them in would also
put a second, differently-styled type system on screen.

## The two prompts the reel itself contains

These are not build prompts; they are **content** — the text typed into the Claude composer
on screen, injected from `build_beat_sheet.py` and spoken over.

**B00 · cold open.** The ask that frames the week, landing ANSWERED with three output
lines: what was fixed, the gain that is shown, and the floor it still sits under.

> Sort every mistake version one still makes by its cause. Fix the top causes on the
> practice data only. Then freeze it, and run the held-back four hundred quarters exactly
> once — and tell me what the fix cost as well as what it won.

**B10 · handoff.** The prompt the viewer is meant to run, left unanswered.

> Before I fix anything: classify every failure my system still makes by its cause, by
> code, and show me the counts. Then let me fix only the top causes, on development data.
> Freeze it, run my held-back test set once, and report what the fix COST as well as what
> it won — both with intervals.

## If a future rebuild does open a slot

Prefix the prompt with its beat id (`B04: …`), record which of the three Higgsfield
outcomes applied, and re-run `./art todo <reel>` so the beat ledger carries it. A beat that
falls back to the free path is logged, not failed.
