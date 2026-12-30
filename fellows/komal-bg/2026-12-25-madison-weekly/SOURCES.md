# SOURCES — Madison Weekly — Dec 25.

Internal research. Collective Madison voice. No teammate names.

## Rails spoken on film

1. **Eleven Rows Left** slides. `eleven-rows-left-2026-12-18-slides.html`.
   Madison weekly deck: plan to finish testing Gavia, and why in this
   order. Kick line on the title: week of December 18, 2026 (last week's
   field notebook, this week's plan). Used here as Madison week
   **December 21–25**. Title slide names a teammate — not used. Repo
   links on the last slide — not spoken, not on the cut.

2. **Where it stands.** Gavia 0.7.0, tested by hand on December 14.
   56 passed · 3 worked with a catch · 2 failed · 6 not tested yet.
   All 15 automated suites pass. Source cited on the slide:
   Gavia-test-checklist-2026-12-14.xlsx (evidence/tally.py).

3. **Eleven left.** 67 − 56 = 11. Split: 2 failed + 3 with a catch + 6
   not tested. Done means every row checked, and none failing.

4. **Step 1 · storage.** Finder leaves `.DS_Store`. Use default then
   nests `~/Library/Gavia/Gavia`. Issue #1 (Medium). Fix: ignore that
   file when a folder is called empty; add a test with one in it.
   Diagram on the slide (expected vs what happened).

5. **Step 2 · Vegnet.** Open-water photo; Gavia 0.7.0 UI: two Common
   reed boxes at 43% and 30%; cutoff 25% (`veg_v1.json`
   `confidence_threshold: 0.25`). Measure on open-water photos, then
   train with water as a negative, or raise the cutoff. Browser preview
   build of the real output — used on the cut.

6. **Step 3 · three catches as 0.7.1.** Model menu keys (Issue #3);
   scroll on page change (Issue #5); audio player after file deleted
   (Issue #4). One release; a version newer than 0.7.0 unlocks row 67.

7. **Step 4–5.** Five remaining checks by hand; narrow-window menu
   covered by a SiteHeader unit test (row 6). Then re-run all 67 checks
   and all 15 suites on the new version.

## What this reel does not claim

- That the eleven rows are closed this week.
- VeriScope / TwiBot-20 / live Instagram (that was Dec 18).
- Teammate names. GitHub URLs.

Distinct from: *Madison Weekly — Dec 18.* *The Chat Ad.*
