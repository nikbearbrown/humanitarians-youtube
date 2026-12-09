# When Bigger Gets Better Again

How test error can fall again beyond the interpolation threshold in the paper’s experiments, and why fitting choice and experimental setup matter.

12 beats · 1:56.42 · @HumanitariansAI · delivered 3840×2160 and 2160×3840 on 2026-12-02.

Source only. The rendered masters are not in this source workspace. Existing repositories were read-only; this round is isolated in `C:\Users\vikhy\Claude\hai-render-work\2026-12-02`.

## This week's contribution

Question: How test error can fall again beyond the interpolation threshold in the paper’s experiments, and why fitting choice and experimental setup matter.

What I built: a twelve-beat explainer with a Composer opener, ten original Manim explanation scenes, and a silent seven-second outro. Landscape and portrait are separate compositions.

Observed result: both native 4K files passed the strict production gates, cue/length checks, narrated-opening checks and actual-file measurements below. Every beat was inspected at cue phases in both ratios; actual-master contact sheets were also reviewed. No claim that every continuous video frame was watched.

Primary source: Belkin, Hsu, Ma & Mandal, PNAS 2019. [Author-hosted primary PDF](https://www.cs.columbia.edu/~djhsu/papers/biasvariance-pnas.pdf), numbered pages 1 of 6–6 of 6.

## Human and AI work

My decisions: Vikhyat selected topics 5 and 7, authorized end-to-end production, required both repositories remain unaffected, and retained the source-verification waiver. Codex chose the mechanism-focused story, original illustrative diagrams, explicit limits and short portrait opener titles. Full decision and correction history is in FRICTIONAL.md.

AI tools: Codex for primary-text support notes, script, code, checks and build; local free Kokoro am_onyx for narration; local Whisper for unprompted transcript comparison. No generative image or video service. All explanatory drawings are original Manim and labelled illustrative.

What I rejected or corrected: empirical performance numbers without full context, universal claims, ambiguous narration, mismatched icons and crowded portrait footers/headings. See FRICTIONAL.md for every by-eye correction and narration rewording.

## Files

| File | Purpose |
|---|---|
| FACTCHECK.md | Beat-by-beat primary-text support, numerical scope and cuts |
| SCRIPT.md / SHOTLIST.md / PROMPTS.md | Measured narration and visual plan |
| scenes.py / vertical/scenes.py | Generated native layouts |
| beat_sheet.json / mp3/ | Timing, narration and alignment |
| _qc/ / vertical/_qc/ | Actual measurements, gate reports, cue-phase and master-contact review records |
| FRICTIONAL.md | Append-only choices, failures and fixes |

## Reproduce

Use Git Bash, source `C:\Users\vikhy\Claude\hai-render-work\2026-12-02/env.sh`, then use tools/reels_dec02.py and tools/assemble_dec02.py for the single-source generator and scenes. Derive portrait with tools/make_vertical.py. Precheck every affected scene at unchanged strictness; renew actual voice and visual review evidence before guard_build.py. build.sh runs the four explicit specs sequentially with the original read-only toolkit. Do not rerun a heavy chain concurrently. Completed masters were moved to the delivery folder, so ordinary source rerenders do not recreate a delivery without verification and filing.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.60×, 4.60× | 5.00×, 5.00× |
| Gate V on the clean master | pass: 0 blockers, 0 majors | pass: 0 blockers, 0 majors |
| Every cue on its word, every scene its exact length | 30 cues; 0 late; exact at 24 fps | 30 cues; 0 late; exact at 24 fps |
| No narrated beat opens on a blank frame | Pass; minimum 0.48% ink at +0.35 s | Pass; minimum 1.04% ink at +0.35 s |
| Outro handle | @HumanitariansAI + AI-voice disclosure, checked by eye | @HumanitariansAI + AI-voice disclosure, checked by eye |


Exact measured runtime: 16:9 116.41666666666666 s; 9:16 116.41666666666666 s.

Both source layouts and all narrated beats were checked at cue phases; full-size opener late frames were inspected. Current audio transcripts match in sound and meaning. Master contact sheets were reviewed after rendering. Receipts include every input hash; master and input hashes were checked before filing.

## Known deviations

Source-verification waiver: the downloaded primary text supplies support notes, not independent replication or cross-source verification. The draft generator was written while reading, and the ledger completed before audio; no false claim of strict ledger-before-generator chronology. Double-descent references use the author-hosted six-page PDF, without invented journal page mapping.

The portrait review cut's burned beat labels cause expected Gate V edge-bleed failures; the delivered clean master has zero blockers and zero majors. Ten of twelve beats are explanatory Manim (about 83%, above the toolkit's advisory cap), deliberately preserving original drawings. Composer uses the isolated Windows rendering wrapper and the registered original component. Portrait has no burned channel caption; the handle is on the outro. Portrait opener titles are 'Two Views' and 'Bigger, Then Better?'; outros retain full titles. All diagrams and curves are illustrative, not measured data. The silent outro may have zero early ink while fading in; all eleven narrated beats have positive opening ink. Double Descent runs about one second beyond the approximate 1:55 target to preserve its caveats, with no speed change. User's explicit MLB-wait override applied; those jobs were untouched. No quality gate was weakened.

## Delivered files

- 16:9: `C:\Users\vikhy\Claude\brutalist-renders\2026-12-02\<fellow>_hai-bigger-gets-better-again.mp4`; receipt `C:\Users\vikhy\Claude\brutalist-renders\2026-12-02\hai-bigger-gets-better-again.verified.json`
- 9:16: `C:\Users\vikhy\Claude\brutalist-renders\2026-12-02\<fellow>_hai-bigger-gets-better-again-vertical.mp4`; receipt `C:\Users\vikhy\Claude\brutalist-renders\2026-12-02\hai-bigger-gets-better-again-vertical.verified.json`

Final audit: both protected repositories unchanged from this round's checkpoint (working tree and Git metadata); 48 native beat clips and all 92 receipt input hashes verified after filing. See delivery-verification.json and repositories-comparison-final.json in the isolated round root.

