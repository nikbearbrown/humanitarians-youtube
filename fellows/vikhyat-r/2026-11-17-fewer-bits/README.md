# Fewer Bits, Smaller Models — Vikhyat R

Explain affine quantization, simulated quantization in training, and one explicitly scoped MobileNet SSD COCO latency/accuracy comparison from Table 4.4.

12 beats · 1:52.58 (16:9) / 1:52.58 (9:16) · @HumanitariansAI · delivered 3840×2160 and 2160×3840.

Narration: AI voice, local Kokoro am_onyx, disclosed on the outro card.

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** why use fewer bits inside a neural network?

**What I built.** A word-synced twelve-beat explainer with original Manim diagrams, a registered Composer opener, and separately composed landscape and portrait layouts.

**Observed result.** Both masters passed native-4K, timing, clean-master visual QC and narrated-opening checks. Every beat in both ratios was reviewed visually; all eleven narrated clips were transcribed and compared.

## Human and AI work

**My decisions:** Vikhyat selected these two topics, waived further source verification, and authorized end-to-end production without an audio checkpoint.

**AI tools:** Codex for source notes, narration, Manim code, pipeline operation and verification. Kokoro am_onyx generated the narration locally and free. No generative images or video; no copied paper figures.

**What I rejected or corrected:** Enlarged the real MathTex formula and removed its duplicate; made the parentheses audible; corrected half depth to half width; explained integer circuits and shortened repetition. Omitted third-party shortcut anecdotes, unscoped performance claims and any data-center energy connection.

## Files

| File | Role |
|---|---|
| FACTCHECK.md | Source ledger with the user's verification waiver disclosed |
| SCRIPT.md | Current narration, measured durations and exact word cues |
| SHOTLIST.md / PROMPTS.md | Beat order and layout record |
| beat_sheet.json | Audio-based build clock and build stamp |
| scenes.py / vertical/scenes.py | Generated native layouts |
| make_vertical.py / render_remotion_win.py | Local Windows and portrait helpers |
| FRICTIONAL.md | Append-only decisions, failures, corrections and by-eye record |
| _qc/voice-review.json | Current transcription comparisons |
| _qc/master-leadin.json | Every beat's actual master opening measurement; silent outro distinguished |
| _qc/final-verification.json / master-contact.png | Measured results and inspected contact sheet, per ratio |

## Reproduce

Generator: tools/reels_nov17.py. Bodies: tools/body_shortcut.py and tools/body_bits.py, generated from tools/nov17_shapes.py and the round's diagrams. Edit the generator/body helpers, then reassemble; never hand-edit either generated scenes.py.

Follow HANDOFF sections 8–12 in Git Bash with the prescribed PATH, UTF-8, MiKTeX and ART_NO_DRAWTEXT environment. Keep ART_QC=1 and ART_STRICT=1. Audio and alignment precede scene checks. Run precheck until ALL CLEAR in both ratios, inspect every cue, compare transcription, then use one pipeline_seq.sh chain with explicit :land and :portrait suffixes. Never overlap 4K builds or start them while MLB jobs are active. Do not commit, push, upload or edit the toolkit.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.6×, 4.7× | 4.9×, 5.1× |
| Gate V on the clean master | pass: 0 BLOCKER / 0 MAJOR | pass: 0 BLOCKER / 0 MAJOR |
| Every cue on its word, every scene its exact length | 30 cues, 0 late; exact at 24 fps | 30 cues, 0 late; exact at 24 fps |
| No narrated beat opens on a blank frame | yes; least ink at 0.35 s: 0.39% | yes; least ink at 0.35 s: 0.65% |
| Outro handle | @HumanitariansAI; AI-voice disclosure checked | @HumanitariansAI; AI-voice disclosure checked |

The four-master chain ran sequentially. The reported detail ratios come from ten actual-file frames. Native preview review covered every cue end and both outros; Composer openings were inspected at 0.35 s, 50% and 85%. Final master contact sheets were inspected. The quantization formula was additionally inspected in the full-4K masters in both ratios.

## Known deviations

1. Source verification was waived by the user. Jacob uses the official CVPR 2018 PDF. Storage payload arithmetic is distinguished from measured file-size or speed claims.
2. The portrait review cut failed Gate V, as recorded in the build log and the documented review-cut exception. The delivered clean master has no review labels and passes with zero blockers and zero majors.
3. Ten of twelve beats are classified as graphics (83%), above the toolkit's roughly 40% advisory cap, deliberately keeping original diagram code in this workspace. The silent outro is a separate hold, also rendered with Manim. The warning was retained, not weakened.
4. Remotion uses the house Windows shim. Portrait channel captions are omitted; the outro carries the handle and AI-voice disclosure. Portrait opener segments are shortened; full titles remain on the outros.
5. Conceptual drawings and icons are labelled illustrative. Benchmark bars are original redraws from the cited table.
6. Stock portrait derivation records its initial missing-parent-media state. The exact pending native-Manim slots were validated, then original portrait scenes were rendered and passed all production gates; that historical planning record was not falsified.
7. The silent B11 fade can read 0.00% at 0.35 s. All eleven narrated openings are positive, as HANDOFF requires. Full per-beat results are retained.

## Delivery

| Ratio | Master | Receipt |
|---|---|---|
| 16:9 | C:\Users\vikhy\Claude\brutalist-renders\2026-11-17\Vikhyat_Raghumanda_hai-fewer-bits.mp4 | C:\Users\vikhy\Claude\brutalist-renders\2026-11-17\hai-fewer-bits.verified.json |
| 9:16 | C:\Users\vikhy\Claude\brutalist-renders\2026-11-17\Vikhyat_Raghumanda_hai-fewer-bits-vertical.mp4 | C:\Users\vikhy\Claude\brutalist-renders\2026-11-17\hai-fewer-bits-vertical.verified.json |

Receipt output paths were updated after filing. Master SHA-256 and every recorded input SHA-256 were checked. The date folder contains exactly four masters and four receipts; uploads remain Vikhyat's task.
