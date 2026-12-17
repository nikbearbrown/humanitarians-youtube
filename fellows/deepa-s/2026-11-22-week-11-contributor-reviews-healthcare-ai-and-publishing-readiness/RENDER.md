# Reproduce the local production

Uses the established Weeks 8–9 custom Remotion renderer and audio-first workflow. The current toolkit has `.venv`, not the historical documentation's `toolkit/.venv` path. Set `ART_HOME` to your installed toolkit and `REMOTION_MODULES` to its `runtime/remotion/node_modules`; `CHROME_BIN` can override the installed Chromium path. Package versions are recorded in package.json. Font licenses are retained under public/fonts.

From this project directory:

```sh
"$ART_HOME/.venv/bin/python" src/generate_audio.py .
node src/render.cjs . --preview
node src/render.cjs . --render
"$ART_HOME/.venv/bin/python" src/qc.py . _qc/redesigned-final
"$ART_HOME/.venv/bin/python" "$ART_HOME/runtime/qc/beat_lint.py" .
"$ART_HOME/.venv/bin/python" "$ART_HOME/runtime/qc/content_check.py" .
```

The existing renderer uses `_qc/redesigned-final` as its candidate output directory; this inherited path does not imply a separate redesign of this new film. It caches completed silent/candidate outputs: after changing source or narration, invalidate only the affected candidate files before rerendering. Never reuse stale candidates. Promote to mp4/ and vertical/mp4/ only after validation.

Narration cache keys include voice, speed and sentence text. Each beat is padded to a whole 24-fps frame, never time-stretched. Loudness target: -18 LUFS / -2 dBTP. Local browser port binding may require sandbox permission. Webpack caching is disabled to avoid writes through the shared dependency symlink.

Validate the synthetic demonstration, where present, using `python3 src/validate_analytics.py`. No credentials or remote services are needed for those calculations. Review final frames and layout previews in both formats; automated checks do not replace human approval.

For an interrupted portrait only, use `node src/render.cjs . --render --portrait-only`. This project uses one browser worker and a 120-second render timeout after the documented Chromium crash. Inspect and preserve any partial artifact before retrying; existence alone is not render integrity.
