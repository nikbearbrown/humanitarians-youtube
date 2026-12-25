Frictional Log – Liveness Factor and Attach-Liveness Bridge

Contributor: Sanjana Alapati
Project: 80 Days to Stay / Reallocation Engine
Project Manager: Tanmay Sangam
Reporting Period: November 15, 2026
Status: Backfill

What I Tried

This week I continued the Job Liveness implementation by working on the liveness-factor mapping and the attach-liveness bridge used to connect the result to job records.

Friction 1: New or Unknown Codes Could Silently Produce Incorrect Scores

If an upstream component introduced a new liveness status, automatically treating it as an existing category could hide a change in system behavior.

What Changed

The workflow included a drift guard so unexpected codes would be surfaced rather than silently scored.

Friction 2: Missing Evidence Needed Different Treatment From Negative Evidence

A timeout, unavailable response, or unsafe URL is not the same as a verified closed job.

What Changed

Unavailable or unusable evidence remained unmeasured instead of being converted into a negative factor.

Friction 3: Testing Needed to Cover the Bridge as Well as the Mapping

Correct mapping alone was not enough. The integration that attached the value to a job record also needed validation.

What Changed

I tested both the mapping behavior and bridge behavior, including edge cases.

Validation

The later verification run reported 79 passing offline tests and 0 failures across the relevant test suites.

Key Lesson

Defensive behavior around unknown inputs is as important as the normal scoring path.

Next Step

Prepare the GitHub contribution, documentation, and review evidence while keeping runtime integration separate from the tested standalone contribution.
