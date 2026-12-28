# SHOTLIST — hai-research-proposal

**No open slots.** Every beat is a reel-local STILL drawn by `make_cards.py`
(Pillow + the toolkit's bundled EB Garamond), held for the full beat (`shot.motion: hold`). B06A and B07A were inserted after B06 and B07 without renumbering. The toolkit only requires unique IDs matching `[A-Z][A-Z0-9_]*`, and playback follows list order.
There is no `pantry/`, no Remotion, no Manim, and no captured media.

| Beat | Act | Visual | On-screen text | Status |
|---|---|---|---|---|
| B00 | cold open | `media/B00.png` (text card) | When LLM hallucination checks actually work / Nilay R. · Research proposal · Humanitarians AI | drawn |
| B01 | problem | `media/B01.png` (text card) | One accuracy number hides which errors a detector misses | drawn |
| B02 | prior work | `media/B02.png` (text card) | Aegis: paraphrase-consistency check | drawn |
| B03 | prior work | `media/B03.png` (text card) | Pilot: catches fabricated-premise prompts | drawn |
| B04 | prior work | `media/B04.png` (text card) | Early signs: doesn't transfer to ordinary factual errors | drawn |
| B05 | audit | `media/B05.png` (text card) | My audit: labels measured the prompt, not the response | drawn |
| B06 | proposal | `media/B06.png` (pipeline diagram) | Next: source-grounded, claim-level verification | drawn |
| B06A | worked example | `media/B06A.png` (worked-example card) | Illustrative example: passage, answer, 3 claim → verdict rows | drawn |
| B07 | proposal | `media/B07.png` (text card) | Labels on the response · Compare both checks on the same data | drawn |
| B07A | study design | `media/B07A.png` (study-table card) | What the study fills in: 3×2 table, one 'pilot signal' cell, rest '?'; footer 'Hypotheses, not results' | drawn |
| B08 | plan | `media/B08.png` (schedule card) | Four rows (Wk1 Reproduce · Wk2 Baseline · Wk3 Compare · Wk4 Write-up), each with its deliverable; footer "Every week: repo update + Brutalist progress video" | drawn |
| B09 | fit | `media/B09.png` (text card) | Fit: Medhavy if there's room · otherwise a standalone check for Popper | drawn |
| B10 | outro | `media/B10.png` (text card) | Sources, fact-check, and limitations in the repo | drawn |

## Constraints honoured

- Landscape 16:9 only. No Short and no vertical cut.
- All ink stays inside title-safe (x 96–1824, y 54–1026). The smallest text (the B00 AI-voice line) is 40 px at 1080p, above GATE T's 1.9% floor.
- Each card declares `qc.sparse_by_design` with a reason. This waives only Gate V's underfill and clustered checks; edge-bleed and contrast are still enforced.
