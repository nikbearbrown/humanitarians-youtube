# Frictional Log: Walker Review

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-12-01.

### What I tried
A review of Walker: what it does, three problems reproduced from the repository, and three proposed fixes.

### What stood out
Reproducing each problem made the review stronger. One thing that looked like a problem, leftover placeholders, turned out to be fine in all six published versions, so it was left out.

### Where it resisted
- The design skill names Godot even in a repository published for Bevy.
- The asset tool's requirements could not be installed on a Mac, because they listed NVIDIA packages.
- Walker has no tests or automatic checks.
- The first two cuts of the video used the wrong format.

### What was done next
- A script was written that reproduces each claim against `origin/main`, read-only.
- A suspected placeholder problem was checked, found not to exist (0 across all 6 published versions), and not reported as a fault.
- The film was rebuilt in the toolkit's explainer format.

### Who did what
I decided the review, the three problems and fixes, the brief and the format. Claude (Claude Code) checked each claim against the repository, wrote the evidence script, built the scene, the narration timing and both cuts, and wrote the records.

### What I understand now
Before changing someone else's framework, I need to show the problem clearly and keep the fix small. A claim anyone can run for themselves is much easier to agree with than an opinion.

### What comes next
- The Mac fix came next and is now merged as PR #2.
- Propose the engine-specific design text and automatic tests.
- Raise how the Mac fix affects Windows users.

### Evidence
[README](README.md) · [fact-check](FACTCHECK.md) · [evidence](evidence/) · [EVIDENCE.md](../EVIDENCE.md)
