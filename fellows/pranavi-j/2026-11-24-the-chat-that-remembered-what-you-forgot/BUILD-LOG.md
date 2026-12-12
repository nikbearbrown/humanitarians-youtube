# BUILD-LOG — The Chat That Remembered What You Forgot

## 2026-11-24 — Research and verification

**Gate P:** Beat sheet approved 2026-11-24. **FACTCHECK:** resolved same day — all claims traced to
the real, current `Regulatory_QA/backend/app/rag.py` (read-only, not modified this session, since
the fix is already committed as `ae470ff` on `feature/regulatory-intelligence-hardening`),
`Regulatory_QA/backend/app/routers/chat.py`, `scripts/regulatory-intel/G1-VERIFICATION.md`,
`/Users/pranavijs/mycroft/logs/RUN_LOG.md`'s 2026-11-24 entry, and this session's own live
Python/chromadb/langchain verification harness (`verification/verify_vectorstore_leak.py`,
`verification/verify_vectorstore_leak_output.txt`) built in an isolated venv (chromadb isn't
installed in the main environment): `build_vectorstore()`'s exact pre-fix and post-fix bodies, run
against two simulated chat turns with disjoint feed sets — 8/8 assertions pass, reproducing
`G1-VERIFICATION.md`'s own reported pre-fix/post-fix narrative concretely (turn-2 collection count
2 with a reproduced leak vs. turn-2 count 1 with no leak). See `FACTCHECK.md` and `SOURCES.md` for
the full claim-by-claim trace. See `FRICTIONAL.md` for the real, dated build-time snags — including
a genuine bug this session's own verification harness tripped over (chromadb's process-scoped
`SharedSystemClient` cache making the harness's own two scenarios interfere when run in one
process), fixed by isolating each scenario in its own subprocess.

Confirmed via `git -C /Users/pranavijs/mycroft status --short` before and after this project's
research/verification work: identical pre-existing, unrelated diffs both times (two unrelated
`package-lock.json` files, from other, unrelated Project 29 components) — no changes to `rag.py`,
`routers/chat.py`, or `logs/RUN_LOG.md`. This session made no changes to the `mycroft` repo and ran
no `git add`/`commit`/`push` there. `git log --oneline -5` on
`feature/regulatory-intelligence-hardening` confirms commit `ae470ff` ("G1: delete stale Chroma
collection before each vectorstore rebuild") sits directly on top of F1's `a7e1628`.

## 2026-11-24 — Full build (both aspects)

**Audio:** Kokoro `af_bella`, all 9 beats. B01-B08 generated via `generate_audio_kokoro.py`
(measured durations: B01 18.840s, B02 28.460s, B03 23.780s, B04 25.010s, B05 30.980s, B06 25.320s,
B07 14.690s, B08 1.510s). B00 is a real silent mp3 (`ffmpeg anullsrc`, requested 4.05s, measured
4.104s — mp3 frame-boundary rounding, same as this fellow's sibling reels, used the real measured
value) with `audio_policy: "silence"` set explicitly per `build_safety.py`'s silent-required-audio
gate. Total measured runtime 172.694s audio.

**`scenes.py` (landscape):** authored with the `T()` safe-text helper (Pango/Cairo
small-font-size-artifact workaround), palette/helpers copied from this fellow's two closest
siblings (the F1 and D1 reels) for visual consistency. B02 shows the real singleton +
`persist_directory=None` + chromadb `SharedSystemClient`-caching mechanism as three tiles — the
"arithmetic" that guarantees a shared collection, this reel's analogue of F1's date-vs-window
arithmetic. B03 shows, verbatim, the real pre-fix `build_vectorstore()` rebuild call, the real
`_rag_engine`/`get_rag_engine()` singleton, and the real `routers/chat.py` `ask_question()` call
sequence — three stacked panels, since the bug is a contradiction between what the code *implies*
(fresh, isolated) and what it *does* (one shared instance, forever). B04 shows the real two-line
diff adding the `delete_collection` guard, plus what was deliberately left alone. B05 shows the
real before/after numbers from this session's own live chromadb/langchain harness run. B06 shows
both honest limits as separate full-weight cards.

**Timing verification before rendering:** summed every `run_time=`/`self.wait()` literal per Scene
class against each beat's measured `actual_duration_s` by hand (same AST-checker pattern this
fellow's sibling reels documented building, kept in the session scratchpad, not part of this
project folder). All 9 landscape scenes matched their measured durations closely on the first pass
— `compile.py`'s own time-stretch to `render_duration_s` absorbs the small remainder, per this
fellow's sibling reels' own documented convention (exact-to-the-millisecond scene timing is not
required).

**GATE A (pre-flight):** all 9 landscape scenes and all 9 vertical scenes individually checked via
`static_scene_check.py --class <Name>` — clean, 0 warn/error for every scene, both aspects, on the
first pass.

