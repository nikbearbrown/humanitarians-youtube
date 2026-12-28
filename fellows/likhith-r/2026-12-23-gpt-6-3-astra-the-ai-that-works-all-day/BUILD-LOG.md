# BUILD-LOG: GPT-6.3 Astra (claude-hai-gpt-6-3-astra-persistent)

> **Paths in this file:** `renders/`, `_qc/`, `mp3/`, `media/` and `runtime/` refer to the brutalist.art toolkit and the reel folder, not this repository. The masters are on Drive (links in [README.md](README.md)), the scene code is copied in [`scenes/`](scenes/), and the runs, logs and gate results are in [`evidence/`](evidence/).

Skill: `skills/make/ai-explainer`. Review cuts built 2026-12-23/24. Masters exported 2026-12-24.

- **Scope (Likhith, 2026-12-23):** 60 s, one idea per beat. Differences from the brief are at the top of FACTCHECK.md.
- **Evidence:** `astra_run.py` (numpy, seed 2026) → `make_scene_data.py` → `runtime/remotion/src/astraData.ts`. All toy inputs are assumed.
- **Audio:** Kokoro `am_onyx`, speed 1.25; frames sum to 1440. Whisper: every beat OK in small.en. B09 was reworded because "So fence it in" was heard as "Don't fence it in".
- **B00 pronunciation:** GPT-6.3 has an IPA entry; the default read it as "six. three".
- **Fixes from looking at frames:** B04 interruption lines realigned to the simulated drops; B05 label off the curve; B06 shows only OpenAI's final scores (no count-up); 9:16 content raised above the bottom safe line on B02–B09.

| Check | 16:9 | 9:16 |
|---|---|---|
| `./art run` | 12/12, GATE V 0/0 | 12/12 filled; GATE V fails on the labelled cut (review label, as on earlier reels) |
| Label-free GATE V | 0/0 | 0/0 |
| GATE T | PASS | PASS |
| ffprobe | 3840×2160, 60.000 s, 1440 frames | 2160×3840, 60.000 s, 1440 frames |

Shared runtime touched: new `Astra.tsx`, `astraData.ts`; 16 compositions added to `Root.tsx`; `scenes.json` regenerated.
Rebuild one aspect: `evidence/build_cut.sh h|v [BEAT…]`.

## Masters (2026-12-24, export approved by Likhith)
- Exported with `evidence/export_masters.sh`: `./art final` for each aspect (9:16 with `--height 3840`). GATE T PASS, receipts `ready`, sha256 values match after renaming.
  - `renders/H-GPT63AstraTheAIThatWorksAllDay_LikhithR.mp4`: 3840×2160, 60.000 s, 1440 frames, audio 60.000 s.
  - `renders/V-GPT63AstraTheAIThatWorksAllDay_LikhithR.mp4`: 2160×3840, 60.000 s, 1440 frames, audio 60.000 s.
- GATE V on each master: BLOCKER 0, MAJOR 0 (`evidence/gatev_master*.log`). Sampled frames show no review labels.
- FACTCHECK.md signed off by Likhith on 2026-12-24, after the export; flagged rows kept as worded. vertical/FACTCHECK.md synced.
