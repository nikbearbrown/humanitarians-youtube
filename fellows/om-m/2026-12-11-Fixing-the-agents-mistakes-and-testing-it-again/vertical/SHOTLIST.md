# SHOTLIST — fixing-the-agents-mistakes-and-testing-it-again · 9:16

The portrait companion. Same edit, same narration, same numbers as the 16:9 master in the
parent folder — every beat re-renders from a `<pattern>916` composition, which is a
RE-LAYOUT and never a crop. The mp3s are copied from the landscape reel, not regenerated,
so no figure can differ between the two cuts.

**12 beats · 8 body · 0 slates · 3:18.6 · 24 fps · 2160×3840.**

| Beat | In | Dur | Act | Portrait composition |
|---|---|---|---|---|
| B00 | 0:00.0 | 16.85s | COLD OPEN | `ClaudeComposerAsk916` |
| B01 | 0:16.9 | 17.51s | FIVE CAUSES | `W9Fixes916` |
| B02 | 0:34.4 | 18.15s | PRACTICE DATA | `W9Dev916` |
| B03 | 0:52.5 | 16.13s | OPENED ONCE | `W9Freeze916` |
| B04 | 1:08.6 | 17.24s | UNSEEN DATA | `W9Test916` |
| B05 | 1:25.9 | 18.37s | WHERE IT HOLDS | `W9Groups916` |
| B06 | 1:44.2 | 16.38s | WHERE THE GAIN CAME FROM | `W9Gains916` |
| B07 | 2:00.6 | 18.88s | WHAT IT COST | `W9Scope916` |
| B08 | 2:19.5 | 17.32s | LIMITS | `W9Limits916` |
| B09 | 2:36.8 | 20.80s | VERDICT | `ClaudeVerdictArtifact916` |
| B10 | 2:57.6 | 15.59s | HANDOFF | `ClaudeComposerAsk916` |
| B11 | 3:13.2 | 5.35s | OUTRO | `ClaudeTitleOutro916` |

---

## What differs from the 16:9 cut

Type is sized off `U = min(width, height)`, which is 1080 in **both** orientations, so a
label is the same physical size in the two cuts and only the arrangement changes.

| Beat | Landscape | Portrait |
|---|---|---|
| B01 | `wrong → now` side by side | stacked, the arrow prefixed to `now` rather than alone on its own line |
| B03 | freeze and run panels side by side | stacked |
| B04 | band labels anchored either side of zero, inline range | same anchoring, but bounded by the frame and the reading on its own line — the nowrap range ran off the right edge |
| B05 | the two groups side by side | stacked, each group's bars centred in its own column |
| B06 | cause brackets drawn beside the bars | listed below the chart — beside it they ran off the right edge |
| B07 | sections stacked, card sized to content | the Hertz card absorbs the column's slack |
| B08 | pairs in two columns beside the gate box | pairs above the gate box, both claiming height |

## Open slots

None. See ../PROMPTS.md.
