# Frictional Log: Delta

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-11-17.

### What I tried
Three films about a Godot rebuild of a Unity first-person puzzle game with two layers, now twelve levels. Four scripted captures, with the guardians attacking, passed 90 of 90 assertions.

### What stood out
The pause menu stood out. It looks completely normal, but mouse clicks do nothing because a full-screen container for the options sits on top and takes them. The keyboard still works, so it is easy to miss.

### Where it resisted
- The pause menu ignores mouse clicks, because a hidden full-screen container takes them.
- R, N and Esc do nothing while the game is paused.
- A player standing still on a moving shuttle creeps forward and walks off the front.
- Early autopilot versions kept walking after Level Complete and lost the core to a shockwave.
- The first portrait film cropped the sides and cut off the on-screen text.

### What was done next
- The driver used the arrow keys and Enter for the pause menu, and stayed centred on shuttles.
- The first portrait film was discarded, and all three were rebuilt with the whole frame.
- One overflowing code card was fixed by setting long lines smaller.
- The game faults were recorded, not fixed.

### Who did what
I chose the game and the three-film set, and decided that the game would not be modified, where the films go, and that nothing is published from the toolkit. I also chose to keep the same AI narrator as the earlier films. Claude (Claude Code) wrote the GDD, the capture driver, the beat sheets, narration and records, and ran the renders. The narration is an AI voice, not a recording of me.

### What I understand now
What is drawn on screen and what receives the click can be two different things. Letting that container ignore the mouse while the options are closed should fix it, and every menu should be tried with both mouse and keyboard.

### What comes next
- Have people playtest it, starting with whether a new player understands layer shifting by level 2.
- Make level 6's bridge gap easier to reach.
- Run the Windows export.

### Evidence
[README](README.md) · [capture notes](captures/CAPTURE.md) · [GDD](GDD.md) · [EVIDENCE.md](../EVIDENCE.md)
