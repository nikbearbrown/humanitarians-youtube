# Frictional Log: Walker Tower Defense

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-10-06.

### What I tried
Three films asking what the design says, what the build does and how the code fits together. The GDD was written from the repository's evidence, and the real game was captured through scripted key and mouse input.

### What stood out
The poison effect stood out. The script said it tints monsters green, but in the frames they look white. That line had to follow the footage, not the plan.

### Where it resisted
- The footage showed faults that 65 automated tests do not catch: the F1 overlay sits behind the board, the level-load error is hidden by the menu card, and poisoned monsters look white, not green.
- Every scripted opening lost all five lives by wave 3 to 5.
- A pilot render showed code excerpts being clipped.

### What was done next
- The narration line saying poison "tints it green" was rewritten to match the frames.
- A "folder each" approximation was removed, and the code excerpts were trimmed.
- The game faults were recorded, not fixed, because the game was not to be modified.

### Who did what
I decided the films and their order, the GDD approach (PROPOSED labels, PENDING sign-offs), the corrections to the project's documents, and that the game stays unmodified. Claude (Claude Code) wrote the GDD, the capture driver, the beat sheets, narration and records, and ran the renders. The narration is an AI voice, not a recording of me.

### What I understand now
A design document written after the game has to come from evidence. Labelling each point as proposed or pending keeps it clear what the game really does and what is still only an idea.

### What comes next
- Run the 22-item playtest, starting with items 6, 10 and 11.
- Update edge case 3 of M-08 in the GDD to match the footage.
- Run the Windows and Linux exports.

### Evidence
[README](README.md) · [capture notes](captures/CAPTURE.md) · [EVIDENCE.md](../EVIDENCE.md)
