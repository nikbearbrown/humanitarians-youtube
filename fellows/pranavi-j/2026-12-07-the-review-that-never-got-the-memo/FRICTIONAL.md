# Frictional log — The Review That Never Got the Memo

Contemporaneous build-time log. Written as things happen, not reconstructed afterward.

## 2026-12-07

- **Start.** Reading `I1-VERIFICATION.md` in full. This is the same class of bug as C3 (a
  downstream node reading a stale field after an upstream node started producing a corrected one),
  discovered one layer earlier in the pipeline this time — the `Layer 2 - LLM Re-Score` node, not
  the `High Priority Filter` alert gate H1 already fixed. Framing this reel around "the review that
  never got the memo" to keep it visually/tonally distinct from H1 ("trusted the wrong score") while
  making clear in B02 that these are two sibling nodes in the same pipeline, one updated, one not.
- Read the real, current `scripts/regulatory-intel/workflow.dev.json` directly — confirmed the
  already-committed fix (commit `57f260c`, `feature/regulatory-intelligence-hardening`) is in
  place: `Layer 2 - LLM Re-Score`'s `jsCode` condition is `if (json.impact_level === 'Critical' ||
  json.impact_level === 'High')`, not the old `if (json.urgency_score > 6)`.
- Confirmed via `git diff ea887d4 57f260c -- scripts/regulatory-intel/workflow.dev.json` that the
  commit touches exactly this one `if` condition and nothing else — the Ollama call,
  `detectTriggers()`, the prompt template, fail-open handling, and all 5 output fields are
  byte-identical before and after.
- **Push status check — this week there is no caveat to carry.** Ran
  `git -C /Users/pranavijs/mycroft fetch fork feature/regulatory-intelligence-hardening` and
  `git log fork/feature/regulatory-intelligence-hardening --oneline -3`: confirms `57f260c` is
  already the tip of the fork remote branch. `git diff fork/feature/regulatory-intelligence-
  hardening feature/regulatory-intelligence-hardening --stat` returned empty — local and remote
  are identical. Unlike last week's H1 video, this video states the fix as committed AND pushed,
  with no open item — confirmed via the real remote, not assumed or copied from the task framing
  without checking.
- Confirmed read-only: `git -C /Users/pranavijs/mycroft status --short` shows only the same two
  pre-existing, unrelated `package-lock.json` diffs (`Goal_Setting_System`,
  `Insider_Trading_System`) this fellow's prior reels also found untouched — nothing in
  `scripts/regulatory-intel`. This video build ran no git command beyond read-only
  `log`/`diff`/`status`/`show`/`fetch` in the `mycroft` repo, and did NOT push anything itself (the
  push was already done by the main engineering session before this video build started).

- **Live-DB re-verification (not just citing `I1-VERIFICATION.md`'s numbers):** confirmed
  `psql`/`pg_isready` can reach `localhost:5431`, then ran the exact gate-comparison query against
  the real `regulatory_feeds` table (411 rows, user `pranavijs`, no password needed — local trust
  auth). Old re-score gate (`urgency_score > 6`): 119. New re-score gate (`impact_level IN
  ('Critical','High')`): 131. Newly covered: 12. Newly excluded (regressions): 0. Cross-checked the
  12 newly-covered row ids (112, 115, 153, 322, 326, 338, 347, 356, 364, 483, 555, 1008) against
  both `I1-VERIFICATION.md`'s own list and last week's H1 reel's own re-verified list of the 12 rows
  H1 unlocked — identical ids, confirming the "exact parity with the 131 alerting rows" claim
  directly rather than by citation alone. Captured the full query session verbatim in
  `verification/i1_gate_comparison_output.txt`.

- Generated Kokoro `af_bella` audio for B01-B08 via `generate_audio_kokoro.py` — measured durations:
  B01 23.54s, B02 25.30s, B03 30.70s, B04 19.30s, B05 22.27s, B06 28.63s, B07 11.95s, B08 1.51s.
  B00 is a real silent mp3 (`ffmpeg anullsrc`, requested 4.05s, measured 4.101224s — mp3
  frame-boundary rounding, same as this fellow's sibling reels documented). `generate_audio_kokoro.py`
  skips silent beats entirely (prints "B00 SKIPPED") and does not write `actual_duration_s`/
  `audio_file` back for them — set those two fields on B00 by hand afterward, matching this
  fellow's sibling reels' own documented build pattern. Total measured audio ~167.3s — shorter than
  this series' typical ~180s, driven by B04/B05's tighter, more direct narration (the fix/
  verification beats needed fewer words this time since the mechanism was established in B02/B03).

- **Landscape GATE A:** all 9 scenes checked individually via `static_scene_check.py --class
  <Name>` — clean, 0 warn/error for every scene on the first pass.

- **Landscape `./art run`:** GATE F (paperwork-set check) correctly blocked the very first
  `./art run` attempt with "no FACTCHECK.md" — wrote `FACTCHECK.md`/`SOURCES.md`/`SHOTLIST.md`/
  `PROMPTS.md` (the GATE F required set) before rendering, per the toolkit's own audio-first +
  paperwork-first gate order. GATE L (beat-mix lint) ran, GATE W clean on all 9 beats, GATE B
  (`manim_layout_audit.py --png`, strict) clean on ALL 9 beats on the FIRST render pass. Review
  slate compiled (`2026-12-07-the-review-that-never-got-the-memo-slate.mp4`, 167.5s).

- **Landscape GATE V on the review slate — expected false positive, not trusted at face value:**
  `[gate-v] frames=18 BLOCKER=18 MAJOR=0` — the same documented burn-in-overlay false-positive
  signature this fellow's sibling reels (D1/F1/G1/H1) all hit on the review slate (the slate's
  timestamp/beat-marker overlay trips the edge-safe-area detector). Built the true final master
  manually (`ffmpeg -f concat -safe 0 -i clips/concat.txt -i clips/_work/master.wav -map 0:v -map
  1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -shortest
  deliverables/landscape/ReviewGateDrift_SaiPranaviJ.mp4`) and ran `final_frame_check.py . --mp4
  deliverables/landscape/ReviewGateDrift_SaiPranaviJ.mp4 --lenient` from inside the reel folder,
  per the documented workaround.

- **Landscape GATE V on the TRUE master — three real defects found and fixed:** first pass:
  `BLOCKER=0, MAJOR=6` (2 findings each on 3 beats, sampled at 2 timestamps) — **not** a false
  positive this time. `_qc/REPORT.md` named real `underfill` findings: `B02_SiblingNodesHook` at
  53% safe-area coverage, `B03_StructuralGap` at 48%, and `B05_LiveGateComparison` at exactly 55%
  (at the floor, still flagged), all at or below the 55% canvas-fill floor. Root cause: all three
  scenes used comparatively small fonts/padding/buffs relative to their safe area. Fixed by
  enlarging fonts across all three scenes (+3-4pt on body/code text, +4-6pt on titles/zingers),
  widening panel padding (+0.2-0.3 per panel), increasing inter-element buffs, and tightening the
  outer VGroup arrange buffs slightly (content reads denser without crowding). Re-ran
  `static_scene_check.py` on all three: clean. Deleted the stale `manim/{B02,B03,B05}.mp4`/
  `clips/{B02,B03,B05}.mp4` and re-ran `./art run` — GATE A/B clean on the re-render (B00/B01/
  B04/B06-B08 correctly skipped as already filled).

- **Landscape GATE V on the TRUE master, second pass:** see `BUILD-LOG.md` for the final result
  and `ffprobe` confirmation.

- **Vertical `config.frame_width` patch — verified, not just copied as a comment:** before trusting
  this file's portrait math, confirmed `config.frame_width`/`config.frame_height` are actually
  patched to portrait values at runtime (the `if config.pixel_height > config.pixel_width:` block
  near the top of `vertical/scenes.py`, executed at import time) — the single most recurring
  toolkit bug across prior weeks' builds per the house known-bugs list. GATE A/W clean on all 9
  vertical scenes on the first pass.

- **`./art vertical` — the usual ONDA CHECK warning, confirmed harmless, not re-discovered as a
  real blocker:** the command prints "ONDA CHECK BLOCKED ... needs native portrait scene916" for
  every one of the 9 beats, exit code 2. Checked the actual written `vertical/beat_sheet.json`
  before trusting that message — every beat is still `shot.type: GRAPHIC` with the correct
  `manim.scene` name, exactly as this fellow's F1/G1/H1 reels already documented this generic
  `shorts.py` message as harmless for Manim-lane beats.

- **Vertical GATE V on the TRUE master, first pass — three real underfill defects:** `BLOCKER=0,
  MAJOR=6`. `_qc/REPORT.md` named `B02_SiblingNodesHook` at 55% (flagged right at the floor),
  `B04_TheGateDiff` at 52%, and `B05_LiveGateComparison` at 48% safe-area fill, all at/below the
  55% floor — the portrait redesigns of these three scenes used fonts/buffs sized a little too
  conservatively for the narrower 3.6-wide content budget. Fixed by enlarging fonts (~20-30%) and
  inter-element buffs in all three. Re-ran `static_scene_check.py`: clean. Re-rendered only the
  affected beats; GATE A/B clean.

- **Vertical GATE V on the TRUE master, second pass — a genuine NEW defect caused by the first
  fix, not a leftover:** `BLOCKER=2, MAJOR=0`, both on `B04_TheGateDiff` (`edge-bleed`). Root
  cause, confirmed by reading the scene code rather than guessing: the scene's height cap
  (`if block.height > 6.7: scale_to_fit_height(...)`) only constrains *height* — it never checked
  width — so when B04's fonts grew in the first fix, the diff panel (the widest single element in
  the composition) grew wide enough to cross the portrait safe-width edge, with nothing left to
  catch it. Every other scene in this file happened to still fit under the implicit 3.6-unit
  budget after its own font increase; B04's diff panel did not. Fixed by adding one explicit
  `fit(diff_group, MAX_W)` width-safety call — the same kind of guard every other panel in this
  file already gets implicitly via shorter text. Re-ran `static_scene_check.py` on `B04`: clean.
  Re-rendered `B04` only; GATE A/B clean, all other beats correctly skipped as already filled.

- **Vertical GATE V on the TRUE master, third pass: `BLOCKER=0, MAJOR=0`** — clean. Confirmed via
  `ffprobe`: 2160x3840, 24fps, 167.458333s — identical duration to the landscape master, confirming
  no beat was dropped by any of the three rebuilds.

- Personally re-inspected both real contact sheets (`_qc/contact_sheet.png`,
  `vertical/_qc/contact_sheet.png`) from the FINAL true masters — the title/name cards, the two
  sibling-node panels, the structural-gap diagram, the real diff, B05's live-DB comparison table
  (119/131/12-0, "exact match" parity line, matching the real `psql` output exactly), the honest-
  limit cards, and the takeaway statement — before considering this build done. No text-rendering
  artifacts, no clipping, no overlap, no gold-as-text; "Sai Pranavi J." and "@HumanitariansAI"
  confirmed correct everywhere they appear, both aspects.

- Confirmed `/Users/pranavijs/mycroft` was not modified at any point this session: `git -C
  /Users/pranavijs/mycroft status --short` at the end of this build shows only the same two
  pre-existing, unrelated `package-lock.json` diffs (`Goal_Setting_System`,
  `Insider_Trading_System`) present at the start — nothing in `scripts/regulatory-intel`, no new
  commits, no `git add`/`commit`/`push` run by this session. `57f260c` remains committed AND pushed
  (confirmed via `git fetch fork`, not re-pushed by this session). Nothing inside
  `/Users/pranavijs/humanitarians-youtube/brutalist` was modified either. This session also did not
  touch the sibling STEM video's folder (`2026-12-07-duplicated-gates-two-places-one-rule`), built
  concurrently by a different agent — confirmed by only ever reading/writing paths under this
  reel's own `2026-12-07-the-review-that-never-got-the-memo/` directory.