**GATE B / GATE W / GATE V (landscape):**
- `./art run` pass: GATE L (beat-mix lint) clean, GATE W (independent WCAG/margin/overlap
  pre-flight) clean on all 9 beats, GATE B (`manim_layout_audit.py --png`, strict) clean on all 9
  beats on the first render pass — no layout warnings this build.
- Review-slate compiled (`2026-11-24-the-chat-that-remembered-what-you-forgot-slate.mp4`, 172.9s).
  Review-slate GATE V: reported the documented burn-in-timestamp-overlay false positive
  (`frames=18 BLOCKER=18 MAJOR=0`, every sampled frame flagged `edge-bleed`) — not trusted at face
  value. Built the true final master manually (`ffmpeg -f concat -safe 0 -i clips/concat.txt -i
  clips/_work/master.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a
  aac -shortest deliverables/landscape/LeakyVectorStore_SaiPranaviJ.mp4`) and ran
  `final_frame_check.py . --mp4 deliverables/landscape/LeakyVectorStore_SaiPranaviJ.mp4 --lenient`
  from inside the reel folder.
- **True-master GATE V, first pass: `BLOCKER=0, MAJOR=0`** — clean, no real defects this build.
  Landscape master confirmed **3840x2160, 24fps, 172.791667s** via `ffprobe`.

**`vertical/scenes.py`:** genuine hand-authored portrait redesign for all 9 beats (rendered at true
2160x3840 / `3840p24` internally), same `T()` helper plus the portrait `config.frame_width` patch —
**verified actually applied at runtime, not just described in the docstring**, the single most
recurring toolkit bug across prior weeks' builds per the house known-bugs list. B02's 3-tile row,
B03's code/singleton/call-panel row, and B06's 2-card row each became stacked columns; B04's
diff-panel/kept-row became a single narrower stacked column.

**`./art vertical`:** scaffolded `vertical/beat_sheet.json`, correctly reusing the hand-authored
`vertical/scenes.py` and the parent's audio (byte-for-byte, via `vertical/mp3/`). The command's own
printed "ONDA CHECK BLOCKED"/"needs native portrait scene916" warnings (exit code 2) turned out to
be the same generic message `shorts.py` prints for every beat regardless of lane that this fellow's
F1 reel already documented as harmless — confirmed by checking the actual written
`vertical/beat_sheet.json` (every beat still `shot.type: GRAPHIC` with the correct `manim.scene`,
`aspect_ratio: "9:16"`) before treating it as a real blocker.

**GATE A/W (vertical):** all 9 vertical scenes clean on `static_scene_check.py` and
`wcag_margin_check.py`, same as landscape.

**GATE B (vertical) — one real defect found and fixed:** first `./art run .../vertical --height
3840` pass: GATE B (strict) found 1 real layout warning on `B04_TwoLineFix` — its closing footnote
bled past the portrait safe bottom edge (`layout_audit.md`'s own reported box:
`[-1.48, -3.47, 1.48, -3.3]`, safe half-height 3.4). The beat's title+diff+kept-row+footnote chain
was top-anchored with no overall height cap — the same top-anchoring defect this fellow's sibling
reels' underfill lessons warn against, here producing edge-bleed instead because this beat's
content ran long. Fixed the same way `B03_SingletonAndCall`'s vertical redesign was already built
proactively: grouped title+diff+kept-cards+footnote into one block, capped its height at 6.6 (the
real portrait safe budget, +/-3.4y / 6.8 total — not the 8.0 frame hard-edge), and centered the
whole group on `ORIGIN`, deferring the title's `Write()` until after the full layout was computed.
Deleted the stale `vertical/manim/B04.mp4` before re-rendering. Re-ran `static_scene_check.py`:
clean. Re-ran `./art run` — B00-B03 skipped (already filled), B04-B08 rendered; GATE B clean on the
second pass.

