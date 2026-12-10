# Finding the Right Page

RAG for children: three measured traps on the way to an open-book exam — the chunk that
scores zero, the two searchers that are blind in opposite places, and the eager reader
that puts a price on a product nobody ever made.

| | |
|---|---|
| **Runtime** | 6:16 · 19 beats · 1920x1080 |
| **Voice** | Kokoro Bella (`af_bella`) |
| **Channel** | @HumanitariansAI |
| **Built** | 2026-12-07 |
| **Cost** | $0.00 — no paid APIs |

## What is here

The master MP4 is **not** committed: this repository keeps large distribution media out
of Git. `beat_sheet.json` is the source of truth — narration, timing, scene routing and
measured per-beat durations — and the reel rebuilds from it.

- `KidRAG.tsx`
- `PEDAGOGY.md`
- `beat_sheet.json`
- `build_beat_sheet.py`

## Scenes used

- `ClaudeComposerAsk`
- `ClaudeTitleOutro`
- `ClaudeVerdictArtifact`
- `IdxStatement`
- `KidBothTogether`
- `KidEagerVsCareful`
- `KidRagBoard`
- `KidStickyNotes`
- `KidTwoSearchers`

## Rebuild

```bash
python3 runtime/scripts/generate_audio_kokoro.py <reel>   # audio durations are the clock
python3 runtime/scripts/remotion_scenes.py     <reel>
python3 runtime/scripts/compile.py             <reel> --height 1080
```

Audio durations *are* the timeline, so any narration edit re-renders the beats it moves.
Verify every beat carries a video stream before compiling — a failed render can still
write an audio-only MP4 that the toolkit counts as a successful fill. Pass `--height 1080`
explicitly: `compile.py` defaults to 720.
