# Reproduce the local production

Uses the existing audio-first Remotion workflow. Set ART_HOME to the installed Brutalist toolkit; REMOTION_MODULES and CHROME_BIN can override dependencies/browser. Fonts and their licenses are in public/fonts. Run from the project directory:

```sh
"$ART_HOME/.venv/bin/python" src/generate_audio.py .
node src/render.cjs . --preview
node src/render.cjs . --render
"$ART_HOME/.venv/bin/python" src/qc.py . _qc/redesigned-final
"$ART_HOME/.venv/bin/python" "$ART_HOME/runtime/qc/beat_lint.py" .
"$ART_HOME/.venv/bin/python" "$ART_HOME/runtime/qc/content_check.py" .
```

The inherited candidate directory `_qc/redesigned-final` does not imply a separate redesign. Rendering uses 2 browser workers and no webpack cache. Completed candidates are reused; invalidate only affected candidates after edits, never reuse stale outputs. No time stretching. Both formats share measured narration. Human approval is separate from technical QC.
