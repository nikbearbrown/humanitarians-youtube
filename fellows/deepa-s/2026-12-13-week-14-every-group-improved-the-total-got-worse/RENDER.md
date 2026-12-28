# Reproduce the local production

Use the established Brutalist installation with Kokoro models and ffmpeg/ffprobe. Node dependencies are listed in package.json; install them locally when the shared Remotion dependencies are unavailable. Set ART_HOME to the toolkit, REMOTION_MODULES to the dependency directory, and CHROME_BIN if needed.

```sh
python3 src/validate_analytics.py # STEM project only
"$ART_HOME/.venv/bin/python" src/generate_audio.py .
node src/render.cjs . --preview
node src/render.cjs . --render
"$ART_HOME/.venv/bin/python" src/qc.py . _qc/redesigned-final
"$ART_HOME/.venv/bin/python" "$ART_HOME/runtime/qc/beat_lint.py" .
"$ART_HOME/.venv/bin/python" "$ART_HOME/runtime/qc/content_check.py" .
```

Audio is generated before rendering; measured timing drives captions and both compositions. The audio script synchronizes portrait Beat Sheet timing after narration generation. The inherited `_qc/redesigned-final` candidate location is not a claim of an earlier Week 14 redesign. Two browser workers, CRF 18, H.264, AAC 48 kHz, and measured 24 fps are used. After a source change, retain old successful masters and remove only affected disposable candidates before rerendering. Do not reuse stale cached candidates. Final canonical copies are promoted after QC. Fonts and licenses are in public/fonts. Human approval is separate.
