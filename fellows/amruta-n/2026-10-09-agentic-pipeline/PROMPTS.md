# PROMPTS — agentic-pipeline-week-4

Beat-prefixed prompts for open slots.

**No open slots.** All 9 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none requires a generated still, an AI video
beat, or a pantry asset. Nothing was sourced from Higgsfield or Smithsonian — the
free path carries the whole reel. The pattern + prop contract for each beat lives
verbatim in `beat_sheet.json`, so a re-render is reproducible.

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

**BOUT pattern change:** the sheet as supplied named `ClaudeTitleOutro`, which
hardcodes `@NikBearBrown` and silently drops `handle`/`subline` (OUTRO-LOCK.md).
Swapped to `HaiTitleOutro` — the library's @HumanitariansAI outro, whose `handle`
and `subline` are real props — so the card matches `metadata.channel`. Props unchanged.
