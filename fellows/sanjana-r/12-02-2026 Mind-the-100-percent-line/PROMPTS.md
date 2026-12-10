# PROMPTS — resource over-allocation cli-explainer

## Pass 1 — the easy check (B02)
    claude "we have new work coming — do we have the capacity? check total demand vs the team."

## Pass 2 — the revision (B05)
    claude "don't check the team total — sum each person's allocation across all their
      projects and flag anyone over 100%."

## Handoff — your turn (B09)
    claude "here are my people and their % on each active project. Sum per person, flag anyone
      over 100%, and suggest who to move work to (people with slack)."
