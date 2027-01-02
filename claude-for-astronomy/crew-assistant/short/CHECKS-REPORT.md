# CHECKS-REPORT — Ep. 24, *Bring It Aboard.*

| Gate | What it checks | Result |
|---|---|---|
| **P** | human pedagogy signature | PASS — `PEDAGOGY.md`, signed Om Mali, 01/01/2027 |
| **L** | beat mix / lint | `[beat-lint] clean` |
| **A** | render-free scene stub | **10 / 10 clean** |
| **W** | WCAG contrast + safe margins | **10 / 10 clean** |
| **B** | pixel layout, `--curve-strict`, both aspects | **20 / 20 clean** |
| **F** | paperwork present and non-empty | PASS, reel root and `short/` |
| **V** | rendered frames, both 4K masters | **0 BLOCKER / 0 MAJOR** on both (28 frames each, explicit `--mp4`) |
| **T** | type check | **NOT RUN — recorded, not claimed as passed** |

Self-check: `assets/check_crew.py` — **10 / 10 claims assert**.
Remotion prop audit: **0 unknown props** against the live zod schemas.

---

## Defects found and fixed

1. **Every small label had collapsed word spaces** — "thelookups
   theassistant answers", "thestation", "thesameassistant". Manim's `Text`
   does this at small font sizes. All text is now set at 96 pt and scaled
   down (`_text()`). Every gate passed the collapsed version.
2. **The fix itself wrapped long lines.** Pango lays text out in a fixed
   box, so the 17 pt citation, set at 96, wrapped to three lines (0.54 units
   tall) and crossed the safe area — GATE B caught that one as a warning on
   seven scenes. `_text()` now steps the reference size down whenever the
   height says the line wrapped.
3. **B05's equation was typeset wrong.** "(1 - f)" was italicised whole —
   slanted parentheses, a slanted 1, a hyphen for a minus — and an upright
   "x" for multiplication sat beside italic variables, where it read as a
   variable *x*. Rebuilt as n[ f·tₐ + (1 − f)(R + T) ]: italic variables,
   upright digits, operators and brackets, a true minus, a real subscript,
   per-gap spacing. Every gate passed the first version.
4. **B01's two headings were different sizes.** Fitted separately, "THE
   SMARTEST BRAIN" shrank below "A BRAIN ABOARD", so the pair read as unequal
   claims. Both headings (and both sublines) now share the smaller fit
   factor.
5. **The legend's labels floated away from their dots** (`_legend_row`
   centres the label in the leftover width). The label now starts a fixed
   gap after its dot.
6. **B09's floor label pressed against the title hairline** (0.18 units
   clear). The rows start lower in that scene.
7. **The assumption sweep caught my own bound.** C9 first asserted that a
   brain on Earth saves under 20% at Mars; the sweep found 23.8%. The bound
   was moved to what was measured.
8. **B05's second equation sat on the wrong lines.** Aligning glyph
   bottoms dropped the centred dot to a full stop and the minus to an
   underscore, and lifted the italic *f* (its descender). Each glyph now
   carries its own baseline offset, measured from the font against an "x"
   (`_glyph()`), and the minus gets balanced gaps either side.
9. **GATE A crashed on the fix.** Its stub answers any attribute lookup
   with a callable, so `hasattr(m, "_base_off")` was always true. The
   lookup now reads `m.__dict__` and checks the type.
10. **The verdict card printed the formula as flat ASCII** ("n[f*ta +
    (1-f)(R+T)]") — the card renders plain text, so it cannot set math.
    Line 2 now says it in words; the typeset form stays in B05.

## Known gaps, stated rather than hidden

- **Remotion is behind**: 4.0.535 installed, 4.0.550 current. REMOTION
  VERSION LAW asks for the newest stable; upgrading the shared toolkit would
  oblige a re-render and re-gate of every shipped reel. Flagged, not skipped.
- **The `*916` compositions have no `calculateMetadata`**, so portrait
  Remotion beats render at a fixed default length and are trimmed.
- **GATE T did not run.**
