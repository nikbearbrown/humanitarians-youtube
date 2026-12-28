# PROMPTS — running-the-agent-on-new-reports-and-preparing-the-launch

AI Debt Tracker, week 10. GATE F expects beat-prefixed prompts for every **open slot** — a beat
whose picture has to be sourced or generated rather than drawn by the build.

## There are no open slots in this reel

All ten beats resolve to a rendered Remotion composition. There are no slates, no stills to
source, no AI video beats and nothing to prompt for.

| Kind of open slot | Count | Why |
|---|---|---|
| Slates awaiting a picture | 0 | every beat carries a `shot.remotion.pattern` and all 20 renders reported `ok:` |
| Stock / archive stills | 0 | nothing in this reel is photographic |
| Smithsonian / pantry fetches | 0 | the week's evidence is numeric and is drawn, not photographed |
| Higgsfield AI video beats | 0 | Fellow Tier is free by default; no beat was offered to the optional path |
| Manim beats | 0 | no Manim beat in this reel's beat sheet |

**Spend on this reel is `$0.00`.** Kokoro, Remotion and ffmpeg all run locally.

## Why the four PNGs in this folder are not slots

`adt-w10-live.png`, `adt-w10-replay.png`, `adt-w10-amd.png` and `adt-w10-launch.png` (and their
SVGs) are the author's own saved figures. They are **reference** — the numbers in `figdata.json`
were transcribed and re-derived from them — and are deliberately **not** slotted as media. Every
body beat rebuilds its figure as a native animated scene, because a still of a chart cannot
reveal in time with the narration, cannot re-time itself when a beat is re-voiced, and cannot be
re-laid out for the 9:16 cut. Lifting them in would also put a second, differently-styled type
system on screen.

One of them would have been actively misleading as a still: `adt-w10-replay.png` draws the
recall bars, and this reel needs the **paired** differences with their own smaller denominators
(72 and 9) on the same frame as the claim. B03 is built for that and the figure is not.

## The two prompts the reel itself contains

These are not build prompts; they are **content** — the text typed into the Claude composer on
screen, injected from `build_beat_sheet.py` and spoken over.

**B00 · cold open.** The ask that frames the week, landing ANSWERED with five output lines: the
run record, the overall result, the AI-25 result with its interval and its n, the new bonds, and
the launch.

> Run the frozen agent on reports that appeared after the freeze, and grade it by code when the
> real numbers arrive. Then get it ready for someone else to run — and write down where it is
> still behind.

**B08 · handoff.** The prompt the viewer is meant to run, left unanswered.

> Take the group my agent wins on and the group it loses on. Tell me which one I chose, which one
> the world will hand me, and how many examples the winning interval actually rests on.

## If a future rebuild does open a slot

Prefix the prompt with its beat id (`B04: …`), record which of the three Higgsfield outcomes
applied, and re-run `./art todo <reel>` so the beat ledger carries it. A beat that falls back to
the free path is logged, not failed.
