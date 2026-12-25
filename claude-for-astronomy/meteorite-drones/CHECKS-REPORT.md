# CHECKS-REPORT — Ep. 22, *Fly Higher.*

| Gate | What it checks | Result |
|---|---|---|
| **P** | human pedagogy signature | PASS — `PEDAGOGY.md`, signed Om Mali, 18/12/2026 |
| **L** | beat mix / lint | `[beat-lint] clean` |
| **A** | render-free scene stub | **10 / 10 clean**, 0 warn, 0 error |
| **W** | WCAG contrast + safe margins | **10 / 10 clean** |
| **B** | pixel layout, `--curve-strict`, both aspects | **20 / 20 clean** after one fix (below) |
| **F** | paperwork present and non-empty | PASS, both the reel root and `short/` |
| **V** | rendered frames, both 4K masters | **0 BLOCKER / 0 MAJOR**, 28 frames each |
| **T** | type check | **NOT RUN — `runtime/scripts/type_check.py` behaviour unverified on this reel; recorded, not claimed as passed** |

Remotion prop audit: **0 unknown props** across all four compositions, checked
against the live zod schemas in `runtime/remotion/src/scenes/`.

---

## Defects found and fixed

1. **B05's panel captions sat on the plate's bottom rule (portrait).**
   They were hung from `PANEL_BOT_DY` — the *panels'* lower edge, 0.315 of the
   plate height from centre — while the plate's frame runs to 0.5. In portrait
   all three crossed it and GATE B called them text-on-curve. Only the
   *horizontal* mapping needs the generator's coordinates; the vertical one
   needs the frame. Re-anchored to the plate's own bottom edge, clearing it by
   0.20 (landscape) and 0.26 (portrait).

2. **`wall`-style accent avoided before it was drawn.** `gsd.png` was
   specified with no terracotta at all, because the beat's claim is that the
   4-px panel is unrecognisable. This is Ep. 21's coloured-needle defect,
   designed out rather than found later.

3. **The duration prop was the wrong key, in every episode since Ep. 06.**
   `Root.tsx` reads **`durationSeconds`** in `calculateMetadata`;
   the beat sheets have always passed `durationInSeconds`, which zod silently
   strips. Every Remotion beat therefore rendered at its composition's default
   length (30 s / 20.2 s / 34 s) and was trimmed back by
   `remotion_scenes.extend_clip_to_duration`.
   **Verified harmless for these three components** by reading their source:
   `ClaudeComposerAsk` and `BrutalistHesitantWriter` build absolute timelines
   from `fps` and their own parameters, and `ClaudeVerdictArtifact` uses
   `durationInFrames` only for multi-page `lectureLayout`, which this reel does
   not use. Fixed anyway — it is the correct key and it stops the renderer
   drawing 30 s to keep 11. Recorded in `beat_sheet.json → metadata.remotion_note`.

4. **The outro's period hung below the baseline**, **B06's products were set
   on two baselines**, and **its words were welded to the multiplication
   sign** — three typographic defects that every gate passed. See
   `VISUAL-QC.md` 1-3.

5. **B03, B07 and B09 were top-clustered**, leaving about a third of the
   frame empty. Plate canvases regenerated taller and the plate anchor
   derived from the plate's own height in both aspects. `VISUAL-QC.md` 4.

6. **`field.png` drew a ~13 km² ellipse beside a caption saying 20 km².**
   The grid step is now derived from the area, and the generator prints the
   implied area. No gate can see this class of error. `VISUAL-QC.md` 5.

7. **`brandLabel` was missing from the verdict card.** It is in the schema and
   renders bottom-right. Added — LOGO LAW. (The `…916` variant does not
   destructure it, so it appears in landscape only; not a wrong-channel risk.)

## Known gaps, stated rather than hidden

- **The `*916` compositions carry no `calculateMetadata`.** They render at a
  fixed default length in portrait regardless of the prop, and are trimmed to
  the beat. A toolkit gap, not a reel gap.
- **Remotion is behind.** `remotion_scenes.py` warns: 4.0.535 installed,
  4.0.549 latest. REMOTION VERSION LAW asks for the newest stable. Upgrading
  the shared toolkit mid-build would oblige a re-render and re-gate of every
  shipped reel, which is outside this reel's scope — flagged, not silently
  skipped.
- **GATE T did not run.** Recorded above.
