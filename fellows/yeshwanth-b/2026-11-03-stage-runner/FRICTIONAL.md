# Frictional Log: Stage Runner

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-11-03.

### What I tried
Three films about a Godot rebuild of a two-stage Unity shooter, finished with lives, drops and a third boss stage. Three scripted captures passed 62 of 62 assertions.

### What stood out
The captures needed more care than the gameplay. The game pauses when its window loses focus, which is a good feature for a player, but it stopped a recording halfway. Keeping the window in front solved it.

### Where it resisted
- Restarting from the pause menu works but logs a script error at `game.gd:606`, because the scene has already changed.
- The README and a code comment give the wrong spawn range (4.5 units; the code uses 4).
- The game pauses itself when its window loses focus, which paused one pilot capture. Two more pilots stopped drawing when the window was covered.
- Seven code panels were clipped at the bottom.

### What was done next
- All three pilots were discarded, and the final captures kept the window focused.
- Three narration claims were corrected against the code before recording.
- Four code panels were re-rendered smaller and three were trimmed.
- The game faults were recorded, not fixed.

### Who did what
I chose the game and the three-film set, and decided that the game would not be modified, where the films go, and that nothing is published from the toolkit. Claude (Claude Code) wrote the GDD, the capture driver, the beat sheets, narration and records, and ran the renders. The narration is an AI voice, not a recording of me.

### What I understand now
The restart error comes down to order. The scene changes first, and the next line still expects the old one to be there. Marking the input as handled before the restart should clear it.

### What comes next
- Have people playtest it, starting with whether stage 2 feels like a step up.
- Run the Windows export.

### Evidence
[README](README.md) · [capture notes](captures/CAPTURE.md) · [GDD](GDD.md) · [EVIDENCE.md](../EVIDENCE.md)
