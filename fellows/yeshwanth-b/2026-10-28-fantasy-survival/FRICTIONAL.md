# Frictional Log: Fantasy Survival Crafting

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-10-28.

### What I tried
Three films about a partial Unity survival prototype, rebuilt in Godot as a one-night survival game. Three scripted captures passed 74 of 74 assertions with no teleports or direct game calls.

### What stood out
The objective list stood out. It ticks "Gather 3 Sticks" and then shows 0/3, because crafting has used up the sticks. The code is doing its job, but it looks wrong to a player.

### Where it resisted
- Finished objectives read "[x] Gather 3 Sticks (0/3)", because the counter shows the current inventory, not what was gathered.
- A debug-damage key from the Unity source still ships.
- Two 4K captures stopped drawing when macOS covered the window.

### What was done next
- The two failed captures were discarded.
- The calorie claim was rewritten from the capture log: lowest 35, at 12:47.
- Three GDD panels that ran into the footer were narrowed.
- Two clip boundaries were moved by 8 frames so the narrated key presses are on screen.
- The game faults were recorded, not fixed.

### Who did what
I chose the game and the three-film set, and decided that the game would not be modified, where the films go, and that nothing is published from the toolkit. Claude (Claude Code) wrote the GDD, the capture driver, the beat sheets, narration and records, and ran the renders. The narration is an AI voice, not a recording of me.

### What I understand now
Progress and inventory are two different things. If the player has already done something, the screen should remember it, even after the items are spent.

### What comes next
- Have people playtest it, starting with whether a new player places the campfire before 20:00 without reading How to Play.
- Run the Windows export.

### Evidence
[README](README.md) · [capture notes](captures/CAPTURE.md) · [GDD](GDD.md) · [EVIDENCE.md](../EVIDENCE.md)
