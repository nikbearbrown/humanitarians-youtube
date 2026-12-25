# PROMPTS — Shared Mutable State in Singletons: Reused Isn't Reset

## Status: no pantry assets needed — all Manim

All 10 beats are self-contained Manim scenes in `scenes.py` (landscape) and `vertical/scenes.py`
(the native-portrait companion) — no vox stills, no Remotion components, no generated/photographic
images. There is no pantry shopping list for this reel (see `beat_sheet.json`'s
`metadata.gates.shopping_list`: "N/A — all beats are self-contained Manim scenes (scenes.py); no
pantry stills or Remotion assets needed"). This file is kept as the required paperwork-set
placeholder (GATE F) and as a record that no image-generation prompts were ever needed, for either
the landscape master or the vertical companion.

Every on-screen artifact — the "one singleton, many requests" hook (B02), the 3-question checklist
card (B03), the contamination/explicit-reset panels for the worked example and its falsifiability
case (B04/B05), the verbatim real-world code-quote card (B06, quoting mycroft's actual, already-
fixed `rag.py` source), the audit checklist (B07), and the takeaway/brand cards — is authored
directly as Manim `Text`/`Rectangle`/`Square`/`Line`/`RoundedRectangle` mobjects. Per `FACTCHECK.md`
and `SOURCES.md`, this is a general AI/ML/software-reliability topic explainer: singleton
lifecycle/state-boundary hazards are a well-documented, generic architectural fact, and the worked
example (an illustrative two-request contamination scenario) and its falsifiability case (the
identical scenario with one explicit reset step) are both directly backed by a real, reproducible
local run (`verification/singleton_leak_demo.py`, output captured in `verification/demo_output.txt`)
using the real `chromadb` library — not a general benchmark claim about any vendor. B06's code
quote was copied verbatim from the real, already-fixed `rag.py` source, double-checked against the
live source immediately before finalizing `scenes.py`, per `FACTCHECK.md`'s verbatim accuracy
check.
