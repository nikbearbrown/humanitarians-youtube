# Why You Decide the Rules Before You See the Results — Gomathy S.

Handoff name (both aspects share it; see FELLOWS-SUBMISSION.md):
`landscape/PreRegistration_GomathyS.mp4` · `vertical/PreRegistration_GomathyS.mp4`.
Exported 2026-12-06. Text and code only here; **the masters are in the shared Google Drive** (link below).

## This week's contribution
Question: why do researchers write their analysis plan before they see the data, and what does that guarantee?
Prediction: not applicable (a STEM explainer, not an experiment).
What I built/tried: a 12-beat, 65-second explainer on pre-registration: the forking-paths problem, a computed
example (twenty tests on pure noise: about a 64% chance one passes), what gets registered, a constructed study-app
plan, then my own Mycroft module as the worked case, which registered its rules before any price or return existed
(`PRE_REGISTRATION.md`, commit `9a21a37`).
Observed result: general claims rest only on the Center for Open Science page; everything else is computed
(`evidence/twenty_tests.py`) or labelled INFERENCE in `SOURCES.md`. Mycroft's backtest has not run, and the film
says so.
Next experiment: none for this film; the Rule 14 backtest is Mycroft work.

## Human and AI work
My decisions, implementation and verification: topic, title and story order; the Mycroft rules and commits the film
cites; the rule that general claims rest only on verified COS pages (Nosek et al. 2018 is not cited because the
paper could not be read); the B06 and B07 narration wording; the AI-voice note placement; PEDAGOGY sign-off.
AI tools/voices used and what they generated: Claude (Claude Code) drafted the narration, on-screen text, beat
sheets, Manim scenes, the B03 computation and the paperwork, and ran the build and QC gates; Kokoro `af_bella`
(AI voice) speaks the narration. "Narration: AI voice (Kokoro)" appears inside the safe area on B01 and on the
B11 closing card, in both orientations.
What I rejected or corrected: B06 rewritten so it matches the commit history ("My project wrote its first rules
before any price existed, and every later rule before any return was viewed"); B07 "fixed the backtest" changed
to "locked in the backtest plan"; the longer AI-voice footer replaced by the same note used in my
insider-signals-scoring video.
What remains unverified or failed: PM review, YouTube 4K check; see PEDAGOGY.md "Known weaknesses".

## Reproduce
Brutalist version/commit and date checked: `ad329089` with uncommitted local toolkit changes (listed in the
insider-signals-scoring BUILD-LOG), 2026-12-06. No toolkit file was edited for this film.
Source commit used for this export: GomathySelvamuthiah/mycroft `9a21a37` (rules) and `2c52d54` (current status).
Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py`; `vertical/beat_sheet.json`, `vertical/scenes.py`;
`evidence/twenty_tests.py` (B03's number).
Commands: `python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.08`; `./art run <reel>`;
`./art run <reel>/vertical`; `python3 runtime/scripts/type_check.py <reel>`; `./art final <reel>`;
`./art final <reel>/vertical --height 3840`.
Approvals and checks: FACTCHECK.md, SOURCES.md, BUILD-LOG.md (both aspects; gate results recorded there),
PEDAGOGY.md (PASS, reviewed and approved by me). The QC reports (`_qc/`) are build outputs and stay out of
this repository.

## Watch and review
- **Landscape:** [Drive](https://drive.google.com/drive/folders/1sboI6X6aAOXLBc_0Wl8NB2xoJ0DX_rGH?usp=drive_link) — 3840×2160 — 65.3 s — SHA-256 `3cf310a8ce58076e7f183ac8d1cf22f5070984c8e21234c6b3aa3360d8e1197a` (`landscape/PreRegistration_GomathyS.mp4`). Hashed from the local master on 2026-12-06; it matches the build record. The Drive copy was not hashed.
- **Vertical:** [Drive](https://drive.google.com/drive/folders/1sboI6X6aAOXLBc_0Wl8NB2xoJ0DX_rGH?usp=drive_link) — 2160×3840 — 65.3 s — SHA-256 `5944ae20a0be73beff8c565f56f97c6107508d3bef47a90c55424a0c120295b0` (`vertical/PreRegistration_GomathyS.mp4`). Hashed from the local master on 2026-12-06; it matches the build record. The Drive copy was not hashed.
- **Sources/large assets Drive link:** none; the sources are listed in `SOURCES.md`.
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending
