# SHOTLIST — Seven Versions, One Loon

Thirteen beats, two deliverables (16:9 and the full-length 9:16), **no open slots**.
Six are registered Remotion compositions; seven (B01–B03, B05–B07, B09) are image
plates of Gavia's own screens built by `make_plates.py`.

| Beat | Act | Lane | Asset | Motion | In 9:16? |
|---|---|---|---|---|---|
| B00 | ASK | remotion | `ClaudeComposerAsk` | illustrate | yes → `ClaudeComposerAsk916` |
| B01 | SEVEN FRONT PAGES | app screens | `make_plates.py` · flip (7) | cross-fade per release + 2% push | yes → `pantry/B01-916.mp4` |
| B02 | 0.1.0 | app screens | `make_plates.py` · pair | staged reveal + 2% push | yes → `pantry/B02-916.mp4` |
| B03 | 0.2.0 | app screens | `make_plates.py` · hero+2 | staged reveal + 2% push | yes → `pantry/B03-916.mp4` |
| B04 | ABOUT HALF | remotion | `TypesetMath` (2 rows) | illustrate | yes → `TypesetMath916` |
| B05 | 0.3.0 + 0.3.1 | real app frames | `make_plates.py` · flip (2) | cross-fade on cue + 2% push | yes → `pantry/B05-916.mp4` |
| B06 | 0.4.0 | real app screenshots | `make_plates.py` · frame+tile | staged reveal + 2% push | yes → `pantry/B06-916.mp4` |
| B07 | 0.5.0 | real app screenshots | `make_plates.py` · pair | staged reveal + 2% push | yes → `pantry/B07-916.mp4` |
| B08 | ONE LOON | remotion | `ExecutedData` (table, 3 rows) | illustrate | yes → `ExecutedData916` |
| B09 | 0.6.0 | app screens + icons | `make_plates.py` · hero+2 | staged reveal + 2% push | yes → `pantry/B09-916.mp4` |
| B10 | VERDICT | remotion | `ClaudeVerdictArtifact` | illustrate | yes → `ClaudeVerdictArtifact916` |
| B11 | HANDOFF | remotion | `ClaudeComposerAsk` | illustrate | yes → `ClaudeComposerAsk916` |
| B12 | OUTRO | remotion | `LogoOutro` | illustrate | yes → `LogoOutro916` |

Images, captions, credits and cue words are in `build_beats.py`; provenance per
file in `images/src/<slug>.json` (written by `evidence/collect_images.py`) and
SOURCES.md. Every image is scaled whole and outlined; nothing is generated.

**Ordering hazard:** never edit the sheet (or run `build_beats.py`) while
`remotion_scenes.py` is rendering.
