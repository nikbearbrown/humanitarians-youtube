# BRUTALIST-PROMPT — claude-hai-walker-asset-ledger

Open Claude Code in the `brutalist.art` toolkit root and paste the prompt below. It builds the 16:9 and 9:16 film from this folder's script and evidence. The pipeline is free: no paid calls, and it never publishes.

```text
Build a new ai-explainer reel: claude-hai-walker-asset-ledger.
Title: "Walker: The Asset Ledger, Built and Tested". Channel @HumanitariansAI, skin "claude".
Same spine, compositions and pipeline as the previous Walker reels (claude-hai-walker-weekly and the Walker review):
ClaudeComposerAsk, BrutalistHesitantWriter, WalkerBoard / WalkerBoard916 (runtime/remotion/src/scenes/WalkerReview.tsx),
ClaudeVerdictArtifact, ChannelTitleOutro (+916). Reuse them; add new WalkerBoard blocks only where a beat below needs one.

SOURCE FOLDER (read everything here first):
  F = /Users/yeshwanthbalaji/Documents/AI_Content_submission/github/yeshwanth-b/2026-12-11-walker-asset-ledger
  - F/script.md: the narration, beats B00–B15. Use the narration text exactly as written.
  - F/RECORD.md: the full record of the update. This is the fact source for every claim.
  - F/evidence/: the real ledger files and saved test outputs. Every on-screen record comes from here.
  - Walker code with the change: /Users/yeshwanthbalaji/Documents/Walker/walker (branch feat/asset-ledger)

VOICE: Kokoro am_onyx, speed 0.9, narrating as "Yeshwanth" (first name only on screen and in audio; no surname anywhere).

HARD RULES
1. Every record, number, file name and code line on screen is copied verbatim from the files named below, with
   file:line shown in the frame footer. Never type, invent or round a value. If a beat needs something not
   listed, read it from F/evidence or the Walker repo and cite it. If it isn't there, leave it out.
2. Wording is positive and factual. Use "simulated offline" / "0 paid credits used" for how the paid
   providers were tested. Never use "fake", "faked", "mock", "failed", "bug", "broken", "untested", "gap",
   "problem" or "forgot" anywhere on screen. Walker's own text (for example the w4 spec line "it does not
   ship") may appear verbatim when cited.
3. The film is about the asset ledger. Make the ledger's real content the visual centre: show the actual JSON
   lines, the actual `asset_gen.py ledger` output, and the actual GDD section the agent wrote.
4. No stock footage, screenshots or generated images. Remotion compositions only, rendered at 4K.
5. BrutalistHesitantWriter (B01) types its lines cleanly, with no strike-through corrections in this reel.

BEATS (narration = F/script.md; visuals and verbatim sources below)

B00 ASK · ClaudeComposerAsk
  Composer types: "What did the Walker asset ledger turn into this week?" Answer lines:
  "Built." · "Tested." · "Here's the proof."

B01 BLUF · BrutalistHesitantWriter
  Lines: "Every asset → a receipt." · "1 command → credits + spend." · "Tested offline · 0 paid credits used."

B02 OBSERVED · WalkerBoard
  Left: the three providers and the price range, verbatim from asset-gen/SKILL.md:92 (the Costs line). Right: the w4 sources columns, verbatim from
  gdd/commands/w4.md:27-29 (asset / source / tool or model and version / author or provider / license /
  credit line / hand edits). End card: "asset-gen has the details → now saved."

B03 BUILT · WalkerBoard (code + record)
  1. Code: asset-gen/tools/asset_gen.py:75-76 (the result_json hook, verbatim):
       if _ARGS is not None and (ok or cost_cents):
           ledger.append(_ledger_record(_ARGS, d))
     and asset-gen/tools/ledger.py:14 LEDGER_PATH = Path("design") / "asset-ledger.jsonl"
  2. The file: F/evidence/e2e-gdd/asset-ledger.jsonl. Type its lines in one at a time (6 lines). Highlight on
     line 1 the keys as the narration names them: time, path, provider, model, prompt, refs, params, cost_cents.
  Footer: evidence/e2e-gdd/asset-ledger.jsonl

B04 BUILT · WalkerBoard (terminal)
  Terminal prompt: $ python3 asset_gen.py ledger
  Output: F/evidence/e2e-gdd/ledger_command_output.md verbatim: the 4 table rows, then
  "Total spend: 51¢ across 5 paid calls" and the deleted-file line. Land the camera on "51¢".
  Footer: evidence/e2e-gdd/ledger_command_output.md

B05 BUILT · WalkerBoard (spec text)
  Show the new spec lines verbatim with line numbers:
  - gdd/commands/w4.md:31-34 (rows for generated assets come from asset_gen.py ledger …)
  - gdd/commands/g1.md:12-14 (a ledger file with no row …) and g1.md:16 (VERSION BLOCK … total spend from the ledger)
  - asset-gen/SKILL.md "## Ledger" paragraph (the License reads UNKNOWN sentence)
  End card: "License: confirmed by a person."

B06 BUILT · WalkerBoard (three numbers)
  From F/evidence/diffstat.txt: "1 new file · ledger.py · 106 lines" · "6 files edited · +80 −9" · "0 new dependencies".
  Footer: evidence/diffstat.txt · base upstream/main a596b23

B07 TESTED · WalkerBoard (test log)
  F/evidence/tests/edge_cases.txt: scroll the PASS lines (19), land on "19 checks passed (with rig-timeout cases)".
  Then F/evidence/tests/parallel_writes.txt: "60 lines, all valid JSON".
  Footer: evidence/tests/edge_cases.txt · parallel_writes.txt

B08 TESTED · WalkerBoard (matrix + Mac)
  F/evidence/tests/publish_matrix.txt as a 3×2 grid (Godot/Bevy/Babylon × Claude/Codex), each cell "published · 0
  unrendered · ledger.py intact".
  Then F/evidence/tests/mac_install.txt lines: "pip install exit: 0", "imports: OK",
  "CoreMLExecutionProvider available: True", "rembg_matting.py exit: 0", and the image pair
  F/evidence/tests/rembg_in.png → rembg_out.png (cut-out on a checkerboard).

B09 TESTED · WalkerBoard (end to end): the centrepiece
  Flow: "published test game" → "/gdd w4 silent" (fresh agent, Walker's instructions only) → the section it wrote.
  Then show F/evidence/e2e-gdd/11b-art.md lines 101-104 (the 4 table rows). Show only the columns
  Asset · Tool or model · Provider · License · Cost; crop the Hand edits column. Then
  F/evidence/e2e-gdd/decisions.md lines 9-11 (D-02, D-03, D-04), cropped to ID + the first clause.
  End card: "4 rows · 51¢ · 3 license decisions logged".
  Footer: evidence/e2e-gdd/11b-art.md · decisions.md

B10 TESTED · WalkerBoard (improvement)
  Code: asset-gen/tools/asset_gen.py:417 verbatim:
    charged = total_cost if "animate_rig_task_id" in sidecar else preset["cost_cents"]
  Then the AFTER block of F/evidence/tests/rig_timeout_before_after.txt: the JSON line with "cost_cents": 55 and
  the table row "tripo3d v3.1-20260211 + animate_rig biped … 55¢". Show the AFTER block only.
  Card: "Rig timeout → cost + model recorded · same as glb".

B11 NEXT · WalkerBoard
  Card: "Next: a 2¢ live check". Under it, the two commands from F/RECORD.md section 6 (the asset_gen.py image
  line and the asset_gen.py ledger line), verbatim. Footer: "Tests ran offline · 0 paid credits used".

B12 NEXT · WalkerBoard
  Flow: Record → Test → PR. Then the evidence folder tree (list F's files: RECORD.md, script.md, slides.html,
  evidence/…) with the path fellows/yeshwanth-b/2026-12-11-walker-asset-ledger. Mark Issue #3 with the GitHub mark.

B13 VERDICT · ClaudeVerdictArtifact
  Recap page: Receipt per asset · Credits + spend in one command · 19/19 · 6/6 · end-to-end ✓ ·
  1 improvement (rig cost) · Next: 2¢ live check + PR.

B14 HANDOFF · ClaudeComposerAsk ("Your turn")
  Composer types the B14 prompt from F/script.md; two "look for" lines:
  "Every license comes from a confirmed source." · "Every cent points back to a ledger line."

B15 OUTRO · ChannelTitleOutro: "Walker: The Asset Ledger, Built and Tested" · @HumanitariansAI

PIPELINE (same as the weekly reel)
  author beat sheet from F/script.md → Kokoro audio (speed 0.9) → finish sheet → remotion_scenes →
  ./art final <reel> --height 2160 --fps 30 → ./art vertical <reel> (native 9:16 page breaks) →
  ./art final <reel>/vertical --height 3840 --fps 30.

DELIVERABLES (write these into F, alongside the existing files; don't overwrite RECORD.md, script.md or slides.html)
  - SHOTLIST.md: one row per beat with start, length, composition, and what the viewer sees (same table as the weekly reel).
  - FACTCHECK.md: every on-screen claim → its source file:line. Every row must resolve.
  - SOURCES.md: the evidence files and repo lines used.
  - beat_sheet.json, beat_sheet_vertical.json.
  - Exports: 16:9 master (3840×2160) and 9:16 (2160×3840) in <reel>/exports. I upload them to Drive myself.

QC BEFORE FINISHING
  - Read frames from every beat in both masters.
  - Every visible value matches its cited evidence line exactly.
  - No banned word from rule 2 appears in any frame or doc.
  - "Yeshwanth" only, never a surname.
  - The ledger content (B03, B04, B09) is legible at 9:16.
```

## Evidence the prompt points to

| Beat | File | What's shown |
|---|---|---|
| B03 | `evidence/e2e-gdd/asset-ledger.jsonl` | the 6 real ledger lines |
| B04 | `evidence/e2e-gdd/ledger_command_output.md` | the `ledger` command's table and 51¢ total |
| B06 | `evidence/diffstat.txt` | 1 new file, 6 edited, +80 −9 |
| B07 | `evidence/tests/edge_cases.txt`, `parallel_writes.txt` | 19/19, 60/60 |
| B08 | `evidence/tests/publish_matrix.txt`, `mac_install.txt`, `rembg_in.png`, `rembg_out.png` | 6/6 publish, Mac install, cut-out |
| B09 | `evidence/e2e-gdd/11b-art.md`, `decisions.md` | the agent's sources table and license decisions |
| B10 | `evidence/tests/rig_timeout_before_after.txt` | the rig timeout recorded at 55¢ with its model |
