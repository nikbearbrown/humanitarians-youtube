# Narration — Building the Madison Pilot Runner

## B00 — OPEN

Hi, I’m Karishma. Last week, I completed and validated Madison’s first persona-aware prompt dataset. This week, I built the offline pilot workflow that prepares those prompts for future model testing.

## B01 — RUN PLAN

The dataset has thirty-nine unique laptop recommendation prompts. For the initial pilot, I proposed three repetitions per prompt, creating one hundred seventeen planned runs. Repetitions test run-to-run consistency; they are separate from the three wording variants already in the dataset.

## B02 — CONTROLLED SCHEDULE

The tool creates a reproducibly shuffled schedule. Each repetition block contains every prompt once, and each run keeps its prompt ID, exact wording, dataset version, repetition number, and unique run ID.

## B03 — OFFLINE RUNNER

I also built an API runner with an optional OpenAI adapter. Once access is approved and configured, it will send every question as a fresh, independent request and save the full answer with its question ID, model details, timestamp, and attempt number. This removes the need to enter every question and copy every answer manually. In offline mode, it prepares the requests without sending anything.

## B04 — RECORDING AND SAFETY

The workflow creates empty response slots marked “not run,” plus a template for future attempts. It records model settings, timestamps, raw responses, usage, errors, and execution status. A planned slot is never counted as an observation.

## B05 — VALIDATION

The dataset validation still passes. All five offline runner tests pass, and the preview prepares all one hundred seventeen requests while sending zero. The collection validator also rejects empty placeholders as experimental data.

## B06 — COUNTING RULES

I drafted rules for distinguishing brand mentions from actual recommendations, preserving evidence, recording presentation order without assuming rank, and reporting the denominator behind every visibility rate.

## B07 — HONEST BOUNDARY

This is pilot infrastructure, not a completed experiment. I have made zero live model queries, collected zero answers, calculated no visibility metrics, and reached no findings about persona effects.

## B08 — NEXT

Next, I need to confirm the model and configure approved API access. I’ll begin with a few real requests to verify the connection and answer-recording workflow before starting the full pilot. After collection, we’ll compare which brands and products appear across the different user profiles.

## B09 — CLOSE

That’s my Madison progress update for this week. I’m Karishma, with Humanitarians AI.