**Post-build verbatim-accuracy review — 2 real inaccuracies found and fixed:** before considering
this build done, re-checked every on-screen code quote in `B03_SingletonAndCall` (both aspects)
character-for-character against the real, current `rag.py`/`routers/chat.py` on disk (per this
project's hard verbatim-accuracy constraint). Found two real inaccuracies, both in the landscape
`scenes.py` (the vertical redesign happened not to include the affected line):
1. `singleton_line2` read `"def get_rag_engine():"` — the real line is
   `"def get_rag_engine() -> RegulatoryRAG:"`. Dropping the return-type annotation while keeping the
   colon directly after the parens spliced over real text rather than truncating a suffix. Fixed by
   restoring the full real line.
2. `code_line3` read `"  persist_directory=None)"` — the real source has `persist_directory=None`
   and the closing `)` on two SEPARATE lines; merging them onto one display line fabricated a
   character sequence that doesn't appear anywhere in the real file. Fixed by splitting into two
   separate `Text` mobjects (`persist_directory=None` then `)` on its own line), applied to both
   `scenes.py` and `vertical/scenes.py` (which had the same merge).
Both fixes verified with `static_scene_check.py` (clean, both aspects) before re-rendering. Deleted
the stale `manim/B03.mp4`/`clips/B03.mp4` (landscape) and `vertical/manim/B03.mp4`/
`vertical/clips/B03.mp4` (vertical) and re-ran `./art run` for both — GATE A/W/B all clean on the
re-render.

**GATE V, true-master results after the B03 verbatim-accuracy fix (both aspects):**
- Landscape review-slate GATE V: documented false positive again (`frames=18 BLOCKER=18 MAJOR=0`).
  True master rebuilt via the manual `ffmpeg concat` workaround; `final_frame_check.py --lenient`:
  **BLOCKER=0, MAJOR=0.** Confirmed via `ffprobe`: **3840x2160, 24fps, 172.791667s.**
- Vertical review-slate GATE V: same documented false positive (`frames=18 BLOCKER=18 MAJOR=0`).
  True master rebuilt the same way; `final_frame_check.py --lenient`: **BLOCKER=0, MAJOR=0.**
  Confirmed via `ffprobe`: **2160x3840, 24fps, 172.791667s** — identical duration to the landscape
  master (all 9 beats kept, no drops, via `./art vertical`).

**House-style self-audit — gold used as text color, found and fixed (both aspects):** re-read the
house `PALETTE` rule literally ("gold is fill-only, never text") and grepped both `scenes.py` files
for every `color=PALETTE["gold"]` inside a `T(...)`/`Text()` call specifically (as opposed to
stroke/line usage, which is fine). Found 6 real violations per file: B02's zinger, B03's 3 ink-panel
header labels, B05's match-line, B06's closing statement, and B06's `card1` heading text (passed
through `limit_card()`'s shared `color` parameter, which doubles as both panel-stroke and
heading-text color — easy to miss at the call site). Fixed all 12 instances (6 landscape + 6
vertical) by swapping to `teal_on_ink` (the palette's own designated ink-background accent-text
color). Re-rendered the 4 affected beats in both aspects (GATE A/W/B clean, 13 snapshots clean each
aspect), rebuilt both true masters a third time, and re-confirmed GATE V clean on both: **BLOCKER=0,
MAJOR=0**, same resolutions/duration as above. Full narrative in `FRICTIONAL.md`, including a real
gotcha hit this round: a background `ffmpeg` rebuild looked "done" from a fresh file timestamp while
its writer process was still actively running — confirmed completion via `ps -p <pid>`, not just
the file listing, before trusting the result.

Both final masters were personally re-inspected via extracted real frames (not just the build
report): B00's title card, B03's singleton/call-sequence panels with the corrected verbatim code,
B04's real diff, B05's real live-harness table, B08's sign-off — in both aspects. No text-rendering
artifacts, no clipping, no overlap, no 1/3-scale portrait signature, no gold text; "Sai Pranavi J."
(never the full surname) and "@HumanitariansAI" confirmed correct everywhere they appear.

**Deliverables:**
- `deliverables/landscape/LeakyVectorStore_SaiPranaviJ.mp4` (+ `.verified.json`, SHA-256
  `4c18df456e8c15b863c1c83ccca9db67c93e2e58971c7908d000578521ccc51f`)
- `deliverables/vertical/LeakyVectorStore_SaiPranaviJ.mp4` (+ `.verified.json`, SHA-256
  `93b82967c144fd2ad5a7114447b948d95771ce6753c001809e297134bf742c17`)

## Summary — final gate results

| Aspect | Resolution | Duration | GATE V (true final master) |
|---|---|---|---|
| Landscape | 3840x2160 @ 24fps | 172.791667s | 0 BLOCKER, 0 MAJOR |
| Vertical | 2160x3840 @ 24fps | 172.791667s | 0 BLOCKER, 0 MAJOR |

No persistent/unavoidable MAJOR findings remain on either true final master — both are fully clean.
Real defects found and fixed this build: vertical B04 edge-bleed (GATE B, pre-render); 2
verbatim-accuracy inaccuracies in landscape B03's code quotes caught in a post-build review; and
gold used as a text color in 4 beats (both aspects) caught in a house-style self-audit — all
confirmed genuine via direct bounding-box review, character-by-character comparison against the
real source, or a literal re-read of the house palette rule, full narrative in `FRICTIONAL.md`.

Confirmed via `git -C /Users/pranavijs/mycroft status --short`, checked again at the end of this
build: identical to the start-of-session state — only the same two pre-existing, unrelated
`package-lock.json` diffs in other components, nothing in `Regulatory_QA`, no new commits. This
session ran no `git add`/`commit`/`push` in the `mycroft` repo and did not modify anything inside
`/Users/pranavijs/mycroft` or `/Users/pranavijs/humanitarians-youtube/brutalist`.

Publishing not authorized.
