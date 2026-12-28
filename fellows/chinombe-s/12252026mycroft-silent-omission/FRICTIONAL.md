# Friction log — Sprint 18

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 18 of 18
**Commit:** [`5dc6d28`](https://github.com/nikbearbrown/mycroft/commit/5dc6d282f2c7de3e183a310997bba1759c6a33a2) — *gateway/bench: let the answer key require every flag, not any one*
**Pull request:** none open at the time of writing — pushed to the branch, not yet on `main`
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**Drive:** [weekly progress folder](https://drive.google.com/drive/folders/1lsZbRj89AGCRFOXec6SxIhQNFo0Jt1Ae?usp=sharing) · [STEM topic folder](https://drive.google.com/drive/folders/12F0vXfqPSc_DYILYvGHiRd5PCiYwq_N8?usp=sharing)
**STEM topic:** [REPORT.md](../12252026disaggregated-inference/REPORT.md) · [FRICTIONAL.md](../12252026disaggregated-inference/FRICTIONAL.md)

---

## 1. I shipped a known hole and wrote a test to keep it open

Sprint 17's report said the any-of limitation was "recorded rather than worked around." That is a defensible thing to do once. It is not defensible twice, and the thing that made it urgent this week was not a new discovery — it was noticing that the fixture set had not been frozen yet.

**The lesson that generalises.** The cost of fixing a thing is not constant over time. Writing it down as a known limitation is only honest if you also note when the price goes up. A fixture set is frozen; after that, changing the key means bumping and re-freezing a locked set and arguing about whether the old numbers still count. The window was open for one week and I nearly spent it on something else.

## 2. The one-line fix was the dangerous one — again

The obvious change is to make the matcher require everything. One function, one call site. I started writing it.

`value_matches` serves two fixture files, and the other one is frozen. `extract-001` lists seven synonyms for `direction` — *up, above, higher, raise, raised, increase, increased* — because a model will say exactly one of them. Flipping the matcher globally would have started failing all four extraction fixtures, which means Sprint 5's published pass rates would quietly mean something different, changed by a commit whose message is about contradiction reports.

This is the second sprint running where my first instinct was a small change with a large silent blast radius. In Sprint 17 it was loosening a drift check; here it was a one-line default.

**What I did about it.** The regression test answers each of the four frozen fixtures with one accepted value per field and asserts they all still pass. It is not there to catch a bug today — it exists to fail on whoever has this same clean idea next year.

## 3. A list of synonyms and a list of requirements look identical

The real defect was never in the grader. It was in the notation. `["up", "above", "higher"]` means *say any one of these*. `["Sentiment vs Guidance", "Guidance vs News Momentum"]` means *address both of these*. Both are a JSON array. The grader had no way to tell which it was holding, so it guessed the same way every time, and it guessed right in the case I happened to build first.

**The lesson that generalises.** When two different intentions share one representation, the code cannot be correct — it can only be correct for the case you tested.

## 4. I made the same mistake an hour after fixing it

Checking whether the answer sheet had been filled in, I wrote the check as *is the tier set, or the expected key set*. The expected key is pre-filled by the generator. The tier is the human field, and it is empty on all eleven.

So the check reported eleven of eleven done, and I said so out loud before catching it. Any-of over a list where both fields were required — in a different language, in a different file, an hour after spending a morning on exactly that bug.

**Why it is in this log rather than quietly fixed.** It is the strongest evidence I have that the error is structural rather than careless. If it can recur that fast under someone who has just been staring at it, "be more careful" is not the fix. Changing the notation is.

## 5. A test broke that I had not touched, and it was right

Changing `flags` from an array to an object broke the test asserting difficulty tracks flag count. It read `len(values["flags"])` and got **1** for a two-flag fixture, then demanded the fixture be labelled easy.

A true positive. The test was correct; the ground moved under it. The fix was not to patch the assertion but to put shape-reading in one helper, so the next shape change breaks one place instead of five.

## 6. The scope could have been much bigger, and was not

Before calling it done I audited every multi-entry list in the fixture set — ten of them. All genuine synonym sets. So this was specific to one field, not a pattern running through the project.

Worth recording because the opposite conclusion was available and would have been more impressive. "I found a systemic flaw" is a better sentence than "I found one." It would also have been false.

## Open at the close

- **The 11 labels.** Unchanged since 20 December. No tool can supply them, and the set cannot be frozen until they exist. The answer key got stricter this week; it still grades nothing.
- **Sprint 8 is parked.** `FINDINGS.md` records that it cannot be decided until `contra-003` and `extract-004` are ruled on. That has been true for months.
- **`FINDINGS.md` section 16 appears twice** (lines 666 and 707), and the two copies disagree on a price. `prices.json` says the second is right.
- **The run log has no entries for sprints 5, 7 and 11.** The work exists in FINDINGS; the dated record does not. Under P3 that is three holes in the provenance chain, and I will not invent dates to fill them.
- **`check_manifest` still has no vocabulary for "being drafted."** Logged in Sprint 17, unfixed.
- **The Groq API key has not been rotated.** Open since 10 September 2026 — three and a half months. This one is mine to keep raising and not mine to close.
