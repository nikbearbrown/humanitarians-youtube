# Frictional Log — 01-research-proposal

Dated entries, appended as the work happens. Never rewrite an earlier entry.

## 2026-11-16 — toolkit setup and the first build

Issues hit while setting up brutalist.art and building this reel. None were fixed in the toolkit; it was not edited.

### Found during setup

1. **Stale install path in HOW-TO.** §2 says `cd books/brutalist`, but this checkout is a standalone repo (`~/Projects/brutalist.art`). Commands have to run from the repo root.
2. **HOW-TO says Kokoro "ships inside."** HOW-TO §2 says the voice model (~340MB) ships inside the toolkit at `runtime/models/kokoro/` with "no download". In practice the model is downloaded during setup.
3. **`./art smoke` deletes its output.** `smoke_test.sh` builds in a `mktemp -d` copy and removes it on exit (`trap 'rm -rf "$WORK"' EXIT`), so there's no mp4 left to watch after a SMOKE PASS.
4. **manimpango has no Linux pip wheel.** On Fedora, `pip install` tried to build from source. I installed it from conda-forge into the `brutalist` env instead.
5. **Gate V flags the draft timestamp.** The review cut burns a clock into the top-right. `final_frame_check.py`'s ignore zone `BURN_IN_EXCLUDE = (0.0, 0.94, 0.60, 1.0)` covers only the bottom-left strip, so the clock counts as edge-bleed (a BLOCKER that `--lenient` doesn't downgrade).
6. **`runtime/remotion/package-lock.json` shows as modified.** `npm install` rewrote it during setup in an earlier session. Only metadata lines were removed; no versions changed.

### Found while building this reel

7. **A "slate" is a request card, not a title card.** `compile.py` `make_slate_png` draws the beat ID large, the label cut to 80 characters, and an orange "YOU → …" line. `./art final` refuses any slate (the MASTER LAW), and `--allow-slates` raises on final. So the on-screen text was drawn as reel-local still cards (`make_cards.py` → `media/<BID>.png`, `shot.motion: hold`).
8. **Gate V has no bypass on the final.** In the final path, `compile.py` runs `final_frame_check.py` with no `--lenient`. On a failure the candidate mp4 is deleted in its temp dir, so a "fails only Gate V" final can't be kept. The supported per-beat waiver is `qc.sparse_by_design` + `qc.sparse_reason`, which covers only underfill and clustered.
9. **GATE F requires SHOTLIST.md and PROMPTS.md as well as FACTCHECK.md.** Both `run.sh` (unless `ART_FACTS=0`) and `./art final` (no bypass) need all three non-empty before rendering. That is why this folder has SHOTLIST.md and PROMPTS.md.
10. **`./art run` reads `--height` only as the second argument.** `run.sh` checks `$1` after shifting off the reel path, so it must be `./art run <reel> --height 1080`. `./art final` scans every argument for `--height` and defaults to 2160 otherwise.
11. **The skin lint warns "NO RENDERABLE BEATS" even when every slot is filled.** On the draft, `compile.py` printed that every slot "becomes a YOU-slate" because no beat has a Remotion or Manim annotation. The same run reported `slots: 11/11 filled` (all STILL from `media/<BID>.png`). The lint doesn't count STILL slots as renderable.
12. **The draft's Gate V result confirmed #5.** All 22 sampled frames got `edge-bleed` (right/top) BLOCKERs, and there were 0 MAJORs. The contact sheet shows the only ink outside title-safe is the burned-in review clock in the top-right. `run.sh` exits 2 after the slate mp4 is written.

## 2026-11-16 — captions (draft 3)

