# PROMPTS — Little's Law cli-explainer

## Pass 1 — the instinct (B02)
    claude "we're ~4 weeks behind on delivery — how do we ship faster? can we add people?"

## Pass 2 — the revision (B05)
    claude "don't add people — model Little's Law: cycle time = WIP / throughput.
      hold throughput fixed and show what capping WIP does to cycle time."

## Handoff — your turn (B09)
    claude "here's my team's data: items in progress now, and items finished per week
      over the last month. Compute cycle time = WIP / throughput, then show the cycle
      time if I cap WIP at <N>."
