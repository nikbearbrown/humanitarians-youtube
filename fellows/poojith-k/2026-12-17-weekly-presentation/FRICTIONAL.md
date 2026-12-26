# Frictional log

## December 14, 2026

I decided: to add a seed guard to keep training seeds out of new test worlds.

**Codex/Sol ran**

Codex checked how the simulator assigns schedules. It tested whether an unassigned or reserved identifier stops a batch before schedule generation begins. The tests used stand-ins for the generator.

I checked: that the guard's tests passed and that last week's team PR merged.

## December 15, 2026

I decided: to run the next evaluation on twelve fresh worlds instead of the three-world close check.

**Codex/Sol ran**

Codex checked the prerequisites for training a policy from rewards. Separately, it recorded the new evaluation schedules, checked the inputs and ran the internal dispatch evaluation. [Public background on common evaluation rules](../2026-12-06-relief-dispatch-nov30-dec6/FACTCHECK.md)

I checked: that all twelve shifts finished on their own.

## December 16, 2026

I decided: to present at Thursday's meeting and have the Dec 15 analysis finished first, so the deck would use checked numbers.

**Codex/Sol ran**

Codex collected the evaluation records, checked their file hashes and replayed the actions. It compared the agent’s coverage with scripted dispatch policies and verified each schedule’s maximum achievable score. [How verification works](slides.html#2)

I checked: Astra's status report to confirm that the Mac was idle, the Dec 15 run had finished and last week's public PRs were still open.

## December 17, 2026

I decided: to approve a separate test of a required status check before closing and to focus my next update on one worked example and one research question instead of more model results.

**Codex/Sol ran**

Codex prepared the meeting slides and a demo of successive requests to close deliveries. It also prepared an internal comparison of ordinary closing and a tool that requires a current status check. [Public slides](slides.html) · [Illustrative demo](demo.html) · [Published proposal](../2026-12-06-relief-dispatch-nov30-dec6/FACTCHECK.md)

I checked: a worked example that traces one request through a real run to confirm how the solver proves the best possible score.

## December 18, 2026

I decided: to treat the project as agent research, with dispatch as the test case, and to focus on whether a fresh status check or a reminder of known dates stops the agent from closing a request it could still serve.

**Codex/Sol ran**

Codex reviewed recorded closes and traced which delivery options were available. It prepared a replay study comparing the original information, a fresh status report and a reminder of known dates. It tested the code with scripted responses and kept the model replay on hold. [Public example of a close](slides.html#4)

I checked: the replay study's design and build, especially that it samples decisions by situation rather than only past mistakes, and that its tests passed.

## December 19, 2026

I decided: to hold off on new model runs until the research question is settled and to make this week's topic video about time-expanded networks.

**Codex/Sol ran**

Codex compared recorded input lengths with the available context and reviewed how those limits affect interpretation. It prepared the [weekly report](README.md) and adapted the [meeting demo](demo.html) for public use. Sol independently reviewed the study code. Codex tested timeouts and interrupted replies with a simulated service, checked the date reminders and compared a simple calendar rule with the full delivery check.

I checked: both video scripts and whether any recorded prompts were too long for the model's context window, and I had the project update fixed so it doesn't imply the replay study has results yet.

## December 20, 2026

I decided: to submit this week's work and to keep files with my contact details out of the team repo.

**Codex/Sol ran**

Codex checked the weekly submission files and tested how travel time and truck returns affect delivery windows on saved schedules. Sol reviewed the replay code, and Codex tested it with scripted replies.

I checked: the readiness report before pushing and whether the closing problem I'm studying still holds when trips take time.
