# PROMPTS — Expected Monetary Value cli-explainer

## Pass 1 — the budget question (B02)
    claude "we can accept, mitigate, or insure against this risk — which response is cheapest?"

## Pass 2 — the revision (B05)
    claude "don't compare upfront cost — compute Expected Monetary Value for each option:
      upfront + sum(probability × impact) over its outcomes; rank by EMV."

## Handoff — your turn (B09)
    claude "here's my risk and its responses, each with an upfront cost and outcomes as
      probability × impact. Compute the EMV of each, rank them, and flag the probabilities
      I should sanity-check."
