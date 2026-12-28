Frictional Log – Job Liveness Scoring

Contributor: Sanjana Alapati
Project: 80 Days to Stay / Reallocation Engine
Reporting Period: October 29, 2026
Status: Backfill

What I Tried

This week I continued developing the Job Liveness concept toward an explainable scoring workflow for the Reallocation Engine.

Friction 1: Liveness Outcomes Needed a Stable Interface

The Job Liveness component could produce several different outcomes, but the scoring system needed a simpler standardized input.

What Changed

I moved toward mapping liveness outcomes into consistent scoring factors while retaining the original evidence and status.

Friction 2: Unknown Evidence Needed Special Handling

Treating unavailable evidence as zero would incorrectly penalize jobs that simply could not be verified.

What Changed

I kept unavailable or unmeasured cases separate instead of automatically converting them into negative scores.

Key Lesson

A scoring layer should simplify information without destroying important distinctions from the source evidence.

Next Step

Implement and test the mapping logic and connect it to job records in a controlled way.
