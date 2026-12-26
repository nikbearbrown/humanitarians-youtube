# QC-VERIFY — ledger-recon-week-5

**Exact First, Then Fuzzy — Sprint 5** · @HumanitariansAI · verified 2026-12-17

## Master

| Field | Value |
|---|---|
| File | `ledger-recon-week-5.mp4` (this folder; copied from `brutalist.art/renders/`, identical SHA-256) |
| resolution | **3840x2160** |
| all_beats_4k | **true**: all 9 beat clips in `media/` probe at 3840x2160 (Remotion `--scale=2`, native, no upscale) |
| markers_clean | **true**: frames sampled at 10 s, 80 s, 100 s, 150 s and 184 s show no timecode and no beat labels (`_qc/master_sheet.png`) |
| gate_t | **pass** (`TYPECHECK.md`, 0 FAILs) |
| Duration | 188.04 s |
| Video | H.264, 24 fps |
| Audio | AAC; mean -27.1 dB, peak -3.4 dB (no clipping) |
| SHA-256 | `c92dff1843458ed87d5a81681586cc5cbb8ecf9c198b529429357c1e1f054d46` (matches `build-state.json`) |
| build-state | `ready` |
| Draft | approved by the author 2026-12-17 (`ledger-recon-week-5-slate.mp4`) |
| Upload | **not uploaded** (per request) |

## Beats

| Beat | Composition | Resolution |
|---|---|---|
| B00 | ClaudeComposerAsk | 3840x2160 |
| B01 | ClaudeComposerAsk | 3840x2160 |
| B02 | ClaudeComposerAsk | 3840x2160 |
| B03 | ClaudeCodeBeat (`int_exact_matches.sql`, largeText, language sql) | 3840x2160 |
| B04 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| B05 | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| BVDT | ClaudeVerdictArtifact (textScale 1.30) | 3840x2160 |
| BHTF | ClaudeComposerAsk | 3840x2160 |
| BOUT | HaiTitleOutro (@HumanitariansAI; light polarity, seeded by slug) | 3840x2160 |

## Changes from the supplied beat sheet

- B03: the simplified SQL (`JOIN ... ON s.id = g.id ...`) replaced with the project's real `dbt/models/matching/int_exact_matches.sql`, reformatted to 11 lines so it fits the card (the first render at 16 lines was cut off at the bottom and labelled PYTHON; re-rendered with `language: sql`). The excerpt was run in SQLite on a 6-entry test ledger: it matches only the true pairs; a duplicate posting, a wrong-account entry, a one-cent-off amount and a lost txn id stay unmatched. Narration unchanged.
- B04–B05: ClaudeCodeBeat → ClaudeVerdictArtifact with the same words (prose in a code card, GATE T §8.12).
- BVDT: `textScale: 1.30`.
- BOUT: ClaudeTitleOutro → HaiTitleOutro (title + slug). The supplied subline is not displayed.
- Draft-only Gate V: 18 `edge-bleed` flags, all at the top-right review timecode box; absent from this master.
- Lint note (advisory): "OUTRO LAW wants ClaudeTitleOutro". The @HumanitariansAI outro was explicitly requested.

## Build notes

- Audio: Kokoro `am_onyx`, run with Anaconda `python3` and `PYTHONUTF8=1` (Windows' default cp1252 encoding crashes the pronunciation loader).
- The first redraft compile was stopped by Claude Code for low system memory (the 4K encode uses 3–5 GB); it was re-run and completed.
