# FRICTIONAL — Fewer Bits, Smaller Models

Append-only. Newest entry at the bottom.

## 2026-11-17 — Research begun; paired production blocked

The user selected Jacob et al., CVPR (2018), and authorized the full pipeline without an audio checkpoint. The official CVF proceedings PDF downloaded successfully to the temporary research folder and extracted with pdftotext -layout. Research is not signed off; no FACTCHECK, script, audio, scene, or master has been finalized.

Proposed editorial decisions: explain r = S(q - Z), equation (1), proceedings p. 2706; distinguish 8-bit weights/activations from 32-bit accumulators and biases (pp. 2705–2707); do not imply every operation uses eight bits. Explain storage arithmetic as arithmetic per represented value, not a measured fourfold whole-file reduction for a specific deployment. Any measured example should use one matched row pair in Table 4.4, p. 2711: the paper's modified MobileNet SSD, COCO object detection, Snapdragon 835, specified depth multiplier and core, single-threaded as stated on p. 2710. These are research candidates, not approved on-screen claims.

Decision: omit the data-center-energy connection. The source concerns mobile inference and reports latency/accuracy; this work has not verified an energy measurement supporting a quantified power claim. No speed number may be generalized to other hardware or models.

The companion reel cannot yet meet HANDOFF's journal-page verification requirement because its version of record is subscription-gated. No paired build was started. A process inventory also showed an active MLB sweep and low available RAM; no heavy render was launched or MLB process changed.

No by-eye fixes or narration rewordings have occurred because those stages have not started.


## 2026-11-17 — User waived source verification; production resumed

The user said: “You don't have to verify sources. Just do the videos.” Decision: use accessible source texts and disclose their limitations in FACTCHECK rather than claim source verification. Geirhos references retain manuscript locations; they are not silently converted to journal pages. No additional approval checkpoint is introduced. All production quality gates remain unchanged.

Editorial decisions: general-audience narration, original diagrams, twelve beats and a silent seven-second outro. Use the authors’ own stars/moons toy example; omit all third-party shortcut anecdotes. Quantization uses the affine mapping and one matched COCO detector comparison; omit energy claims and universal speed claims. Shorten portrait Composer segments to “Shortcut Learner” and “Fewer Bits”; retain full outro titles. Both ratios have their own arrangement. No claim is made that a waived check passed.


## 2026-11-17 — User waived source verification; production resumed

The user said: “You don't have to verify sources. Just do the videos.” Decision: use accessible source texts and disclose their limitations in FACTCHECK rather than claim source verification. Geirhos references retain manuscript locations; they are not silently converted to journal pages. No additional approval checkpoint is introduced. All production quality gates remain unchanged.

Editorial decisions: general-audience narration, original diagrams, twelve beats and a silent seven-second outro. Use the authors’ own stars/moons toy example; omit all third-party shortcut anecdotes. Quantization uses the affine mapping and one matched COCO detector comparison; omit energy claims and universal speed claims. Shorten portrait Composer segments to “Shortcut Learner” and “Fewer Bits”; retain full outro titles. Both ratios have their own arrangement. No claim is made that a waived check passed.

## 2026-11-17 — Narration length and equation layout

The first Shortcut Learner audio measured about 2:04 including the outro, above the intended range. Decision: shorten repetition in B02/B04/B08/B09/B10 and regenerate those beats with fresh alignment; do not retime clips by hand. Also tighten quantization B03/B06/B08/B10 before final audio. All changes retain the explanatory claims and cue anchors. The portrait equation receives the full width of its panel so MathTex stays readable; other portrait icons sit alongside wrapped labels. Source-ledger and generated-body refreshes may repeat an identical earlier decision-log entry; existing append-only history is preserved.


## 2026-11-17 — User waived source verification; production resumed

The user said: “You don't have to verify sources. Just do the videos.” Decision: use accessible source texts and disclose their limitations in FACTCHECK rather than claim source verification. Geirhos references retain manuscript locations; they are not silently converted to journal pages. No additional approval checkpoint is introduced. All production quality gates remain unchanged.

