# SHOTLIST — Click Every Button

Ten beats, both deliverables, **no open slots**. Seven Remotion compositions; three plates (B01, B03, B05)
built by `make_plates.py` from Gavia 0.7.0's own screens (real model output), the checklist's rows and
one diagram.

| Beat | Act | Lane | Asset | In 9:16? |
|---|---|---|---|---|
| B00 | ASK | remotion | `ClaudeComposerAsk` | → `ClaudeComposerAsk916` |
| B01 | THE TEST | images | `make_plates.py` · pair (app_home, checklist_rows_19-29) | → `pantry/B01-916.mp4` |
| B02 | THE COUNT | remotion | `ExecutedData` (table, 4 rows) | → `ExecutedData916` |
| B03 | WHAT WORKED | images | `make_plates.py` · stack2+1 (app_batch, app_calls, app_iris) | → `pantry/B03-916.mp4` |
| B04 | TICKED IS NOT PASSED | remotion | `TypesetMath` (2 rows) | → `TypesetMath916` |
| B05 | TWO FAILURES | images | `make_plates.py` · pair (app_drone_vegnet, storage_nest) | → `pantry/B05-916.mp4` |
| B06 | THE MACHINE HALF | remotion | `ExecutedData` (table, 4 rows) | → `ExecutedData916` |
| B07 | VERDICT | remotion | `ClaudeVerdictArtifact` | → `ClaudeVerdictArtifact916` |
| B08 | HANDOFF | remotion | `ClaudeComposerAsk` | → `ClaudeComposerAsk916` |
| B09 | OUTRO | remotion | `LogoOutro` | → `LogoOutro916` |

Image sources (sidecars in `images/src/`): `evidence/capture.py` + `crop_screens.py` (app screens),
`evidence/render_cards.py` (checklist rows, Issue #1 diagram, and the suite re-run terminal, which is
used in the slides only).
