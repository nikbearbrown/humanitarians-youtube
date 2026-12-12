# BUILD-PROMPT — claude-hai-walker-weekly

Run from the `brutalist.art` toolkit root. Free pipeline; no paid calls; never publishes.

```text
1. Requirement: runtime/remotion/src/scenes/WalkerReview.tsx registered as WalkerBoard / WalkerBoard916 (skin "claude"), with the `img` block, vertical `flow` and code `lineAt`; ClaudeComposerAsk, BrutalistHesitantWriter, ClaudeVerdictArtifact and ChannelTitleOutro (+916) are toolkit compositions.
2. Evidence: bash evidence/run_evidence.sh <scratch-dir>   (fix.txt, main-install.txt, mac-test.txt, ledger.txt, test-in.png, test-out.png)
3. python3 make_sheet.py author
4. .venv/bin/python runtime/scripts/generate_audio_kokoro.py <reel> --speed 0.9
5. python3 make_sheet.py finish
6. cp beat_sheet.json beat_sheet.pre-remotion.json; python3 runtime/scripts/remotion_scenes.py <reel>
7. python3 make_docs.py; ./art final <reel> --height 2160 --fps 30 --out <reel>/exports
8. ./art vertical <reel>; python3 make_vertical.py; python3 runtime/scripts/remotion_scenes.py <reel>/vertical
9. ./art final <reel>/vertical --height 3840 --fps 30 --out <reel>/exports/vertical
10. Visual QC: read frames of both masters; GATE T and Gate V clean.
```
