# PROMPTS — Shotgun Surgery: When One Concept Hides in Two Places

## Status: no pantry assets needed — all Manim

All 10 beats are self-contained Manim scenes in `scenes.py` (landscape) and `vertical/scenes.py`
(the native-portrait companion) — no vox stills, no Remotion components, no generated/photographic
images. There is no pantry shopping list for this reel (see `beat_sheet.json`'s
`metadata.gates.shopping_list`: "N/A — all beats are self-contained Manim scenes (scenes.py); no
pantry stills or Remotion assets needed"). This file is kept as the required paperwork-set
placeholder (GATE F) and as a record that no image-generation prompts were ever needed, for either
the landscape master or the vertical companion.

Every on-screen artifact — the two-keyword-list hook (B02), the SHOTGUN SURGERY / DIVERGENT CHANGE
definition cards (B03, sourced from Wikipedia and Refactoring.Guru/SourceMaking), the real-code
same-concept-two-places panel (B04, quoting mycroft's actual, already-fixed
`workflow.dev.json`/`L1-VERIFICATION.md`), the real-demo shotgun-surgery-vs-coincidence comparison
(B05, backed by `verification/shotgun_surgery_demo.py`), the three real-world citation cards (B06),
the audit checklist (B07), and the takeaway/brand cards — is authored directly as Manim
`Text`/`Rectangle`/`Square`/`Line`/`RoundedRectangle` mobjects.

Per `FACTCHECK.md` and `SOURCES.md`, this is a named software-engineering code-smell explainer:
shotgun surgery and divergent change are well-documented, standard refactoring-literature terms
(Martin Fowler, *Refactoring*, 1999), and the falsifiability claim (a toy keyword scorer showing
that a single-concept-scattered-in-two-places edit silently diverges in 100% of affected cases with
zero crashes, vs. a coincidental shared-number case that correctly needs zero propagation) is
directly backed by a real, reproducible local run (`verification/shotgun_surgery_demo.py`, output
captured in `verification/demo_output.txt`) — not a general benchmark claim. B02/B04's code/number
quotes were copied verbatim from the real, already-fixed `L1-VERIFICATION.md`/`workflow.dev.json`
source, double-checked against the live source immediately before finalizing `scenes.py`, per
`FACTCHECK.md`'s verbatim accuracy check.

`./art scenes "two keyword lists comparison, code collision panel, broad vs narrow list divergence
demo"` was run before authoring (GATE L); the top hits (`HaiBrutalistE08Voices`, `HaiBrutalistE02Reach`,
`FluencyDivergence`, `BrutalistCommentCTA`/`BrutalistCommentCTA916`, `ScaleComparison`) are other
reels'/books' two-lane voice/reach comparisons, a different reel's fluency-gap chart, and a
generic closing-CTA code-block beat — not a fit for this reel's bespoke two-list/code-collision/
demo-result panels — logged as a miss, custom Manim built instead, matching this fellow's
established series convention (every prior video in this series is also pure Manim, no
pantry/Remotion).
