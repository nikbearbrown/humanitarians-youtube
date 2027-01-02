# ARTEX: Faster Attacks, Same Fixes

**Fellow:** Likhith R. · **Week:** 2026-12-14 to 2026-12-20 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on ARTEX, the open-source AI penetration-testing framework the FBI warned is being misused in attacks: what it is, why agents make old attacks faster rather than smarter, and the precautions from the FBI, CISA, Microsoft and Mandiant that keep systems safe. Calm and protective: about half the video is defence.

## This week's contribution
- **Question:** How does an AI agent framework like ARTEX speed up cyberattacks, and what can organisations and individuals do to stay safe?
- **Prediction:** I expected AI-run attacks to need new kinds of defence. Microsoft, CISA and Mandiant all say ARTEX introduces no new techniques; it chains familiar weaknesses faster, so the familiar fixes still work.
- **What I built/tried:** 12 beats: the FBI warning, what ARTEX is, how it got misused, how agents compress the same attack stages from days to hours, the old gaps it relies on, why every defence cuts the odds of a whole chain, rate limits and log monitoring, precautions for everyone (including the FBI's rule for AI tools that read email), and the close. Every toy number comes from `evidence/artex_run.py` (numpy; no network, no tools, no attack code): a labelled pace model, a chain-of-steps odds model with each defence, and password-spray arithmetic from Microsoft's reported peak rate. Custom dual-aspect scenes in `scenes/Artex.tsx`, reading numbers only from `scenes/artexData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major, including on each master) pass on 16:9 and 9:16 (results in [`evidence/gates.out.txt`](evidence/gates.out.txt), the `gatev*.log` files and `TYPECHECK.md`).
- **Next experiment:** Turn the chain-odds toy into a short self-check for a small team: which of the FBI's precautions are in place, and what's the biggest remaining gap.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / 60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- I set the tone: calm and protective, about half on defence, no attack technique beyond stage names, no exploit or command anywhere, and no victims named.
- After review I asked to drop every country and group name: B04 now says only that it "soon turned up in real attacks", and its Microsoft and CrowdStrike cards show only the source, date and counts. FACTCHECK.md keeps their attribution quotes as a record.
- The FBI PSA doesn't contain every precaution in my brief, and has no advice for individuals; the "for everyone" tips are credited on screen to CISA's Secure Our World.
- "The FBI calls it neither malware nor a software flaw" wasn't found in the FBI's documents or any other source read, so it was left out.
- The "81 government servers" claim and a press list of December victims aren't tied to ARTEX by primary sources, so neither is used.
- I asked for the hidden-instructions finding to be added, labelled: the screen says it's one researcher's finding (Endor Labs blog), fixed in v0.7.1, and not in FBI or CISA reports.
- No CrowdStrike, FBI or CISA logos exist in the toolkit's library, so they appear as text pills rather than drawn marks.

**What remains unverified or failed:**
- Microsoft's text says "2,900 failures per minute"; the screen says sign-in attempts, every one of which failed (FACTCHECK row 19).
- The pace and chain-odds numbers are toy models with assumed inputs, labelled as such on screen; only the 2,900-a-minute rate and the 327 accounts are reported figures.
- CISA's Secure Our World page was confirmed through search results, not fetched.
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Artex.tsx`, `artexData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx`, plus the Microsoft and GitHub marks copied to `public/logos/` under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Artex.tsx`, `scenes/artexData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-artex/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/artex_run.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates artexData.ts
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
- **Landscape** — [Watch `landscape/ARTEXFasterAttacksSameFixes_LikhithR.mp4`](https://drive.google.com/file/d/1LCTHQqM1uNPbA81J1gAI-svlAbmWznSN/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `8e07bcb74c0f4e6be53ccd2519d3459517ccbb8ec2bf612c66f0a662e2b1ec4a` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/ARTEXFasterAttacksSameFixes_LikhithR.mp4`](https://drive.google.com/file/d/1it1TGcRPo7QEEoen452417PcmBxSBoVb/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `94491f4482bfebd0ed9de6004c30dc5c6563e5efd97103408fcd5995c8869078` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; `artexData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
