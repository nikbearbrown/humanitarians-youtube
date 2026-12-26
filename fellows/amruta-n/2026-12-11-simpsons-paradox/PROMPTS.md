# PROMPTS — simpsons-paradox

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none needs a generated still, an AI video beat or a
pantry asset. Recorded below is the pattern and prop contract each beat is rendered from.

**BOUT pattern change:** `ClaudeTitleOutro` (hardcodes `@NikBearBrown`) → `HaiTitleOutro` (@HumanitariansAI), by author request. Other changes: see FACTCHECK.md.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "SIMPSON'S PARADOX: WHEN THE TOTALS LIE",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# better in every group... worse overall?",
  "runningText": "combine the data and the answer can flip",
  "output": [
    "Treatment A wins for small cases",
    "Treatment A wins for large cases",
    "Combined: Treatment B wins",
    "Not a trick — real data does this"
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
  "command": "# a total is a weighted mix of groups",
  "runningText": "uneven mixing can reverse the trend",
  "output": [
    "Totals blend groups together",
    "Groups have different sizes and difficulty",
    "One option got mostly the hard cases",
    "The mix, not the option, drives the total"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · KIDNEY STONES",
  "segment": "Illustrate",
  "greeting": "The example",
  "command": "# overall: B 83%, A 78% — B looks better",
  "runningText": "split by stone size: A wins both groups",
  "output": [
    "Overall: B ~83%, A ~78%",
    "Small stones: A better",
    "Large stones: A better",
    "A was mostly used on the harder, large stones"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "kidney_stones.py",
  "code": "A = {\"small\": (81, 87), \"large\": (192, 263)}       # (successes, cases)\nB = {\"small\": (234, 270), \"large\": (55, 80)}       # Charig et al., BMJ 1986\npct = lambda s, n: round(100 * s / n)\n\npct(*A[\"small\"]), pct(*B[\"small\"])   # -> 93, 87   small stones: A wins\npct(*A[\"large\"]), pct(*B[\"large\"])   # -> 73, 69   large stones: A wins\npct(81 + 192, 87 + 263)              # -> 78       A overall\npct(234 + 55, 270 + 80)              # -> 83       B overall: B \"wins\"\n\n# A treated 263 large (hard) stones, B only 80. hidden variable: stone size",
  "language": "python",
  "largeText": true
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · WRONG DECISIONS FROM RIGHT MATH",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# every total hides a mix",
  "runningText": "uneven groups → misleading winner",
  "output": [
    "Dashboards and A/B tests report totals",
    "Uneven groups can flip the winner",
    "A model can 'win' on easier test data",
    "The math is right; the question is wrong"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Simpson's Paradox: When the Totals Lie",
  "artifactHeading": "Check the mix before you trust the total",
  "artifactLines": [
    "A trend that holds inside every group can reverse completely when the groups are combined.",
    "It happens when the groups are uneven in size and difficulty, and the options were not spread evenly across them.",
    "Before trusting an overall number, split the results by the most likely hidden variable.",
    "If the winner flips, the total was measuring the mix, not the effect; then pick the comparison that matches your decision."
  ],
  "textScale": 1.3
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Split one metric",
  "greeting": "Your turn.",
  "command": "# take one overall metric",
  "runningText": "split it by one likely hidden group",
  "output": [
    "1. Pick an overall metric you report",
    "2. Split by region, device, or difficulty",
    "3. Does the same option win in every group?",
    "4. If not, you found the hidden variable"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Simpson's Paradox: When the Totals Lie",
  "slug": "simpsons-paradox"
}
```