13. **There's no burned-in caption stage.** The toolkit's captions stage is `stage_publish.py` → `write_srt()`, which only writes a sidecar `<slug>.srt`. `compile.py` says captions "are NOT this script's job", and `skills/make/explainer/MOTION.md` sets the policy: explainers ship captions "as SIDECARS, never burn-ins". Burning them in would need a custom ffmpeg pass, so this reel ships the `.srt` only.
14. **`write_srt` truncates every long cue.** It writes one cue per beat, `textwrap.wrap(text, 42)[:3]`, so anything past three 42-character lines is dropped mid-sentence. In this reel 12 of 13 cues lose text (B08 keeps 21 of 60 words; only B10 is complete). GATE SRT (`srt_check.py`) still PASSes, because it checks only format, monotonic times and non-empty text, not completeness.
15. **The `stage_publish.py` docstring is stale.** `align.py` says stage_publish emits "word-grouped SRT cues where words.json exists", but `write_srt` never reads `mp3/words.json`.
16. **SRT timing drifts slightly.** `write_srt` sums `actual_duration_s` (raw mp3 lengths), but the compiled timeline uses frame-rounded beat durations. Here the SRT ends about 0.26 s before the mp4 (171.2 s vs 171.46 s), so the drift grows a little with each beat.
17. **Running all of `stage_publish.py` has side effects beyond captions.** It also writes `<slug>-youtube.md` and links `mp4/<slug>.mp4` to the master. For this draft I called only its `write_srt()`.
18. **Worked around #14 with a reel-local script.** Because the toolkit's `write_srt` truncates cues, `make_captions.py` (in this folder; no toolkit edits) writes the `.srt` instead. It splits each beat's verbatim narration into cues of at most 2 lines × 42 characters, breaking at sentence, then clause, then word boundaries. It times cues by character share within each beat's real window in the compiled mp4. Those windows are the compiler-stamped `render_duration_s`, which sum exactly to the mp4 length, so #16's drift is gone. Both checks pass: the toolkit's `srt_check.py`, and an exact-match test that the cue text joined back together equals the full narration. Side effect of strict proportional timing: very short cues get short windows (e.g. "I'm Nilay R." ≈ 0.9 s).

## 2026-11-17 — final render

19. **`./art final` writes the master into the toolkit, not the reel folder.** Without `--out`, `compile.py` puts a clean final in `$ART_OUT`, or failing that `~/Projects/brutalist.art/renders/` (gitignored, so no tracked toolkit file changes). Review cuts stay beside the reel. This master landed at `~/Projects/brutalist.art/renders/hai-research-proposal.mp4` (+ `.verified.json`). To keep it with the reel, pass `--out <reel>`.
20. **GATE T passed without measuring anything.** Every beat is a PNG STILL. `type_check.py` `extract_frame()` runs ffprobe on the PNG, gets no duration, falls back to 2.0 s, and seeks to t=1.0 s in a one-frame image. No frame comes back, so every beat logs "no video" as SKIP and the gate reports PASS. The script's own docstring says "Empty measurement = FAIL, never PASS". The cards were designed to GATE T's rules (smallest text 40 px at 1080p, ink #2F2A26 on cream #F3EBDD, all inside title-safe), but the gate didn't confirm it. Gate V did sample the final mp4 and came back clean (0 BLOCKER, 0 MAJOR).
21. **Follow-up to #19.** I re-ran `./art final <reel> --height 1080 --out <reel>`, and the master and `.verified.json` now sit in this folder. The earlier copy in `brutalist.art/renders/` was byte-identical; after review I deleted it.
22. **Correction to FACTCHECK B05.** I first marked "misses were correct refusals" as not stated in PR #62, having searched only the PR description. It is stated in the PR's `docs/PILOT_SET_AUDIT.md` (labeling-method section), which attributes it to the Aegis paper's §6.4. Lesson: search a PR's files, not just its description, before saying it doesn't support a claim.

## 2026-11-29

- **Work and expectation:** I watched a set of onboarding videos from the Humanitarians AI YouTube channel to figure out where to start, since I don't know who my PM is yet. I expected the onboarding to be better documented and kept in one place. I followed Claude's suggestions to understand my steps, then set up my fellows folder.
- **What I try:** Watched the fellows-folder, renewal, Addams and Brutalist tutorial videos. Studied example-f. Forked the repo and had Claude Code mirror example-f for my folder.
- **Where it resists:** Two rules seemed to conflict: #system-broadcasts says not to contact Prof. Brown directly, while the program page says to CC the Project Leader on HR emails. I don't know who my PM is or which weekly meeting to attend. The hours format Claude first proposed didn't match example-f, so I switched to example-f's weekly files. The no-surnames rule conflicts with my proposal video, which already uses my full name. I can't change the published video, and I'm still not sure whether I need to.
- **What I do next:** Redacted my surname to "Nilay R." in the copied files, flagged the video for PM review, and scheduled an email to HR with my open questions for 11/30.
- **AI and other contributions:** Claude (chat) helped me draft the plan and organize my thinking about the work ahead. Claude Code flagged problems as I went and made the edits I approved.
- **What I understand:** A fork is my own copy of the repo. My work sits on a branch, so it doesn't show on the fork's main page until I switch branches or it's merged through a pull request.
- **Still unresolved:** Who my PM is, which weekly meeting to attend, and how work should be submitted (the pull request process). Also: Kokoro voice approval, whether the Addams /hai report is separate from this folder, and whether the video needs re-rendering.
- **Evidence:** Commits 022ae5fa (folder setup) and 70c105fd (hours log). Folder: https://github.com/NilayRaut/humanitarians-youtube/tree/feat/nilay-r-fellows-folder/fellows/nilay-r
