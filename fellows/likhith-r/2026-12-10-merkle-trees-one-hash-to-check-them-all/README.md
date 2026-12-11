# Merkle Trees: One Hash to Check Them All

**Fellow:** Likhith R. · **Week:** 2026-12-07 to 2026-12-13 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on Merkle trees: how hashing hashes in pairs gives one root fingerprint for a whole dataset, how one changed byte is found by walking down the tree, why proving one item is included takes only about twenty hashes for a million items, and where Git, Bitcoin and certificate logs use it.

## This week's contribution
- **Question:** How can one short fingerprint vouch for millions of files, and how do you prove one item is inside without downloading everything?
- **Prediction:** I expected that checking one file meant re-hashing everything. An inclusion proof is only the sibling hashes on the way up, log₂ n of them: 20 hashes (640 bytes) for a million items.
- **What I built/tried:** 12 beats: the hook, SHA-256 and the avalanche effect, building the tree level by level, tampering with one byte, inclusion proofs, Git / Bitcoin / Certificate Transparency, the SHA-1 catch, what a tree can't prove, and the close. Every number and hash comes from `evidence/merkle_run.py` (hashlib SHA-256 + numpy): 127.5 of 256 bits flip on average over 1,000 trials; one changed byte changes 4 of 15 hashes; a real 1,000,000-leaf tree gives a verified 20-hash, 640-byte proof. Eight custom dual-aspect scenes in `scenes/Merkle.tsx`, reading only from `scenes/merkleData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major) pass on 16:9 and 9:16.
- **Next experiment:** Rebuild a small Git repository's tree and commit IDs by hand from `git hash-object`, to show the same structure in a real tool.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / 60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- Before the build I chose "60 seconds, one idea per beat": each point is spoken once, and the dates, the Git versions and the RFC number are on-screen captions rather than narration.
- My brief said Merkle "published it in 1987". The talk was at CRYPTO '87 and the proceedings are dated 1988, so the screen says "CRYPTO '87" and the patent's 1979 filing date.
- Git 3.0, which makes SHA-256 the default, is planned but not released, so "Git is moving to SHA-256" is shown on a timeline that marks 3.0 as planned.
- RFC 6962 has been obsoleted by RFC 9162; both are recorded in `FACTCHECK.md`.
- The 8-block tree on screen uses made-up blocks, not a real repository or blockchain; the Bitcoin logo was redrawn from the public-domain mark.

**What remains unverified or failed:**
- "Millions of files" is the hook: true for large Git histories and certificate logs, not for a single Bitcoin block (FACTCHECK row 2).
- The CRYPTO '87 paper's Springer page was not read live (login wall); the patent was.
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Merkle.tsx`, `merkleData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx`, plus `public/logos/git-01` and a new `icons/logos/bitcoin/bitcoin-01.svg` under `runtime/remotion/src/` (logos under `public/` and `icons/`), each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Merkle.tsx`, `scenes/merkleData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-merkle-trees/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/merkle_run.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates merkleData.ts
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.25
  python3 runtime/scripts/remotion_scenes.py <reel>
  ./art run <reel>                                              # 16:9 review
  ./art vertical <reel>                                         # then restore vertical/beat_sheet.json from this folder
  python3 runtime/scripts/remotion_scenes.py <reel>/vertical
  ./art final <reel>                                            # 16:9 master (GATE T first)
  ./art final <reel>/vertical --height 3840                     # 9:16 master
  ```
- **Input/source links:** [SOURCES.md](SOURCES.md) · executable evidence in [`evidence/`](evidence/)
- **Approvals and checks:** [FACTCHECK.md](FACTCHECK.md) (signed off by Likhith), [TYPECHECK.md](TYPECHECK.md) and [vertical/TYPECHECK.md](vertical/TYPECHECK.md) (GATE T PASS), [CHECKS-REPORT.md](CHECKS-REPORT.md), [BUILD-LOG.md](BUILD-LOG.md).

## Watch and review
- **Landscape** — [Watch `landscape/MerkleTreesOneHashToCheckThemAll_LikhithR.mp4`](https://drive.google.com/file/d/1KsGJDE4lCqjMOTVCCjBYIUE4M8MjPzJB/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `960a345c35b340949e6ac79f1d66436703aaadd7526558a1104374319b042d4e` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/MerkleTreesOneHashToCheckThemAll_LikhithR.mp4`](https://drive.google.com/file/d/15DHKhDLZW3snwG4cYpgPNCP-AbDjNpiR/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `a27119dcfa7e515b9bc769f588aea3a0c1e21be99700fecfa20138b14364c1f6` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; `merkleData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
