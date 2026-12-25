# PROMPTS — Multi-Head Models: When the Score and the Label Disagree

## Status: no pantry assets needed — all Manim

All 10 beats are self-contained Manim scenes in `scenes.py` (landscape) and `vertical/scenes.py`
(the native-portrait companion) — no vox stills, no Remotion components, no generated/photographic
images. There is no pantry shopping list for this reel (see `beat_sheet.json`'s
`metadata.gates.shopping_list`: "N/A — all beats are self-contained Manim scenes (scenes.py); no
pantry stills or Remotion assets needed"). This file is kept as the required paperwork-set
placeholder (GATE F) and as a record that no image-generation prompts were ever needed, for either
the landscape master or the vertical companion.

Every on-screen artifact — the "one input, two heads" hook (B02), the 3-question checklist card
(B03), the score-only-gate/gate-on-both panels for the worked example and its falsifiability case
(B04/B05), the verbatim real-world JSON-quote card (B06, quoting mycroft's actual, already-fixed
`workflow.dev.json` source), the audit checklist (B07), and the takeaway/brand cards — is authored
directly as Manim `Text`/`Rectangle`/`Square`/`Line`/`RoundedRectangle` mobjects. Per `FACTCHECK.md`
and `SOURCES.md`, this is a general AI/ML topic explainer: multi-head/multi-signal disagreement is a
well-documented, generic machine-learning fact, and the worked example (a from-scratch toy dataset
and two independent scoring functions) and its falsifiability case (the identical toy dataset with
the gate checking both signals) are both directly backed by a real, reproducible local run
(`verification/multihead_disagreement_demo.py`, output captured in `verification/demo_output.txt`)
— not a general benchmark claim about any vendor's production model. B06's JSON quotes were copied
verbatim from the real, already-fixed `H1-VERIFICATION.md`/`workflow.dev.json` source, double-checked
against the live source immediately before finalizing `scenes.py`, per `FACTCHECK.md`'s verbatim
accuracy check.
