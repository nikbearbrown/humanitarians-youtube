# FRICTIONAL — Week10 · Proofreading the paper: almost ready

Append-only. Add new dated entries at the bottom. Never rewrite an earlier one.

---

## Week ending 2026-11-20 · *written later, on 2026-12-08*

**Working on**
- Proofread the 15-page external build of the paper (`Raman_Effect (1).pdf`, 2026-11-20) (`report.md` L1).
- Checked it against the earlier proofread's findings, then re-verified the numbers against the run files (L9–27).

**Tried / expected**
- Verdict: much closer, but not ready yet (L3).
- Fixed since the last proofread (L11–20):
  - no more "[?]" citations, and all 47 references resolve;
  - Fig. 5 and Fig. 9 replaced;
  - treatment accuracy now consistent across text, abstract, Table IV and Fig. 6.
- Re-verified §IV-A, §IV-B, §IV-E, Tables II and V, parameter counts and run times against the runs (L22–27).

**Where it resisted → what I did next**
- **The PDF was built from a newer source than the repo copy.** The local `main.tex` and `references.bib` are out of date. Flagged that the Overleaf source has to be synced back before anyone edits locally (L5).
- **Five blockers remain** (L31–66):
  - B1: five figures embed Type 3 fonts, which IEEE PDF eXpress rejects, and their generating scripts aren't in the repo.
  - B2: the Fig. 8b "fine-tuning gain" compares epoch-1 training accuracy with test accuracy.
  - B3: Fig. 8a and the SNR numbers can't be traced. The noise sweep has no run directory and no script.
  - B4: the MRSA ROC-AUC (0.983 / 0.971) can't be verified, because the runs save no probability scores. The reported operating points don't sit on the plotted curves.
  - B5: Contribution 1 claims a single-factor comparison that §III-C says it isn't, and the conclusion overclaims.
- **15 should-fix items** that a reviewer will likely raise (S1–S15). These include an overfitting story that contradicts the training logs (S1), early stopping hidden in Fig. 9 (S2), and untested causal and performance claims (S6, S7, S9) (L70–132).
- **22 minor typesetting items and reference-metadata errors** (C1–C22; refs [3], [14], [17] and others) (L136–178).

**Claude / others**
- The PDF is an external build, made from a newer Overleaf source than the repo copy (L1, L5).
- The report doesn't record who wrote which part of the proofread. Nothing here is attributed beyond what the report states.

**Understand now / still don't**
- Now: several headline numbers can't be traced to a script or run (the noise sweep, the ROC-AUC), and that is a blocker in itself, separate from whether the numbers are right (L45–58).
- Still don't (L182–186):
  - Ho et al.'s numbers (S13, S14), because the Nature page needs a login.
  - Whether the public GitHub repo contains the scripts the paper promises.
  - Figure quality at print size. Tick labels are about 4–5 pt.

**Evidence:** [`report.md`](report.md)

### Git Commits

- None on branch `amosj` this week. The work was a review of the external PDF, and the local paper source was out of date (L5).
