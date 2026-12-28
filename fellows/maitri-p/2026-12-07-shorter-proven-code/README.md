# Shorter, Still Proven

**Type:** Project update · **Week 12** (7 Dec 2026)
**Fellow:** Maitri P. · **Voice:** Kokoro `af_bella` (Bella), a synthetic narrator — disclosed on the outro card.

## This week's contribution
Made proven code shorter and explained most moves in one line. CROWN-style linear bounds (never looser than interval bounds) prove more neurons fixed, cutting MountainCar exact code by 34–72% (6,473 → 2,930, 5,592 → 3,689, 2,692 → 750 AST nodes) while staying exactly as faithful. Certified rules answer in one line wherever the network is proven to pick one action, deciding 65–96% of MountainCar, 30–50% of CartPole and 3–9% of Acrobot states, with one shared exact formula elsewhere. Retrained MountainCar (v2, settings fixed in advance): all 3 agents reach the flag and certified code matches 300/300 held-out games. CartPole and Acrobot exact code did not shrink — almost every neuron switches — so the next step is sparser networks.

**Reports:** [Work report](work_report.md) · [Friction log](FRICTIONAL.md) · [Hours](HOURS.md)
**Code:** https://github.com/maitripasale/policy-decompilation

## Human and AI work
**My decisions and verification:** did the project work, supplied every result and number the video states, and reviewed the cuts.
**AI tools and what they generated:** Claude Code (Anthropic) turned my notes into the beat sheet, built and rendered the scenes, and checked each number against the code and results (see `FACTCHECK.md`). Kokoro produced the narration.

## Reproduce
- **Brutalist toolkit:** commit `6fc9987` plus local uncommitted changes (scenes in `scenes/`).
- **Beat sheets:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16 native layouts).
- **Checks:** `FACTCHECK.md`, `SOURCES.md`, `PEDAGOGY.md`, `SHOTLIST.md`, `PROMPTS.md`, `TYPECHECK.md`, `qc-sheet.png`, `build-state.json`.

## Watch and review
- **Landscape** — `policy-decompilation-shorter.mp4` — 3840×2160 — 2:14.4 — SHA-256 `47140d5b097462771967bce99fbbadb3714331af0b23a5f2dae5b8719f69047b`
  Drive: pending
- **Vertical** — `policy-decompilation-shorter-vertical.mp4` — 2160×3840 — 2:14.4 — SHA-256 `f0d9ad7f478c0c760cbf220f6fd4dd2a2c294e04040b43a85b53d080b656b9e3`
  Drive: pending
