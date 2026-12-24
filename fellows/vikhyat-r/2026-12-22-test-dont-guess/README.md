# Test, Don’t Guess — Vikhyat R

An explainer of YouTube's official title/thumbnail A/B testing guidance: the same video, concurrent alternatives, watch time beyond clicks, uncertainty, eligibility and edits. Original qualitative diagrams describe the tool; they report no channel experiment or promised growth.

12 beats · 1:44 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: local free Kokoro `am_onyx` (AI voice, disclosed on the outro).

Source only. The rendered masters are not in this repo. This working source/evidence round is external to all three protected trees; delivered masters and receipts are filed separately, outside this repository.

## This week's contribution

**Question.** How can a creator compare a video's title and thumbnail without mistaking clicks or an unclear result for a universal winner?

**What I built.** Twelve beats, original Manim diagrams, a registered Composer opener, independently composed native landscape/portrait, word-synced narration and a disclosed silent outro.

**Observed result.** The official guide allows up to three alternatives and says a test may take up to two weeks; watch time and uncertainty matter. The finished artifact passes the measured checks below in both ratios. The illustrative options are not experimental results.

## Human and AI work

**My decisions:** Vikhyat selected the topic, Test, Don’t Guess, and requested the complete overnight workflow with all protected repositories unchanged. Voice/register and gates follow HANDOFF.md.

**AI tools:** Codex for primary-source research, FACTCHECK, script, original scene code, rendering and verification; local free Kokoro narration and local unprompted Whisper transcription. Manim/Remotion render code-authored vectors; no generative image or video service was used.

**What I rejected or corrected:** unsupported growth promises and ranking weights; an inherited unverified model digit; misleading tick imagery; small/fallback typography, wrapping and safe-area collisions; Windows/helper resource issues; and a native-detail result below the unchanged requirement. No narration was reworded. Every repair and independent decision is recorded in FRICTIONAL.md and the full round report.

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | Twelve beats, exact narration clock, source/engine provenance |
| `SCRIPT.md` | Spoken words, screen labels, cue anchors and portrait plan |
| `FACTCHECK.md` | Official primary URLs, claim locators, every content number and cuts |
| `scenes.py` | Generated Manim scenes and word clock; edit the generator/body instead |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | Independently composed native portrait version |
| `mp3/`, `mp3/words.json` | Local Kokoro narration and actual word alignment |
| `media/B00.mp4` | Current registered native Remotion opener |
| `SHOTLIST.md`, `PROMPTS.md` | Per-beat work order and provenance |
| `_qc/`, `vertical/_qc/`, `TYPECHECK.md` | Current strict checks and hash-bound actual reviews |
| `FRICTIONAL.md` | Append-only decisions, failures, repairs and recoveries |
| `../../tools/reels_dec22.py`, `../../tools/body_dec22.py` | Single truth and original vector diagrams |
| `../../DELIVERY_REPORT.md` | Four delivered paths, measured table and full round decisions |

## Reproduce

Use the external round's `env.sh`; keep both toolkit generations and the original project read-only. A new revision needs a fresh external round and updated absolute W/REEL paths before rebuilding, so delivered receipt inputs remain intact.

Commands used in this method: `tools/reels_dec22.py --sheets`; `audio_sequence.sh` (default-speed local Kokoro and original alignment); `prepare_layout.py <slug>` / `tools/assemble_dec22.py` and `tools/make_vertical.py <absolute-reel-path>`; `precheck_fidelity_reel.sh <slug>` for the complete original strict scene checks; `archive_prechecks.py` and `review_frames.py`; actual unprompted ASR comparison and every cue/outro phase inspection; `guard_build.py`; `native_openers.py` with actual native opener frame review; then `build_sequence.sh` for one sequential4K chain. Current unchanged opener/audio hashes may be reused only while their review evidence remains current. `record_visual_review.py` and `record_master_contact.py` record actual inspection; they are never substitutes for looking.

After actual master contact/end-frame review: `tools/file_nov23.py <actual-NY-date>`, `verify_delivery.py <date>`, standalone `snapshot.py after`, and `finish_delivery.py <date>`. Original gates stay at default strictness; `ART_QC=1`, `ART_STRICT=1`. Manim0.20.1 and the user-approved main-branch Remotion4.0.535 were used. All heavy4K jobs run one at a time.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 5.1×, 7.1× | 5.1×, 6.9× |
| Gate V on the clean master | pass; 0 blockers, 0 majors | pass; 0 blockers, 0 majors |
| Every cue on its word, every scene its exact length | 30 cues, 0 late; exact at 24fps | 30 cues, 0 late; exact at 24fps |
| No narrated beat opens on a blank frame | yes; minimum ink at 0.35s: 0.34% | yes; minimum ink at 0.35s: 1.00% |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |
| Gate T, output frame rate, audio, pixel shape | pass;24fps;AAC;default square (SAR unspecified) | pass;24fps;AAC;default square (SAR unspecified) |

The intentionally silent seven-second outro is reported separately from narrated blank-opening checks. All current cue/outro phase strips, native opener frames and actual master contacts/endings were inspected. The filed masters, all receipts and all48 native beat inputs across this pair were rechecked after filing.

| Reel / ratio | Runtime | Dimensions | Native-detail min / median | Cues / late | Gate V | Blank narrated openings |
|---|---:|---|---|---|---|---|
| Test, Don’t Guess · 16:9 | 103.958s | 3840×2160 | 5.1× / 7.1× | 30 / 0 | pass: 0 blockers, 0 majors | Pass; minimum ink 0.34% |
| Test, Don’t Guess · 9:16 | 103.958s | 2160×3840 | 5.1× / 6.9× | 30 / 0 | pass: 0 blockers, 0 majors | Pass; minimum ink 1.00% |

## Known deviations

1. **Portrait review cut:** the original burned-in beat labels cross the bottom safe edge, the expressly accepted review-only case in HANDOFF section10. The diagnostic failure is preserved and disclosed; every clean master independently passes original strict Gate T and Gate V with zero blockers/majors. No clean-master exception is used.
2. **Ten of twelve beats are diagram beats (83.3%)**, plus a Manim outro and registered Remotion opener. This exceeds the toolkit's roughly40% advisory graphics mix; the deliberate choice keeps this stepwise explanation in original vector code in the external round. Gate L passed unchanged.
3. **Windows Remotion adapter:** `render_registered.py` / `render_remotion_win.py` invoke the current original registered components through the actual Node CLI, with external browser/cache/output paths and original provenance checks. The user explicitly selected the main-branch version.
4. **Portrait channel caption:** the handle is on the outro; the burned-in portrait channel caption is omitted to respect the original safe area.
5. **Opener segment title:** Test uses “Test the Packaging”; Search uses its full title. Each outro shows the full reel title.
6. **All nondata diagrams are labelled illustrative.** No empirical channel results, invented ranking weights or uplift, people, equations or computable toy dataset are presented. The corresponding Bear/math/executable-content rules require no fabricated examples.
7. **Native vector fidelity:** simple card outlines are aligned to the native pixel grid; own Manim intermediates are lossless444 CRF0. Original upstream clipCRF12/finalCRF16 and all gates are unchanged. The rejected first detail result and full repair history are in FRICTIONAL.md.
8. **Source location:** the original project remains read-only; this round's source, caches and working evidence are external. Only the four masters and four receipts are filed in the dated delivery folder.

No protected repository changes, uploads, commits or pushes.
