# PROMPTS — skydive-terminal-velocity

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none needs a generated still, an AI video beat or a
pantry asset. Recorded below is the pattern and prop contract each beat is rendered from,
so a re-render is reproducible.

**BOUT pattern change:** the sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown`.
Swapped to `HaiTitleOutro` (@HumanitariansAI) by author request. See FACTCHECK.md for the B03 and BVDT copy changes.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "WHY A SKYDIVER STOPS SPEEDING UP",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# gravity pulls the whole way down...",
  "runningText": "so why does the skydiver stop speeding up?",
  "output": [
    "Jump from about 4,000 metres",
    "Gravity never switches off",
    "Yet after ~10 seconds, speed stops rising",
    "Falling has a speed limit"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B01 — ClaudeComposerAsk (bluf)

```json
{
  "topic": "THE ONE-BREATH VERSION",
  "segment": "BLUF",
  "greeting": "In short",
  "command": "# gravity down (fixed). drag up (grows with speed).",
  "runningText": "when they balance, speed stops changing",
  "output": [
    "Weight pulls down — it stays the same",
    "Drag pushes up — it grows with speed",
    "Drag = weight → forces cancel",
    "Steady speed = terminal velocity"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · BELLY VS HEAD-DOWN",
  "segment": "Illustrate",
  "greeting": "The example",
  "command": "# same gravity, same air, different shape",
  "runningText": "less area facing the wind → higher top speed",
  "output": [
    "Belly-to-earth: roughly 200 km/h",
    "Head-down: often over 250 km/h",
    "Smaller area → less drag",
    "Drag must reach a higher speed to match weight"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "terminal_velocity.py",
  "code": "from math import sqrt\nrho, g, m = 1.2, 9.81, 80   # air kg/m3, gravity, diver kg\n\ndef drag(v, Cd, A):         # grows with v squared\n    return 0.5 * rho * v**2 * Cd * A\n\ndef v_terminal(Cd, A):      # the speed where drag == m*g\n    return sqrt(2 * m * g / (rho * Cd * A))\n\ndrag(60, 1, .5) / drag(30, 1, .5)   # -> 4.0   (2x speed)\nv_terminal(0.7, 0.60) * 3.6         # -> 201 km/h belly\nv_terminal(0.7, 0.36) * 3.6         # -> 259 km/h head-down\nv_terminal(1.5, 35.0)               # -> 5.0 m/s canopy",
  "language": "python"
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE PAYOFF · THE PARACHUTE",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# parachute = huge area, huge drag",
  "runningText": "new balance point at a landable speed",
  "output": [
    "Canopy opens → area jumps",
    "Drag catches weight at a much lower speed",
    "~200 km/h → a few metres per second down",
    "Same rule: raindrops, meteors, spacecraft"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Why a Skydiver Stops Speeding Up",
  "artifactHeading": "Speed settles where drag equals weight",
  "artifactLines": [
    "Gravity pulls with a constant force; drag pushes back, and it grows with the square of speed.",
    "When drag rises to equal weight, the two forces cancel and acceleration stops.",
    "Body shape and the area facing the wind decide where that balance point, the top speed, sits.",
    "A parachute adds so much area that the balance point drops to a speed you can land at."
  ],
  "textScale": 1.3
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Test it with paper",
  "greeting": "Your turn.",
  "command": "# same paper: flat sheet vs crumpled ball",
  "runningText": "which lands first — and why?",
  "output": [
    "1. Drop a flat sheet and a crumpled ball",
    "2. Same mass, same gravity",
    "3. Which lands first? Why?",
    "4. Double the area: what happens to top speed?"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Why a Skydiver Stops Speeding Up",
  "slug": "skydive-terminal-velocity"
}
```
