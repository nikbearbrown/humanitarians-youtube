# PROMPTS — Floor Effects: When a Measurement's Minimum Erases the Category Below It

## Status: no pantry assets needed — all Manim

All 10 beats are self-contained Manim scenes in `scenes.py` (landscape) and `vertical/scenes.py`
(the native-portrait companion) — no vox stills, no Remotion components, no generated/photographic
images. There is no pantry shopping list for this reel (see `beat_sheet.json`'s
`metadata.gates.shopping_list`: "N/A — all beats are self-contained Manim scenes (scenes.py); no
pantry stills or Remotion assets needed"). This file is kept as the required paperwork-set
placeholder (GATE F) and as a record that no image-generation prompts were ever needed, for either
the landscape master or the vertical companion.

Every on-screen artifact — the four-tier live-distribution hook (B02), the FLOOR EFFECT / CEILING
EFFECT definition cards (B03, sourced from Wikipedia and Utrecht University's methodology
reference), the real-code floor/boundary collision panel (B04, quoting mycroft's actual,
already-fixed `workflow.dev.json`/`K1-VERIFICATION.md`), the real-demo rare-vs-impossible comparison
(B05, backed by `verification/floor_effect_demo.py`), the three real-world citation cards (B06), the
audit checklist (B07), and the takeaway/brand cards — is authored directly as Manim
`Text`/`Rectangle`/`Square`/`Line`/`RoundedRectangle` mobjects.

Per `FACTCHECK.md` and `SOURCES.md`, this is a named measurement-science concept explainer: floor
effects and ceiling effects are well-documented, standard psychometrics/measurement terms, and the
falsifiability claim (a toy scorer showing the floor-effect scenario is provably impossible for
every input, vs. a merely-rare scenario that is reached a nonzero number of times) is directly
backed by a real, reproducible local run (`verification/floor_effect_demo.py`, output captured in
`verification/demo_output.txt`) — not a general benchmark claim. B02/B04's code/number quotes were
copied verbatim from the real, already-fixed `K1-VERIFICATION.md`/`workflow.dev.json` source,
double-checked against the live source immediately before finalizing `scenes.py`, per
`FACTCHECK.md`'s verbatim accuracy check.

`./art scenes "four tier severity distribution bar panel, floor effect code collision, rare vs
impossible demo panel"` was run before authoring (GATE L); the top hits were Remotion components
built for other books' figure-rebuild archetypes (HowWeCode phase diagrams, AI skill-treatment
figures, values-axes figures), not a fit for this reel's bespoke distribution/code-collision/demo-
result panels — logged as a miss, custom Manim built instead, matching this fellow's established
series convention (every prior video in this series is also pure Manim, no pantry/Remotion).
