# PROMPTS — quantization

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none needs a generated still, an AI video beat or a
pantry asset. Recorded below is the pattern and prop contract each beat is rendered from.

**BOUT pattern change:** `ClaudeTitleOutro` (hardcodes `@NikBearBrown`) → `HaiTitleOutro` (@HumanitariansAI), by author request. Other changes: see FACTCHECK.md.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "HOW A BIG AI MODEL FITS ON A LAPTOP",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# 7 billion weights ≈ 14 GB to load",
  "runningText": "yet it runs on a normal laptop. how?",
  "output": [
    "7B-parameter model: ~14 GB at 16-bit",
    "Too big for most laptops",
    "People run them anyway",
    "The trick: make each number smaller"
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
  "command": "# fewer bits per number = smaller model",
  "runningText": "rounding saves memory, costs precision",
  "output": [
    "Weights usually stored at 16 bits",
    "Quantize to 8 or 4 bits",
    "2–4x smaller, often faster",
    "Cost: rounding error, possible quality loss"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE COMPRESSED PHOTO",
  "segment": "Illustrate",
  "greeting": "The example",
  "command": "# fewer colours, smaller file",
  "runningText": "looks almost the same — until you look closely",
  "output": [
    "Raw photo: millions of exact colours",
    "Fewer colours: much smaller file",
    "Small detail is lost",
    "Usually looks almost the same"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "quantize.py",
  "code": "import numpy as np\nfor bits in (16, 8, 4):\n    print(7e9 * bits / 8 / 1e9, \"GB\")   # -> 14.0 / 7.0 / 3.5\nw = np.random.default_rng(0).normal(0, 0.02, 64)   # one group\nfor bits in (8, 4):\n    top = 2**(bits - 1) - 1              # 127 or 7\n    scale = np.abs(w).max() / top        # one scale per group\n    q = np.round(w / scale)              # store small integers\n    err = np.abs(q * scale - w).mean() / np.abs(w).mean()\n    print(2**bits, f\"{err:.1%}\")\n# -> 256 values: 0.6% error\n# -> 16 values: 10.2% error",
  "language": "python",
  "largeText": true
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE TRADE-OFF · HIDDEN QUALITY LOSS",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# smaller and cheaper — but not free",
  "runningText": "damage can hide in specific tasks",
  "output": [
    "Makes local, cheap AI possible",
    "8-bit: often close to the original",
    "Lower bits: bigger risk",
    "Losses can hide in maths or reasoning"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "How a Big AI Model Fits on a Laptop",
  "artifactHeading": "Smaller is cheaper — measure what it costs",
  "artifactLines": [
    "Quantization stores each weight with fewer bits, rounding it to a short list of allowed values.",
    "Models get two to four times smaller, so they fit in less memory and often run faster.",
    "Rounding costs precision, and the quality loss can be uneven: maths or reasoning may break first.",
    "Compare against the original on the same test set for your task; if scores are close, take the savings."
  ],
  "textScale": 1.3
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Do the memory math",
  "greeting": "Your turn.",
  "command": "# 13B weights at 16, 8, and 4 bits",
  "runningText": "which version fits on your laptop?",
  "output": [
    "1. 13B weights × bits ÷ 8 = bytes",
    "2. Compute for 16, 8, and 4 bits",
    "3. Which fits your laptop's memory?",
    "4. Compare 20 answers across two versions"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "How a Big AI Model Fits on a Laptop",
  "slug": "quantization"
}
```
