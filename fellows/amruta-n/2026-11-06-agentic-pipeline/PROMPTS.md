# PROMPTS — agentic-pipeline-week-8

Beat-prefixed prompts for open slots.

**No open slots.** All 9 beats are Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`. No generated still, AI video beat or pantry asset is needed.

| Beat | Pattern |
|---|---|
| B00 | ClaudeComposerAsk |
| B01 | ClaudeComposerAsk |
| B02 | ClaudeComposerAsk |
| B03 | ClaudeCodeBeat |
| B04 | ClaudeCodeBeat |
| B05 | ClaudeCodeBeat |
| BVDT | ClaudeVerdictArtifact |
| BHTF | ClaudeComposerAsk |
| BOUT | HaiTitleOutro |

**Changes from the sheet as supplied** (`Downloads/beat_sheet_agentic_week8.json`):
- BOUT: `ClaudeTitleOutro` → `HaiTitleOutro`. ClaudeTitleOutro hardcodes `@NikBearBrown` (OUTRO-LOCK.md);
  HaiTitleOutro carries `@HumanitariansAI`, as in week 7. Props unchanged.
- BVDT: `textScale: 1.3` added to fill the safe area. Copy unchanged.
