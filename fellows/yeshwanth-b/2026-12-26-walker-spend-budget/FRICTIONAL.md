# Frictional Log: The Spend Budget

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-12-26.

### What I tried
Build the optional budget from Issue #5: a paid call that would go over it is refused before the provider is contacted, and the agent stops and asks (PR #6).

### What stood out
The budget itself was the simple part. The bigger job was the ledger underneath it, because a budget that counts from wrong numbers can't protect anyone. That is why the missed charges were fixed before the PR was opened.

### Where it resisted
- The budget depends on the ledger, and some charges were recorded as 0¢: jobs stopped partway, downloads that failed, and images delivered but not saved.
- A rig that timed out early and was then resumed was recorded as 30¢ instead of 55¢.
- Jobs that Tripo3D had banned or expired were polled for 10 minutes.

### What was done next
- The charge paths were checked and fixed in the same PR, and each 3D charge is now recorded once.
- Banned and expired jobs now stop at once.
- Offline tests passed: 46 of 46 budget checks and 64 of 64 charge checks. They passed again after the merge.
- Before the charge fixes, a fresh agent with 20¢ was asked for 28¢ of images. It made 14¢ worth, then stopped and asked.

### Who did what
The proposal, PR #6 and the script were mine, and I asked for all the faults to be fixed before the PR was opened. Claude (Claude Code) wrote the code and tests, found the missed charges, built the video from the script, and wrote the report and slides.

### What I understand now
A limit is only as good as the numbers behind it. The agent can do the work, but the decision to spend more should stay with the person, so it has to stop and ask.

### What comes next
- Run a live check with a real key (about 2¢).
- Look at how a resumed job counts against the budget.
- Record image and video calls that are stopped partway.

### Evidence
[README](README.md) · [report](REPORT.md) · [test results](evidence/tests/) · [EVIDENCE.md](../EVIDENCE.md)
