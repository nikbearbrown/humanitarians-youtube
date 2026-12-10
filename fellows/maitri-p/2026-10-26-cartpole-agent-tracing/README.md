# Recording Every Neuron

**Type:** Project update · **Week 6** (26 Oct 2026)
**Fellow:** Maitri Pasale. 

## This week's contribution
Built the baseline for Policy Decompilation: a small, fully traceable ReLU policy for CartPole (4 → 16 → 8 → 2, 234 parameters, 24 hidden neurons) trained with REINFORCE; a rollout tracer that records the state, action and all 24 hidden activations at every step (data/trajectories.npz); and a first neuron co-activation analysis showing that some neurons never switch during play. No rules have been extracted yet, so nothing has been measured about how well code can copy the network.

**Reports:** [Work report](work_report.md) · [Friction log](FRICTIONAL.md) · [Hours](HOURS.md)
**Code:** https://github.com/maitripasale/policy-decompilation

## Human and AI work
**My decisions and verification:** did the project work, supplied every result and number the video states, and reviewed the cuts.
**AI tools and what they generated:** Claude Code (Anthropic) turned my notes into the beat sheet, built and rendered the scenes, and checked each number against the code and results (see `FACTCHECK.md`). Kokoro produced the narration.

## Reproduce
- **Brutalist toolkit:** commit `6fc9987` plus local uncommitted changes (scenes in `scenes/`).
- **Beat sheets:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16 native layouts).
- **Checks:** `FACTCHECK.md`, `SOURCES.md`, `PEDAGOGY.md`, `SHOTLIST.md`, `PROMPTS.md`, `TYPECHECK.md`, `qc-sheet.png`, `build-state.json`.
