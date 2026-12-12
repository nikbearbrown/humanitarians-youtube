# Weekly Report: Closing the faculty review loop

**Author:** Satwik Reddy Sripathi
**Date:** 2026-12-05
**This week:** A faculty reviewer (Evin) returned the chapter reading order with 41 notes. I built the loop that
applies her edits exactly as intended and returns her own file with every change marked.

---

## 1. The question

The system's design says faculty corrections are authoritative. That only holds if each edit is applied as the
reviewer meant it and she can see what happened to each one. How do you apply a reviewer's notes faithfully, and
show her the difference?

## 2. What I found first

She had reviewed an older, 317-row version, sent before nested chapters were removed. The current file has 141
rows and different row numbers, and her two nesting examples were already gone. Her row numbers could not be
used, so every note was applied by chapter pair instead, which is stable across versions.

## 3. What I did

- Translated each note into section-level changes (the reading order is derived from section links) and derived
  the chapter file again, so the edits survive regeneration.
- Applied her nesting rule across the whole file, not only where she marked it.
- Kept the links she explicitly added or strengthened even when they turned out to be nested, and flagged them
  for her, since hiding them would contradict her instruction.
- Marked every link she touched as a faculty decision.
- Built a colour-coded version of her own file showing what happened to every row.

## 4. What I found

- **41 of 41 notes honoured**, checked independently on the output file.
- **317 rows down to 130**: 111 unchanged, 13 changed, 8 removed, 2 added, 183 hidden as nested, 4 flagged to
  confirm, 0 side-effect changes.
- The biggest reductions are late chapters: Ch38 13 to 2, Ch37 12 to 2, Ch31 19 to 9.
- The 4 flagged links all come from her own edits chaining together.

Figure: `data/analysis/faculty_review_summary.png`. Numbers: `data/analysis/faculty_review_summary.json`. Method:
`docs/faculty_review_loop.md`.

## 5. Honest limits

- The four flagged links are her decision; until she answers, the reading order is applied but not approved.
- One reviewer, one round so far.
- The sample roadmaps have not been rebuilt on the new graph yet.

## 6. Status and next

- **Done:** her review applied, verified, and returned as her own file with changes marked.
- **Next:** her answer on the four links, then rebuild the sample roadmaps on the approved graph.
