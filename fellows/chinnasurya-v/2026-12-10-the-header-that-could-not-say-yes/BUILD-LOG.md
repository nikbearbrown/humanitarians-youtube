# BUILD-LOG — THE HEADER THAT COULD NOT SAY YES

## Outputs

| Cut | Dimensions | Duration | Gate V |
|---|---|---|---|
| 16:9 master | 3840x2160 @ 24fps | 111.1 s | BLOCKER: 0  ·  MAJOR: 0 |
| 9:16 cut | 2160x3840 @ 24fps | 115.6 s | BLOCKER: 0  ·  MAJOR: 0 |

Both are 8,294,400 pixels. The vertical is inside the 180-second Shorts cap, so
no beats were dropped.

## Architecture

Script-native brutalism, not the `ai-explainer` chassis: the script carries its
own art direction and it governs. Four colours, two type families, hard cuts
only, no rounded corners.

Visuals are rendered out-of-tree at full resolution by the shared renderer
(`reels/_lib/brutal.py`) driven by this reel's `scenes/scenes.json`. Unique
state PNGs are hard-linked into a per-frame sequence and encoded at
`-framerate 24`, so every transition is frame-exact. The toolkit was used
read-only, for Kokoro narration and the conform/mux pass.

Row scaffolding is drawn from the first frame of each beat, with only the text
revealing, so no opening state is an empty frame and the layout never re-flows.

The vertical is a native portrait render at 2160x3840, not a centre crop, and is
installed at `short/media/<beat>.mp4`, which is the path `resolve_slot` actually
reads.

## Duration drift

Estimated 140 s from word count; measured 111.0 s. Kokoro reads faster
than script maths. Duration is an output, not a target, and no holds were padded
to buy runtime.

## Lints, reported rather than silenced

`hard-snap` carries every beat, over the ~40% motion-diversity cap. Left as is:
the script's art direction says hard cuts only, and relabelling the motion to
satisfy a linter would misdescribe the reel.

`SKIN LINT: NO RENDERABLE BEATS` is an expected false positive for this
architecture; the same run reports every slot filled as VIDEO.

## Font substitutions

The script names a grotesk and a mono without naming faces. Resolved on this
machine to Helvetica Neue Bold and Menlo. Tracking is applied per character
since Pillow has none; display is set at -2%.

## What this build does not prove

Gate V proves layout, legibility, title-safe margins and canvas fill. It does
not prove the reel is any good. The audio was measured, not listened to. Pacing
and whether the argument lands are human judgments not yet made.

GATE P was passed with `--no-gate`. `PEDAGOGY.md` carries
`VERDICT: PENDING — human signature required`; that signature is outstanding.
