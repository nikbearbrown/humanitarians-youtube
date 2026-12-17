# Frictional log — The Chat That Remembered What You Forgot

Contemporaneous build-time log. Written as things happen, not reconstructed afterward.

## 2026-11-24

- **Start.** Reading `G1-VERIFICATION.md` and `RUN_LOG.md`'s 2026-11-24 entry for G1. This is an
  in-process shared-singleton-state defect (`RegulatoryRAG`'s module-level `_rag_engine`, reused
  across every `/api/chat` request, plus chromadb's `SharedSystemClient` caching the "fresh"
  in-memory client by settings), not a column-choice defect (D1) or a time-window defect (F1) —
  different root cause, different component (`rag.py`'s `build_vectorstore()`/`query()`, not
  `crud.py`'s `get_stats()`), and a correctness bug in actual chat *answers*, not a stats-panel
  disagreement. Framing this reel around "remembered what you forgot" (the vectorstore keeps
  documents from feeds you deselected) to keep it visually/tonally distinct from D1's "disagreed
  with its own alerts" and F1's "forgot what day it was."
- Read `rag.py`'s real `RegulatoryRAG.build_vectorstore()` on disk directly — confirmed the
  already-committed fix (commit `ae470ff`, `feature/regulatory-intelligence-hardening`) is in
  place: the stale-collection-delete guard is present, with an in-code comment pointing at
  `G1-VERIFICATION.md`. Read `routers/chat.py`'s `ask_question()` — confirmed the singleton
  pattern (`get_rag_engine()` returning the same `_rag_engine` across every request,
  `rag.build_vectorstore(feeds)` called fresh each call).
- Confirmed read-only: `git -C /Users/pranavijs/mycroft status --short` shows only the same two
  pre-existing, unrelated `package-lock.json` diffs (Goal_Setting_System, Insider_Trading_System)
  this fellow's prior reels also found untouched — nothing in `Regulatory_QA`. `git log --oneline
  -5` on `feature/regulatory-intelligence-hardening` confirms `ae470ff` ("G1: delete stale Chroma
  collection before each vectorstore rebuild") sits directly on top of `a7e1628` (F1). This video
  build will not run any git command in the mycroft repo per the hard constraint.
- chromadb is not installed in the main environment's interpreter (confirmed:
  `ModuleNotFoundError: No module named 'chromadb'` style failure expected) — building an isolated
  venv in the session scratchpad (not the repo, not this project folder) with the real
  `chromadb`/`langchain-community`/`langchain-core` packages, matching `G1-VERIFICATION.md`'s own
  documented verification approach, to reproduce the leak/fix concretely for this video's own B05
  rather than only re-quoting the write-up's numbers. Installed clean: `chromadb` 1.5.9,
  `langchain-community`/`langchain-core`/`langchain-text-splitters` latest. Used
  `langchain_core.embeddings.DeterministicFakeEmbedding` in place of the real
  `HuggingFaceEmbeddings` (no network needed for a model download; the bug lives entirely in
  chromadb's client-caching layer below the embedding, so the substitution doesn't touch what's
  being tested — same reason `G1-VERIFICATION.md`'s own harness used a stub).
- Wrote `verification/verify_vectorstore_leak.py`: a `StubRAG` class carrying the exact pre-fix and
  post-fix bodies of `build_vectorstore()` as two separate methods, run against two simulated chat
  turns with disjoint feed content (Feed A, then Feed B only — Feed A explicitly deselected).
- **Real bug caught in this video's own verification harness, not just in `rag.py`:** first run put
  both the pre-fix and post-fix scenarios in one Python process. The post-fix scenario's own turn-1
  collection count came back 3, not 1 — because chromadb's `SharedSystemClient` cache is held at
  PROCESS scope, and the pre-fix scenario's 2 leftover documents (run moments earlier, same
  process) were still sitting in the same globally-cached collection. A brand-new `StubRAG`
  instance with `self.vectorstore = None` does NOT get a fresh chromadb collection — which is
  exactly G1's point, reproducing itself one level up, in the test harness. Confirmed this wasn't a
  script bug by checking the real `Chroma.__init__` source in the installed package directly
  (`chromadb.Client(chromadb.config.Settings())`, no client passed — identical to what `rag.py`
  does). Fixed by running each scenario in its own subprocess (`subprocess.run([sys.executable,
  "-I", __file__, "--scenario", ...])`) so each gets a genuinely empty
  `SharedSystemClient` cache, matching how the real bug actually manifests across independent
  backend process lifetimes, while keeping this script's two demonstration runs cleanly isolated
  from each other for a clean before/after comparison. Re-ran: 8/8 assertions pass, captured
  verbatim in `verification/verify_vectorstore_leak_output.txt` — pre-fix 1/2/leaked=True, post-fix
  1/1/leaked=False.

- Generated Kokoro `af_bella` audio for B01-B08 via `generate_audio_kokoro.py` — measured durations
  (B00 silent via `ffmpeg anullsrc`, requested 4.05s, measured 4.104s — same mp3 frame-boundary
  rounding this fellow's sibling reels documented): B01 18.840s, B02 28.460s, B03 23.780s, B04
  25.010s, B05 30.980s, B06 25.320s, B07 14.690s, B08 1.510s. Total measured audio 172.694s.
  `generate_audio_kokoro.py` skips silent beats entirely (prints "B00 SKIPPED") and does not write
  `actual_duration_s`/`audio_file` back for them — set those two fields on B00 by hand afterward
  (matches this fellow's sibling F1 reel's own build, which hit the same thing).

- **Landscape GATE A:** all 9 scenes clean on `static_scene_check.py` on the first pass — no static
  errors/warnings.

- **Landscape `./art run`:** GATE L (beat-mix lint) clean, GATE W (independent WCAG/margin/overlap
  pre-flight) clean on all 9 beats, GATE B (`manim_layout_audit.py --png`, strict) clean on ALL 9
  beats on the FIRST render pass — no layout defects this build (unlike this fellow's D1/F1 reels,
  which each caught one real GATE B warning). Review slate compiled (172.9s).

- **Landscape GATE V on the review slate — expected false positive, not trusted at face value:**
  `[gate-v] frames=18 BLOCKER=18 MAJOR=0` — the documented burn-in-timestamp-overlay false-positive
  signature. Built the true final master manually (`ffmpeg -f concat -safe 0 -i clips/concat.txt -i
  clips/_work/master.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a
  aac -shortest deliverables/landscape/LeakyVectorStore_SaiPranaviJ.mp4`) and ran
  `final_frame_check.py . --mp4 deliverables/landscape/LeakyVectorStore_SaiPranaviJ.mp4 --lenient`
  from inside the reel folder, per the documented workaround.

- **Landscape GATE V on the TRUE master:** `BLOCKER=0, MAJOR=0` on the FIRST pass — clean, no real
  defects found this time. Confirmed via `ffprobe`: 3840x2160, 24fps, 172.791667s.

- **Vertical `config.frame_width` patch — verified, not just copied as a comment:** before trusting
  this file's portrait math, confirmed `config.frame_width`/`config.frame_height` are actually
  patched to portrait values at runtime (the `if config.pixel_height > config.pixel_width:` block
  near the top of `vertical/scenes.py`, executed at import time) — the single most recurring
  toolkit bug across prior weeks' builds per the house known-bugs list. GATE A/W clean on all 9
  vertical scenes, and GATE B flagging only ONE localized warning (not all 9 beats failing
  underfill at 5-10% fill, the documented systemic "forgot to apply it" signature) confirmed the
  patch was live and working correctly this build, not silently absent.

- **Vertical GATE B — one real defect found and fixed:** first `./art run .../vertical --height
  3840` pass: GATE B (strict) found 1 real layout warning on `B04_TwoLineFix` — its closing
  footnote bled past the portrait safe bottom edge (`layout_audit.md`'s own reported box:
  `[-1.48, -3.47, 1.48, -3.3]`, safe half-height 3.4). Root cause: a top-anchored
  `title.to_edge(UP, buff=0.68)` chain (diff panel, then kept-row, then footnote, each positioned
  relative to the previous element) with no overall height cap — the same top-anchoring defect
  this fellow's sibling reels' own underfill lessons warn against, here causing edge-bleed instead
  of underfill since this beat's content happened to run long rather than short. Fixed the same way
  `B03_SingletonAndCall`'s vertical redesign had already been built proactively: grouped
  title+diff+kept-cards+footnote into one `full_block`, capped its height at 6.6 (the real portrait
  safe budget, +/-3.4y / 6.8 total — not the 8.0 frame hard-edge), and centered the whole group on
  `ORIGIN`, deferring the title's `Write()` animation until after the full layout was computed.
  Deleted the stale `vertical/manim/B04.mp4` before re-rendering (this toolkit's documented
  stale-clips-cache gotcha — `vertical/clips/B04.mp4` did not exist yet at this point since GATE B
  blocks slotting before compile, so only the `manim/` cache needed clearing). Re-ran
  `static_scene_check.py`: clean. Re-ran `./art run` on the vertical folder — B00-B03 skipped
  (already filled/correct), B04-B08 rendered. GATE B clean on the second pass.

- **Vertical GATE V on the review slate — same documented false positive:**
  `frames=18 BLOCKER=18 MAJOR=0`. Not trusted; built the true vertical master the same manual way
  and ran the standalone lenient check from inside `vertical/`.

- **Vertical GATE V on the TRUE master, first pass: `BLOCKER=0, MAJOR=0`** — clean. Confirmed via
  `ffprobe`: 2160x3840, 24fps, 172.791667s — identical duration to the landscape master.

- **Post-build verbatim-accuracy self-review (before calling this done) — 2 real inaccuracies
  found and fixed, both already shipped in the landscape true master at this point:** re-checked
  every on-screen code quote in `B03_SingletonAndCall` character-for-character against the real,
  current `rag.py`/`routers/chat.py`, per this project's hard verbatim-accuracy constraint (this
  project's hardest-to-satisfy rule, worth re-checking even after GATE V passed — GATE V checks
  frame geometry/contrast, not text correctness against an external source).
  1. `singleton_line2` in landscape `scenes.py` read `"def get_rag_engine():"` — the real line is
     `"def get_rag_engine() -> RegulatoryRAG:"`. This wasn't a truncation (dropping a trailing
     suffix is fine, e.g. this file's own `call_line3` drops a trailing `# Now async` comment) — it
     spliced the colon directly onto the parens, removing a chunk from the MIDDLE of the real line
     and fabricating a sequence (`"():"`) that doesn't appear in the source. Fixed by restoring the
     real line in full.
  2. `code_line3` in both `scenes.py` and `vertical/scenes.py` read
     `"  persist_directory=None)"` — the real source has `persist_directory=None` and the closing
     `)` on two SEPARATE lines (`rag.py` lines 186-187). Merging them for display compactness
     fabricated a character sequence not present in the file. Fixed by splitting into two separate
     `Text` mobjects in both files.
  Both caught by a deliberate line-by-line re-read of the real `rag.py` against every quoted
  on-screen string in `scenes.py`/`vertical/scenes.py` — not by any automated gate. Confirmed clean
  with `static_scene_check.py` on `B03_SingletonAndCall` in both aspects before re-rendering.
  Deleted the stale `manim/B03.mp4`/`clips/B03.mp4` (landscape) and
  `vertical/manim/B03.mp4`/`vertical/clips/B03.mp4` (vertical) — this toolkit's documented
  stale-clips-cache gotcha, same as the B04 fix above. Re-ran `./art run` for both aspects: GATE
  A/W/B clean on the re-render (19 snapshots clean, both aspects).

- **Final true-master rebuild and re-verification, both aspects, after the B03 fix:**
  - Landscape: review-slate GATE V reported the same documented false positive again
    (`frames=18 BLOCKER=18 MAJOR=0`). Rebuilt the true master via the manual `ffmpeg concat`
    workaround; `final_frame_check.py --lenient`: **BLOCKER=0, MAJOR=0.** `ffprobe`: 3840x2160,
    24fps, 172.791667s.
  - Vertical: same false positive on the slate; rebuilt the true master the same way;
    `final_frame_check.py --lenient`: **BLOCKER=0, MAJOR=0.** `ffprobe`: 2160x3840, 24fps,
    172.791667s — identical duration to the landscape master, confirming no beat was dropped by
    either rebuild.
  - SHA-256 computed for both final deliverables and recorded in each `.verified.json` sidecar.

- Personally re-inspected extracted frames from both FINAL true masters (post-B03-fix) —
  `land_B00`/`vert_B00` (title cards), `land_B03`/`vert_B03` (the corrected singleton/call-sequence
  panels — confirmed `persist_directory=None` and the closing `)` now render as two separate lines,
  and the full `def get_rag_engine() -> RegulatoryRAG:` line renders correctly in the landscape
  frame), `land_B04`/`vert_B04` (the two-line diff, vertical footnote now clears the safe bottom
  edge with visible margin), `land_B05` (the live-harness verification table, 8/8 assertions pass),
  `land_B08`/`vert_B08` (brand sign-off) — before considering this build done. No text-rendering
  artifacts, no clipping, no overlap, no 1/3-scale portrait signature; "Sai Pranavi J." (never the
  full surname) and "@HumanitariansAI" confirmed correct everywhere they appear, in both aspects.

- **House-style self-audit (before calling this fully done) — gold used as TEXT color in 4 beats,
  both aspects, found and fixed:** re-read the house `PALETTE` rule literally ("gold #F3A712
  (fill-only, NEVER used for text — gold text fails contrast checks)") and grepped both
  `scenes.py` files for every `color=PALETTE["gold"]` usage specifically inside a `T(...)`/`Text()`
  call (as opposed to `stroke=`/`stroke_color=`/`Line(color=...)`, which are fine — gold is
  fill/stroke-only, and borders/rules/dividers are not text). Found gold used as actual text color
  in 6 places per file: B02's zinger line, B03's three ink-panel header labels (`code_header`,
  `singleton_header`, `call_header`), B05's `match_line`, B06's `closing` statement, and — less
  obviously — B06's `card1 = limit_card(..., PALETTE["gold"])` call, where `color` is threaded
  into `limit_card()`'s own `head = fit(T(heading, color=color, ...))` as the card-1 heading's TEXT
  color (not just its panel stroke, which the same `color` value also sets) — easy to miss since
  the call site reads as "just a border color" at a glance. Fixed all 12 instances (6 per file) by
  swapping to `PALETTE["teal_on_ink"]` (the palette's own designated "ink-background accent text"
  color) everywhere the surrounding scene background or local panel fill is `ink` — true for every
  one of these instances, confirmed beat by beat before editing, not assumed. Re-ran
  `static_scene_check.py` on all 4 affected beats, both aspects: clean. Deleted the stale
  `manim/{B02,B03,B05,B06}.mp4`/`clips/{...}.mp4` (landscape) and the vertical equivalents, re-ran
  `./art run` for both aspects: GATE A/W/B clean on every beat (13 snapshots clean, both aspects —
  the 4 re-rendered beats only, B00/B01/B04/B07/B08 correctly skipped as already filled).

- **Final true-master rebuild and re-verification, both aspects, after the gold-text fix:**
  - Landscape: review-slate GATE V reported the same documented false positive a third time
    (`frames=18 BLOCKER=18 MAJOR=0`). True master rebuilt via the manual `ffmpeg concat` workaround
    (this rebuild ran long enough to exceed the foreground command timeout and was confirmed
    complete by polling the ffmpeg process itself, not just a stale file timestamp — a real
    gotcha this session: checking a file's existence/mtime while its writer process is still
    running can look like "done" when it isn't; `ps -p <pid>` is the real signal).
    `final_frame_check.py --lenient`: **BLOCKER=0, MAJOR=0.** `ffprobe`: 3840x2160, 24fps,
    172.791667s.
  - Vertical: same false positive on the slate; true master rebuilt the same way;
    `final_frame_check.py --lenient`: **BLOCKER=0, MAJOR=0.** `ffprobe`: 2160x3840, 24fps,
    172.791667s — identical duration to the landscape master across all three build rounds.
  - SHA-256 recomputed for both final deliverables and both `.verified.json` sidecars updated.

- Confirmed `/Users/pranavijs/mycroft` was not modified at any point this session: `git -C
  /Users/pranavijs/mycroft status --short` at the end of this build shows only the same two
  pre-existing, unrelated `package-lock.json` diffs (Goal_Setting_System, Insider_Trading_System)
  present at the start — nothing in `Regulatory_QA`, no new commits, no `git add`/`commit`/`push`
  run by this session. Nothing inside `/Users/pranavijs/humanitarians-youtube/brutalist` was
  modified either.
