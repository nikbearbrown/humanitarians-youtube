# PROMPTS — Training-Serving Skew: When Two Copies of the Same Logic Quietly Disagree

## Status: no pantry assets needed — all Manim

All 10 beats are self-contained Manim scenes in `scenes.py` (landscape) and `vertical/scenes.py`
(the native-portrait companion) — no vox stills, no Remotion components, no generated/photographic
images. There is no pantry shopping list for this reel (see `beat_sheet.json`'s
`metadata.gates.shopping_list`: "N/A — all beats are self-contained Manim scenes (scenes.py); no
pantry stills or Remotion assets needed"). This file is kept as the required paperwork-set
placeholder (GATE F) and as a record that no image-generation prompts were ever needed, for either
the landscape master or the vertical companion.

Every on-screen artifact — the "one feature, two implementations" hook (B02), the three-named-skew-
types checklist card (B03, sourced from TensorFlow Data Validation's own documentation), the
feature-implementation-skew/single-shared-function panels for the worked example and its
falsifiability case (B04/B05), the verbatim real-world JS-quote card (B06, quoting mycroft's actual,
already-fixed `workflow.dev.json` source), the skew-audit checklist (B07), and the takeaway/brand
cards — is authored directly as Manim `Text`/`Rectangle`/`Square`/`Line`/`RoundedRectangle` mobjects.
Per `FACTCHECK.md` and `SOURCES.md`, this is a named ML-engineering concept explainer: training-serving
skew is a well-documented, standard ML term (Google's Rules of ML Rule #37; TensorFlow Data
Validation's schema/feature/distribution skew taxonomy), and the worked example (a from-scratch toy
customer dataset and two independent feature-computation implementations meant to encode one feature)
and its falsifiability case (the identical toy dataset with both pipelines calling one shared
function) are both directly backed by a real, reproducible local run
(`verification/training_serving_skew_demo.py`, output captured in `verification/demo_output.txt`) —
not a general benchmark claim about any vendor's production pipeline. B06's JS quotes were copied
verbatim from the real, already-fixed `J1-VERIFICATION.md`/`workflow.dev.json` source, double-checked
against the live source immediately before finalizing `scenes.py`, per `FACTCHECK.md`'s verbatim
accuracy check.

`./art scenes "two independent feature implementations, one for training one for serving, skew panel"`
was run before authoring (GATE L); the top hits were Remotion components built for a different book's
archetype-drift case studies, not a fit for this reel's bespoke skew/feature-implementation panels —
logged as a miss, custom Manim built instead, matching this fellow's established series convention
(every prior video in this series is also pure Manim, no pantry/Remotion).
