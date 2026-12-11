# Narration — Building My First Persona-Aware LLM Visibility Prompt Dataset

## B00 — OPEN

Hi, I’m Karishma. Last week, I designed my Madison research study on persona-aware LLM visibility. This week, I turned that design into the project’s first controlled prompt dataset.

## B01 — DATASET

The dataset contains thirty-nine laptop recommendation prompts. It includes three shared generic baselines and four user branches: a computer science student, software developer, creative professional, and enterprise IT buyer.

## B02 — PROGRESSION

Each branch follows the same progression: intent, persona, then persona plus constraints. This lets the study add context in controlled stages instead of changing everything at once.

## B03 — WORDING CONTROL

I also created three matched request variants: “What would you recommend?”, “Which would you recommend?”, and a direct “Recommend” instruction. These variants help us observe wording sensitivity without confusing it with a different user need.

## B04 — STRUCTURE

Every prompt now has a stable ID, category, persona branch, condition, wording variant, exact prompt text, intent, constraints, and dataset version. I exported the same records in both CSV and JSON.

## B05 — VALIDATION

I built a local validator and checked the record count, schema, unique IDs, branch totals, condition structure, constraint rules, and CSV-to-JSON equivalence. All dataset checks passed.

## B06 — BOUNDARY

This completes the prompt-dataset phase—not the experiment. I have not queried models, collected responses, calculated visibility metrics, or produced findings yet.

## B07 — NEXT

My next step is to finalize the collection protocol: repeated-run count, model settings, response eligibility, extraction rules, and metric denominators. Then I can build the response-collection and evaluation pipeline.

## B08 — CLOSE

That’s my Madison update for this week. I’m Karishma, with Humanitarians AI.
