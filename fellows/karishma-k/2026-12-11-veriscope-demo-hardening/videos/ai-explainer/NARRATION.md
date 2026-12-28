# Narration — What Is a Smoke Test?

## B00 — OPEN
Before a product demo, you do not always need every possible test to run first. But you do need to know whether the main system is alive. That is the job of a smoke test.

## B01 — THE IDEA
A smoke test is a small, fast set of checks for the most important workflow. The name comes from hardware testing: turn the device on, and if smoke appears, stop before doing deeper tests.

## B02 — SOFTWARE EXAMPLE
For an AI service, a smoke test might check that the server starts, the health endpoint responds, a valid example receives a score, and model information is available. It asks, “Can the basic path run at all?”

## B03 — WHAT IT CATCHES
Smoke tests can quickly reveal missing files, broken imports, unavailable models, invalid response formats, or a service that never started. Finding these failures before a meeting prevents a simple setup problem from becoming a failed demonstration.

## B04 — WHAT IT DOES NOT PROVE
Passing smoke tests does not mean the application is production-ready. It does not replace unit, integration, security, accessibility, load, or model-quality testing. It only says the critical path survived a basic check.

## B05 — VERISCOPE EXAMPLE
For VeriScope, three smoke tests check service health, scoring, and model scope. All three currently pass. That gives confidence that the local demo path is connected, while the model’s broader accuracy and threshold questions remain separate evaluation tasks.

## B06 — GOOD DESIGN
Good smoke tests are deterministic, quick, and focused on high-value failures. They use known inputs, check meaningful outputs, and run automatically before a demo, deployment, or larger test suite.

## B07 — CLOSE
Think of a smoke test as a readiness signal, not a quality certificate. It answers one practical question: is the system healthy enough for deeper testing to begin? I’m Karishma, with Humanitarians AI.
