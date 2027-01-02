# Frictional Log: The Playtester, Proposed

## 2027-01-02: entry written after the work

**Record provenance:** written on 2027-01-02, after the proposal and the video, from the records in this folder, and drafted with Claude's help.

### What I tried
Propose a playtester for Walker (Issue #7): one command that plays a finished Godot game with real key presses and clicks, then reports what to fix. The video explains the proposal. Nothing is built yet.

### What stood out
The same kind of fault kept appearing across my games. In Tower Defense, 56 checks passed while the keyboard did nothing, because no check had ever pressed a key. Delta's pause menu looks normal, but ignores the mouse.

### Where it resisted
- Each game needed its own scripted player. Together they are 6,197 lines, with the same 11 core functions in all seven.
- The first recount of those lines for the video was too high, because helper files that are already merged into each script were counted twice.
- The first 9:16 version had four pages with too much text.

### What was done next
- The count was redone on the script that each game actually ran, and it matched 6,197. The counting script is saved in `evidence/`.
- The crowded 9:16 pages were split or shortened.
- The example report in the video is labelled as an example, because there are no real results yet.

### Who did what
The proposal, Issue #7 and the script were mine. Claude (Claude Code) built the video from the script, checked its claims against my game records, and wrote the report and slides.

### What I understand now
A passing check only covers what it actually does. If no check presses a key, no check can say that the keys work.

### What comes next
- Build the playtester and run the same sweep on all seven games.
- Publish what it finds, what it misses and any false alarms. The target is at least 6 of the 7 known faults.

### Evidence
[README](README.md) · [report](REPORT.md) · [Issue #7 text](evidence/issue-7.md) · [EVIDENCE.md](../EVIDENCE.md)
