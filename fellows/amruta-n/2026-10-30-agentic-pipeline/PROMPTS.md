# PROMPTS — agentic-pipeline-week-7

Beat-prefixed prompts for open slots.

**No open slots.** All 9 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`. None requires a generated still, an AI video
beat or a pantry asset; the free path carries the whole reel. The pattern and prop
contract for each beat is in `beat_sheet.json`.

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

**BOUT pattern change:** the sheet as supplied named `ClaudeTitleOutro`. Swapped to
`HaiTitleOutro` so the card carries `@HumanitariansAI` (`metadata.channel`), as in weeks 4–6.
Props are unchanged.
