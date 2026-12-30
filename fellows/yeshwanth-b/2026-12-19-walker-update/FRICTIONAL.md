# Frictional Log: Walker Update: Two Live, a Third Proposed

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-12-19.

### What I tried
A progress update on the Mac fix (merged 17 December), the asset ledger (merged 18 December) and a proposed spend budget (Issue #5).

### What stood out
Keeping "live" and "proposed" apart was the main point. Two updates were merged and one was only an idea, so each one carries its own label on screen and nobody has to guess.

### Where it resisted
- The ledger records spending but nothing limits it, and the agent decides how often to retry.
- The film had to keep finished work and proposed work clearly apart.
- Several pages ran into the heading or footer, and some portrait text was too small.

### What was done next
- An optional budget was proposed in Issue #5, with its rules written down before any code.
- Finished work carries a solid LIVE label; proposed work carries an outlined one.
- The merged code was tested again: 19 of 19 edge cases, 6 of 6 publish targets and a clean Mac install.
- The crowded pages were split or re-laid out, and all 242 code lines and table cells were re-checked against their files.

### Who did what
The three contributions, the tests and the script were mine. Claude (Claude Code) built the video from the script, re-ran the ledger code on the saved test data, and wrote the report and slides.

### What I understand now
A record tells me what was spent after it happens. It doesn't stop the next call. To stay in control, the check has to come before the money is spent.

### What comes next
- The spend budget was built the following week and merged as PR #6.

### Evidence
[README](README.md) · [report](REPORT.md) · [Issue #5 text](evidence/issue-5.md) · [EVIDENCE.md](../EVIDENCE.md)
