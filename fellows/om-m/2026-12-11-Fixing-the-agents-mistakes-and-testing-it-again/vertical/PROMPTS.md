# PROMPTS — fixing-the-agents-mistakes-and-testing-it-again · 9:16

**No open slots.** All twelve beats resolve to a rendered `<pattern>916` composition; all
twelve renders reported `ok:`. There are no slates, no stills to source, no AI video beats
and no Manim beats.

`make_vertical.py` refuses the build outright if any pattern lacks a registered 916
composition, rather than centre-cutting a landscape render into a portrait frame — so a
missing portrait layout is a hard stop here, never a silently cropped slot.

Spend on this cut is **`$0.00`**: the narration mp3s are copied from the landscape reel
rather than regenerated, so not even Kokoro runs again.

The two on-screen Claude composer prompts (B00 and B10) are content, not build prompts, and
are identical to the landscape cut's. They are reproduced once, in `../PROMPTS.md`.
