Frictional Log – Job Liveness Scoring Extension

Contributor: Sanjana Alapati
Project: 80 Days to Stay / Reallocation Engine
Project Manager: Tanmay Sangam
Reporting Period: November 8, 2026
Status: Backfill

What I Tried

This week I worked on converting Job Liveness verdicts into standardized scoring factors that could be consumed by the Reallocation Engine.

Friction 1: Different Verdicts Needed Consistent Scoring Behavior

The liveness workflow produced multiple outcomes, but downstream scoring needed a predictable representation.

What Changed

I used an explainable factor approach in which favorable, intermediate, and negative outcomes could map to different scoring values while unavailable evidence remained unmeasured rather than automatically negative.

Friction 2: The Mapping Needed to Preserve Evidence

A numeric factor alone would make it difficult to understand why a job received that value.

What Changed

I kept the original liveness information available alongside the factor so the scoring decision remained reviewable.

Friction 3: New Weekly Reporting Requirements

The Fellows workflow also required clearer weekly evidence, Frictional logs, project code, and video deliverables.

What Changed

I began organizing project evidence so the technical contribution, videos, blockers, and weekly progress could be reviewed separately.

Key Lesson

A useful scoring signal should be simple enough for downstream use but still traceable to the evidence that produced it.

Next Step

Test the mapping logic, connect it to job records, and prepare the contribution for GitHub review.
