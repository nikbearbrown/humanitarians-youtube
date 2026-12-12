# Narration — Why Controlled Prompts Matter in AI Evaluations

## B00 — OPEN

If two AI prompts produce different answers, what caused the difference? Was it the user’s role, their goal, their constraints—or simply different wording? Without control, we cannot tell.

## B01 — DEFINITION

A controlled prompt comparison changes one meaningful element at a time while keeping the rest of the request matched. The goal is not to make every prompt identical. It is to make each comparison interpretable.

## B02 — CONFOUNDED EXAMPLE

Imagine comparing “Recommend a laptop” with a second prompt that adds a student role, programming, a one-thousand-dollar budget, battery life, and different phrasing. If the recommendations change, all those variables are possible explanations.

## B03 — CONTROLLED PROGRESSION

A clearer design uses stages. Start with a generic baseline. Add the task or intent. Then add an explicit persona. Finally, add practical constraints. Each transition asks a smaller and more useful question.

## B04 — WORDING VARIANTS

Prompt wording still matters, so test matched variants too. For example: “What would you recommend?”, “Which would you recommend?”, and “Recommend.” Keep the underlying need constant while changing the request form.

## B05 — REPEATED RUNS

Wording variants are not repeated runs. To examine stability, submit the exact same prompt multiple times under documented model settings and fresh contexts. Treat every answer as an observation, not a permanent truth.

## B06 — LIMITATIONS

Controlled prompts improve interpretation, but they do not remove every limitation. Persona labels may repeat stereotypes, bundled constraints remain hard to separate, and results may not generalize across models, time, or product categories.

## B07 — YOUR TURN

Try this with one recommendation question. Write a generic version, add the intended task, add a user role, and then add constraints. Change one layer at a time, repeat the exact prompts, and record what changes.

## B08 — CLOSE

Controlled prompts do not guarantee a perfect evaluation. They make the evidence easier to understand. I’m Karishma, with Humanitarians AI.
