# Reproduce

Uses the established local Brutalist toolkit, Kokoro models, ffmpeg/ffprobe and Remotion dependencies listed in package.json. Set ART_HOME, REMOTION_MODULES and CHROME_BIN when using different local paths. Retain the licensed fonts and their OFL notices.

```sh
python3 src/validate_analytics.py
"$ART_HOME/.venv/bin/python" src/generate_audio.py .
npx tsc --noEmit
node src/render.cjs . --preview
node src/render.cjs . --render
"$ART_HOME/.venv/bin/python" src/qc.py . _qc/redesigned-final
```

Measured sentence audio drives both Beat Sheets and captions. The inherited candidate-directory name is not evidence of an earlier redesign. Existing candidates are cached; retain successful masters and invalidate only affected candidates after deliberate source changes. Final exports are promoted after QC. Public evidence captures are dated; revisit their status before future publication. Do not regenerate historical projects.
