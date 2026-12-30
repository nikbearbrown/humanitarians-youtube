# Frictional Log: Walker Weekly: the Mac Fix and the Ledger Proposal

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-12-07.

### What I tried
A weekly update on two things: the Mac install fix (PR #2) and a proposal to record every generated asset (Issue #3).

### What stood out
The Mac problem was very concrete. The install stopped because two NVIDIA packages have no macOS version, and three changed lines were enough to fix it for Mac without changing what Linux and Windows get.

### Where it resisted
- Walker's requirements fail to install on a Mac, because two NVIDIA packages have no macOS version.
- The design skill needs a source and license for every asset, but the asset tool did not save those details, so the table relied on the agent's memory.
- Some wording in the brief was too strong, such as "nothing is written down"; 3D jobs do save a resume file.

### What was done next
- The requirements now choose packages by platform. On a fresh Mac setup, the install, imports and a real cut-out all worked.
- The ledger was proposed as an issue first, not built.
- The brief's wording was corrected in the film and the slides.

### Who did what
The Mac fix, the ledger proposal and its open question, the 17-slide brief and the format were mine. I also had the logo replaced with a plain text handle. Claude (Claude Code) checked the claims, wrote and ran the evidence script, extended the scenes, and built both cuts, `slides.html` and the records.

### What I understand now
Writing the proposal first makes the building easier. Once the problem, the scope and the open question are on one page, people can react before any code exists.

### What comes next
- PR #2 was merged on 2026-12-17.
- The ledger was built the following week as PR #4.
- Test the install on Linux and Windows.

### Evidence
[README](README.md) · [report](REPORT.md) · [Mac test](evidence/mac-test.txt) · [EVIDENCE.md](../EVIDENCE.md)
