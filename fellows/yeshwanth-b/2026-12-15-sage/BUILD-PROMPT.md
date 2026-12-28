# BUILD-PROMPT — claude-hai-sage

Run from the `brutalist.art` toolkit root. Free pipeline; no paid calls; never publishes. The SAGE repo is read only.

```text
1. Requirement: runtime/remotion/src/scenes/SageEngine.tsx registered as SageProblem, SageWhyNow, SageAnswer,
   SagePipeline, SageStack, SageBench, SageVerify, SageGuards, SageTerminal, SageLimits, SageNext (+ each *916);
   ChannelTitleOutro with handleStyle; logos in icons/logos: norm-ai, finra, chroma, langfuse, litellm, mcp (added),
   plus huggingface, openai, langchain, postgresql, fastapi, streamlit, docker, claude, chatgpt, microsoft.
2. Evidence: evidence/repo (SAGE files at feature/agent-mcp 5927166 and one stored gpt-4o eval run),
   evidence/runs (pytest and `evals/run_eval.py security` on a scratch copy of 5927166, HF_HUB_OFFLINE=1, no API key),
   evidence/web (saved pages). make_sheet.py stops if any on-screen value is missing from them.
3. python3 make_sheet.py author
4. .venv/bin/python runtime/scripts/generate_audio_kokoro.py <reel> --speed 0.9
5. python3 make_sheet.py finish
6. cp beat_sheet.json beat_sheet.pre-remotion.json; python3 runtime/scripts/remotion_scenes.py <reel>
7. python3 make_docs.py; ./art final <reel> --height 2160 --fps 30 --out <reel>/exports
8. ./art vertical <reel>; python3 make_vertical.py; python3 runtime/scripts/remotion_scenes.py <reel>/vertical
9. ./art final <reel>/vertical --height 3840 --fps 30 --out <reel>/exports/vertical
10. Visual QC: read frames of every beat in both masters; GATE T and Gate V clean; beat-lint clean.
```
