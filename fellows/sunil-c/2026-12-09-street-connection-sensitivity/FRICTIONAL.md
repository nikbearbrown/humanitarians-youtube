# Frictional log

## December 9, 2026 — street connection sensitivity

**Tried / expected:** Extend the speed study by keeping the same buildings, shops, maps and seeds while changing how features join streets. First reproduce the old junction results, then compare nearest street points.

**What resisted:** The old geospatial environment still stalled on imports. Chicago generated graph files were not separately archived in the shop-access stage. Reused the exact Seattle generated snapshots under translation of the identical footprint, checking every saved display geometry and all 7,008 original access estimates before calculating the new effects.

**Correction:** The independent endpoint oracle caught an arclength fraction slightly above one from floating-point rounding. Clamped fractions to the physical interval, added a regression test and reran the study and audit. Preserved the failed preliminary run outside the published results.

**What is understood:** Short-budget coverage can change even when baseline-speed coverage is stable. Some routes get longer, and both access methods remain unverified geometric assumptions. Direct same-street paths and original graph topology both matter.

**Assistance:** An AI coding assistant implemented the geometry/routing work, independent audit, tests, report and documentation. The user directed the study and submission. Human review and real-entrance validation remain separate.

**Code/evidence:** [project commit 302d204](https://github.com/sunil8446/walkable-cities/commit/302d2044d64469de81552dcfe7b9656ac299aea5), [verification](verification.json), [QA record](qa_checks.json). The source commit is private and requires access.

## December 10, 2026 — report submission preparation

Reviewed the current fellows format and the feedback on the earlier report. Added an indexed in-progress weekly report, separate individual/group project fields, known technical/reporting contacts and an evidence table. Kept missing hours, slides and video evidence explicit.

Packaged the demo for public review without private-repo access. Only evidence-link destinations changed; embedded analysis data and JavaScript are identical to the source report. Prepared a lossless compressed artifact and a small hash-checking restore helper because large transfers had failed. Verified all copied numeric files and the restored report. No new research result or weekly hours were added during this packaging work.

The new report PR is being submitted at the user's request. The subsequent approval email is a request for review, not evidence that approval has already been received.
