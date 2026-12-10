# PROMPTS — Duplicated Gates: When the Same Rule Lives in Two Places

## Status: no pantry assets needed — all Manim

All 10 beats are self-contained Manim scenes in `scenes.py` (landscape) and `vertical/scenes.py`
(the native-portrait companion) — no vox stills, no Remotion components, no generated/photographic
images. There is no pantry shopping list for this reel (see `beat_sheet.json`'s
`metadata.gates.shopping_list`: "N/A — all beats are self-contained Manim scenes (scenes.py); no
pantry stills or Remotion assets needed"). This file is kept as the required paperwork-set
placeholder (GATE F) and as a record that no image-generation prompts were ever needed, for either
the landscape master or the vertical companion.

Every on-screen artifact — the "one rule, two copies" hook (B02), the 3-question checklist card
(B03), the duplicated-gates-drift/single-source panels for the worked example and its falsifiability
case (B04/B05), the verbatim real-world JS-quote card (B06, quoting mycroft's actual, already-fixed
`workflow.dev.json` source), the audit checklist (B07), and the takeaway/brand cards — is authored
directly as Manim `Text`/`Rectangle`/`Square`/`Line`/`RoundedRectangle` mobjects. Per `FACTCHECK.md`
and `SOURCES.md`, this is a general software-engineering/AI-pipeline topic explainer: duplicated-rule
drift is a well-documented, generic software-engineering fact, and the worked example (a
from-scratch toy dataset and two gate functions meant to encode one rule) and its falsifiability case
(the identical toy dataset with both gates calling one shared predicate) are both directly backed by
a real, reproducible local run (`verification/duplicated_gates_demo.py`, output captured in
`verification/demo_output.txt`) — not a general benchmark claim about any vendor's production
pipeline. B06's JS quotes were copied verbatim from the real, already-fixed
`I1-VERIFICATION.md`/`workflow.dev.json` source, double-checked against the live source immediately
before finalizing `scenes.py`, per `FACTCHECK.md`'s verbatim accuracy check.

`./art scenes "two gates checking the same rule, one updated one stale, drift panel"` was run before
authoring (GATE L); the top hits were branding-and-ai Remotion components for a different book's
archetype-drift case studies, not a fit for this reel's bespoke gate/rule panels — logged as a miss,
custom Manim built instead, matching this fellow's established series convention (every prior STEM
video in this series is also pure Manim, no pantry/Remotion).
