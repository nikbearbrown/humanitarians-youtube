# Frictional Log: Night Yard

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-11-22.

### What I tried
Three films about the finished Godot game: six levels and a boss. The game's own bot chose the moves, but they were sent as real key presses. Three captures passed 78 of 78 assertions.

### What stood out
The timing problem stood out. At 30 fps a very quick jump press was pressed and released inside one frame, so the game never saw it, and the wall jump stalled in one trial in five. At 60 fps, with each key held a little longer, five out of five worked.

### Where it resisted
- After opening Options from the pause menu, the pause key stops pausing: the menu shows but the game keeps running.
- At the character select, the arrow keys also move the button focus, so Enter can go back and lose the choice.
- The first driver ran at 30 fps and lost very short jump presses, so a wall jump stalled in one trial in five.
- The boss knocked the bot out 5 times in the capture before it won.
- The first walkthrough ran 10:41 with long silences.

### What was done next
- Each key is now held for at least a frame and the takes run at 60 fps; five of five trials passed.
- The walkthrough was cut to 7:51 to fit the narration.
- When the bot got stuck in level 6, the driver restarted the level, and the film shows it.
- The game faults were recorded, not fixed.

### Who did what
I chose the game and the three-film set, and decided that the game would not be modified, where the films go, and that nothing is published from the toolkit. I also chose to keep the same AI narrator as the earlier Godot films. Claude (Claude Code) wrote the GDD, the capture driver, the beat sheets, narration and records, and ran the renders. The narration is an AI voice, not a recording of me.

### What I understand now
Input and frame rate are tied together, and something that fails one time in five is easy to blame on bad luck. Running the same trial several times is what showed the real cause.

### What comes next
- Have people playtest it, starting with whether the boss feels like a fight.
- Capture the remaining moves, including the double-tap run.
- Run the Windows export.

### Evidence
[README](README.md) · [capture notes](captures/CAPTURE.md) · [GDD](GDD.md) · [EVIDENCE.md](../EVIDENCE.md)