Editorial decisions: general-audience narration, original diagrams, twelve beats and a silent seven-second outro. Use the authors’ own stars/moons toy example; omit all third-party shortcut anecdotes. Quantization uses the affine mapping and one matched COCO detector comparison; omit energy claims and universal speed claims. Shorten portrait Composer segments to “Shortcut Learner” and “Fewer Bits”; retain full outro titles. Both ratios have their own arrangement. No claim is made that a waived check passed.

## 2026-11-17 — Width wording and runtime

Changed B07 from 'half depth' to 'half width': the depth multiplier controls channel width, and 'half depth' could imply fewer layers. Keep DM 50% on screen for the exact table setting. Regenerate and realign B07. Tightened repetition throughout because the first voice pass ran about 2:13; the intended runtime matters more than hitting the approximate word-count guide. No audio is time-stretched. B07/B08 label their icons illustrative while their numerical values remain the Table 4.4 data.


## 2026-11-17 — User waived source verification; production resumed

The user said: “You don't have to verify sources. Just do the videos.” Decision: use accessible source texts and disclose their limitations in FACTCHECK rather than claim source verification. Geirhos references retain manuscript locations; they are not silently converted to journal pages. No additional approval checkpoint is introduced. All production quality gates remain unchanged.

Editorial decisions: general-audience narration, original diagrams, twelve beats and a silent seven-second outro. Use the authors’ own stars/moons toy example; omit all third-party shortcut anecdotes. Quantization uses the affine mapping and one matched COCO detector comparison; omit energy claims and universal speed claims. Shorten portrait Composer segments to “Shortcut Learner” and “Fewer Bits”; retain full outro titles. Both ratios have their own arrangement. No claim is made that a waived check passed.

## 2026-11-17 — Native portrait preparation

Use the same narrowly validated pending-parent-media handling as Shortcut Learner when deriving the portrait sheet before Manim media exists. Preserve the stock derivation record; do not claim it passed. Render original portrait scenes, pass all production gates, and verify actual masters.

## 2026-11-17 — Static checker compatibility

Gate A rejected a network icon because its stub does not implement numeric Dot.get_x(); subtraction produced a TypeError. Fix: build connections from the explicit numeric point arrays already used to place the dots. The real drawing is equivalent. Gate A was rerun on the affected prototype and passed; full affected-scene prechecks remain required. No checker or threshold was modified. Moved low-resolution Manim checks ahead of the 4K opener rendering so useful QC can proceed while the MLB render slot is occupied.


## 2026-11-17 — User waived source verification; production resumed

The user said: “You don't have to verify sources. Just do the videos.” Decision: use accessible source texts and disclose their limitations in FACTCHECK rather than claim source verification. Geirhos references retain manuscript locations; they are not silently converted to journal pages. No additional approval checkpoint is introduced. All production quality gates remain unchanged.

Editorial decisions: general-audience narration, original diagrams, twelve beats and a silent seven-second outro. Use the authors’ own stars/moons toy example; omit all third-party shortcut anecdotes. Quantization uses the affine mapping and one matched COCO detector comparison; omit energy claims and universal speed claims. Shorten portrait Composer segments to “Shortcut Learner” and “Fewer Bits”; retain full outro titles. Both ratios have their own arrangement. No claim is made that a waived check passed.

## 2026-11-17 — Explain the speed mechanism explicitly

Expanded B04 to explain that integer inference takes advantage of fast integer circuits on suitable processors, rather than merely naming integer arithmetic. This follows the Figure 1.1c framing on p. 2705, and preserves the hardware caveat. Regenerate B04 and realign before the bits reel is derived or prechecked. The added explanation brings its narration closer to the intended runtime without adding an unsupported universal speed claim.


## 2026-11-17 — User waived source verification; production resumed

The user said: “You don't have to verify sources. Just do the videos.” Decision: use accessible source texts and disclose their limitations in FACTCHECK rather than claim source verification. Geirhos references retain manuscript locations; they are not silently converted to journal pages. No additional approval checkpoint is introduced. All production quality gates remain unchanged.

Editorial decisions: general-audience narration, original diagrams, twelve beats and a silent seven-second outro. Use the authors’ own stars/moons toy example; omit all third-party shortcut anecdotes. Quantization uses the affine mapping and one matched COCO detector comparison; omit energy claims and universal speed claims. Shorten portrait Composer segments to “Shortcut Learner” and “Fewer Bits”; retain full outro titles. Both ratios have their own arrangement. No claim is made that a waived check passed.

