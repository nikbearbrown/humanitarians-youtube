# Frictional Log: Gino: Knife Throw

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-11-10.

### What I tried
Three films about a Godot rebuild of a Unity platformer that arrived with scripts and art but no levels, scenes or sound. Three scripted captures, with every enemy present, passed 46 of 46 assertions.

### What stood out
The hole in the rope bridge stood out. It is only 16 pixels wide and the level checker passes it, because the planned route jumps over it. It only showed up when a bat knocked the player back during a trial run.

### Where it resisted
- Early autopilot versions died in levels 2 and 3.
- Level 3's second rope bridge has a 16-pixel hole over the spikes. The level checker passes it, but a trial run fell through.
- Restarting from the pause menu logs a script error at `level.gd:761`.
- The four-hit combo never appears, because each hit knocks the enemy out of reach.

### What was done next
- The autopilot got new rules, such as leaping past a waiting walker and backing off during a bat's wind-up.
- The extras take was changed to close a hint sign before its pause check.
- The input log blamed a bat for one hit; the frame showed floor spikes, so the films say spikes.
- The bridge and restart faults were recorded, not fixed.

### Who did what
I chose the game and the three-film set, and decided that the game would not be modified, where the films go, and that nothing is published from the toolkit. I also chose to keep the same AI narrator as the Stage Runner films. Claude (Claude Code) wrote the GDD, the capture driver, the beat sheets, narration and records, and ran the renders. The narration is an AI voice, not a recording of me.

### What I understand now
A checker follows the path it was given, but players get knocked off that path. A level needs to be tested when things go wrong as well as when they go right.

### What comes next
- Have people playtest it, starting with whether level 3 feels like a finale.
- Capture the combo, the magic blast and the jump attack.
- Run the Windows export.

### Evidence
[README](README.md) · [capture notes](captures/CAPTURE.md) · [GDD](GDD.md) · [EVIDENCE.md](../EVIDENCE.md)
