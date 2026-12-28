

Frictional Log – Reallocation Engine Analytics

Contributor: Sanjana Alapati
Project: 80 Days to Stay / Reallocation Engine
Reporting Period: October 8, 2026
Status: Backfill

What I Tried

This week I continued reviewing the Reallocation Engine as a decision-support workflow and focused on how data quality and validation affect the reliability of its recommendations.

Friction 1: Multiple Signals Have Different Levels of Reliability

Signals such as job liveness, sponsorship history, role fit, and timing do not all have the same evidence quality.

What Changed

I treated missing and ambiguous inputs separately instead of assuming that every signal should produce a confident score.

Friction 2: Business Rules Needed to Remain Explainable

A scoring workflow can become difficult to review when too much logic is hidden behind a single final recommendation.

What Changed

I focused on keeping intermediate signals understandable so a reviewer could see why a role was being treated differently.

Key Lesson

Explainability is especially important when the underlying data is incomplete or comes from multiple sources.

Next Step

Continue refining the validation logic and move toward a clearer Job Liveness scoring workflow.