## 2026-11-17 — Make the parentheses audible

Reworded B03 as an ordered operation: subtract the zero point from the code, then multiply by the scale to recover the real value. The earlier 'scale times the code minus a zero point' could sound like S*q-Z rather than S*(q-Z). Changed the scale cue to 'multiply by', regenerated B03 and realigned. This is a wording correction before the bits precheck, not manual timing adjustment.

## 2026-11-17 — Discarded an ambiguous preview log

An interrupted preview shell left an orphaned child, and a reused log acquired null-byte gaps from overlapping writers. These were low-resolution preview processes, not concurrent 4K builds. Stopped only this round's own preview processes, confirmed none remained, archived the ambiguous log, and restarted full prechecks against the corrected sources. Added an exclusive preparation lock. No ALL CLEAR result from the collided log is treated as final evidence.

## 2026-11-17 — By eye: one larger equation

Landscape B03 repeated the equation in a smaller MathTex icon and again in its text label. Remove the duplicate text equation, keep 'real value ↔ code' as the explanation, and enlarge the actual MathTex formula. The portrait formula already uses the full panel width. Reassemble from the body and recheck B03 in both ratios, then inspect the revised frames. No narration or numbers change for this visual correction.

## 2026-11-17 — Native preview review completed

The full precheck says ALL CLEAR in both ratios. Inspected all B01–B10 cue ends and two outro frames per ratio (64 frames). Labels, numerical values, units/context, arrows, margins, source footers and outro details are legible. The sole visual correction is the larger, non-duplicated B03 equation recorded above; B03 must be rechecked and viewed after that change. B00 remains queued behind the occupied MLB render slot.

## 2026-11-17 — Equation and voice checks completed

Revised B03 precheck says ALL CLEAR in both ratios. Viewed its three cue ends again: there is one prominent MathTex formula, the explanation is separate, and no element overlaps. Compared all eleven unprompted Whisper transcriptions with current narration. Numerical readings are correct; COCO/cocoa, MobileNet/mobile net, digits, punctuation and hyphenation are orthographic differences with the same speech. No transcription-driven rewrite was needed. Saved the reviewed comparisons in _qc/voice-review.json. Composer openings and full 4K production remain queued behind the active MLB test.

## 2026-11-17 — Preproduction complete; starting sequential masters

The MLB test finished naturally; no MLB process or schedule was changed. Four native 4K Composer openers were rendered one at a time. Inspected each at 0.35 seconds, 50% and 85%: titles fit, questions and three output lines are visible, and the openings are not blank. Every beat in both ratios has now been inspected. Current voice comparisons and all full/affected-scene prechecks are complete at default strictness. Start one sequential four-master chain with explicit :land/:portrait suffixes, ART_QC=1 and ART_STRICT=1. Final export verification, full-4K formula inspection, receipts and filing remain pending.

## 2026-11-17 — Lead-in check: preserve the silent-outro distinction

The landscape master's stock leadin.py summary printed 0.00%. Read its complete per-beat output: only B11 was 0.00%; all eleven narrated beats were positive (minimum 0.39%). HANDOFF explicitly accepts the silent outro's early fade and requires nonblank narrated openings. Keep the stock checker unchanged, save its full output and all beat values, and report the narrated minimum separately from the overall minimum. This is the prescribed scope, not a relaxed threshold. Also inspected the equation in the actual landscape 4K master at 35 seconds: formula, labels, arrows and footer are crisp and separated.


## 2026-11-17 — Verified delivery filed

Both clean masters are filed with current receipts. Durations: 112.58 s / 112.58 s. Native detail min/median: 4.6×/4.7× landscape and 4.9×/5.1× portrait. Each ratio has 30 cues and zero late cues, exact scene lengths, positive narrated opening ink, and clean-master Gate V zero blockers/majors. Final contact sheets and outro details were inspected. Master and all recorded input hashes matched before filing; receipt output paths were updated. No uploads, commits, pushes, toolkit edits or MLB changes. Source verification remains explicitly waived, not reported as passed.
