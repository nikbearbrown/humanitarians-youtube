# Frictional log

## December 7, 2026

I decided: to fix the failure labels as a separate harness update (v2.1) before any bigger retest, and to confirm it with one shift per model.

**Codex/Sol ran**

Sol implemented the harness v2.1 failure-label fix. A simulator rejection can stop a batch before the remaining calls execute. Codex reviewed the saved trace files and tested rejected batches, provider failures, late responses, attempt limits and normal finishes. The December 7 code review records the saved-file tests. The [earlier public update](../2026-12-06-relief-dispatch-nov30-dec6/FACTCHECK.md) describes the original harness.

I checked: the fix's code review and saved-trace tests before any new runs.

## December 8, 2026

I decided: what the Dec 10 deck would cover, keeping the public version to published results only.

**Codex/Sol ran**

Codex collected the confirmation traces, checked their hashes and compared the old and revised labels on the same events. It traced skipped calls back to the preceding simulator response and prepared a handoff for review. The December 8 trace audit records the event checks. The [public explanation of replay](../2026-12-06-relief-dispatch-nov30-dec6/FACTCHECK.md) describes how a reviewer can follow saved actions.

I checked: the confirmation results and the failure-label audit with Claude, including that every model's totals added up.

## December 9, 2026

I decided: to prepare the Dec 10 deck and a reading script, and sent my PM the third bi-weekly report.

**Codex/Sol ran**

Codex investigated what the saved records could establish when a reply contained no usable tool call. It also tested when the close tool should require a fresh check. A delivery can change the available trucks before the clock advances. Codex prepared the [public slides](slides.html) and [demo](demo.html) from the [published scorecards and study proposal](../2026-11-29-relief-dispatch-nov23-29/FACTCHECK.md).

I checked: with Claude, that my backfilled weekly reports covered everything in the Dec 4 instructions.

## December 10, 2026

I decided: to hold the v2.1 push and train a first learned dispatch policy, fixing its question and success measure before training.

**Codex/Sol ran**

Codex trained the first dispatch policy on public observations paired with the online solver’s actions. It compared the policies under the same information and action rules. For the historical close audit, it matched close attempts to the status visible when the agent chose the action. A status read earlier in the same batch reaches the agent only after that choice. The internal training and replay records document both checks. The [public scorecards](demo.html) illustrate why the timing of a close matters.

I checked: the first training results with Claude before counting them as a result.

## December 11, 2026

I decided: that the proposed status-check test needs a matching comparison without the check on the same worlds, and to report the Dec 10 meeting exactly as it happened.

**Codex/Sol ran**

Codex verified the transferred review files and replayed saved dispatches. It recomputed how many deliveries were possible immediately before and after each selected action. It also drafted an exploratory close-check protocol for review. The [public proposal](slides.html#slide-6) asks about the weakest repeat on fresh worlds. The separate exploratory draft examines the decisions to close on selected historical worlds.

I checked: the learned policy's decision-quality results, and asked for a fresh re-solve on a sample before trusting them.

## December 12, 2026

I decided: to teach rent or buy (ski rental) as this week's STEM topic, and to name this week's internal work publicly without its results.

**Codex/Sol ran**

Codex extended the decision checks to earliest-deadline-first and random dispatch, examined choices to wait, and compared the underlying world inputs after removing identifying metadata. It checked the [slides](slides.html) and [demo](demo.html) against their public sources and prepared the weekly submission. The internal verification receipts record the methods and results.

I checked: the ski-rental example's numbers with Claude before approving the topic.

## December 13, 2026

I decided: to approve both video scripts after edits that present the status-check test as a proposal, and to keep the Dec 10 deck as prepared.

**Codex/Sol ran**

Codex checked both videos in landscape and portrait. In the portrait version of Rent or buy, a chart marker touched the line. Codex reduced the marker size and line weight, then checked the corrected scene. For Relief Dispatch, it added the missing shot list and production brief before retrying assembly. The [production logs and final checks in PR #614](https://github.com/nikbearbrown/humanitarians-youtube/pull/614) cover both episodes. Codex also verified that the four files in the [Week 6 Drive folders](https://drive.google.com/drive/folders/1a6qficdkK4hhBwQk3d8hYRQUoLMdi93g) matched the local exports.

I checked: the final videos, the deck and the video PR with Claude before pushing.
