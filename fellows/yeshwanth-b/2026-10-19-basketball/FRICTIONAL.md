# Frictional Log: Basketball Blaster: Fowl Play

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-10-19.

### What I tried
Three films about a Godot port of a Unity arena shooter: what the finished game does, how it is built and what its design document would say. Three scripted captures of the real build passed 76 of 76 assertions.

### What stood out
The eggs result stood out. Collecting eggs clears an arena in under 19 seconds, while standing and fighting for 25 seconds got 10 kills and no eggs. The game is about shooting, but the fastest way to win is to avoid it.

### Where it resisted
- The briefing says "ENTER / CLICK TO CONTINUE", but clicking never works, because a full-screen shade takes every click.
- Two control hints sit hidden under their bars.
- Collecting eggs beats fighting: the script cleared each arena in under 19 seconds.
- Some GDD numbers had come from debugging runs, not the recorded take.

### What was done next
- The GDD numbers were replaced with the recorded take's.
- Narration on four clips was re-ordered or delayed to match the action; the footage was never retimed.
- Five GDD boards dropped their game stills after the text-size check flagged them.
- The game faults were recorded, not fixed.

### Who did what
I chose the game and the three-film set, and decided that the game would not be modified, where the films go, and that nothing is published from the toolkit. Claude (Claude Code) wrote the GDD, the capture driver, the beat sheets, narration and records, and ran the renders. The narration is an AI voice, not a recording of me.

### What I understand now
Balance is about what the game rewards, not what it looks like it is about. If eggs win the arena, players will go for eggs, so fighting needs its own reason to be worth it.

### What comes next
- Have people playtest it, starting with whether each arena feels harder and whether fighting feels worthwhile.
- Run the Windows export.
- Add automated tests to the project.

### Evidence
[README](README.md) · [capture notes](captures/CAPTURE.md) · [GDD](GDD.md) · [EVIDENCE.md](../EVIDENCE.md)
