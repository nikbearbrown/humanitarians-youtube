# Physics Engine — Week 05

## 2026-11-02 to 2026-11-08 — error taxonomy, merging to main and the mid-term report
*Written 2026-12-16 (reconstructed from my work log, pull requests, CI runs and chat history; not written during the week)*

Hours Worked: 32 (my stated weekly hours; not a logged figure) · Meetings: Mon 2 Nov (I did not attend Thu 5 Nov)

**What I worked on**
- Error taxonomy: sorted 234 numeric problems by why they were declined (22 read by hand).
- Merged PR #7 and PR #6 (3 Nov) and Atharva's PR #8 (4 Nov) into `main` through the CI gate, after testing his branch on staging.
- Read Shailly's backend infrastructure document and checked her PR #9: CI green, not yet tested on staging or merged.
- Built and sent the mid-term report to Jash (4 Nov). It is not published in this folder.
- 3 to 4 Nov: built tools and an 85-problem test set for parser prompt experiments, ran the unchanged prompt twice (`v0`, `v0b`) and a variant (`v1`) once, and tried an offline check that declines when a stated number is never used. The tools were committed on 9 Nov (see week 06).

**What I tried, and what I expected**
- Tried: add the Supabase settings to my `main`-tracking service before the merge, switch it to deploy after CI, and merge in order #7, #6, #8. Expected (from my plan of action): confirm Atharva's frontend deploys cleanly through the pipeline.
- Tried: look at Shailly's backend work through the same pipeline. Expected (from my plan of action): confirm her Supabase backend deploys through the same pipeline.
- Tried: sort the declined problems into groups. Expected (from my plan of action): an error-analysis taxonomy from the parse-accuracy results.
- Tried: test Atharva's value-table commit on a local branch before taking it. I did not write down an expectation. Result: 7 problems answered (3 right, 3 wrong, 1 not comparable) and no new wrong answer. The table filled a value on 7 of 29 named-object problems, and no outcome change can be attributed to it.
- Tried: the prompt variant `v1` (decline when a quantity has more than one value) and the unused-number check. Expected (from my plan of action for week 5): an A/B test of parser prompt changes, judged by how many problems are newly answered, and how many of those are right and wrong.

**Where it resisted, and what I did next**
- 181 of 234 numeric problems (77%) were declined before any answer: the parser declined 39, there was no formula card for 61, and the card did not fit for 81. A prompt change cannot reach them.
- My `main` service had only two of the four variables it needed; sign-in would have worked and solves failed. I added the other two before merging.
- A probe of an old address returned 404 and told me nothing about the live service.
- The merge message opened in an editor I did not know how to leave (`Esc`, then `:wq`).
- I asked Claude to change document dates to the plan's. Claude declined, since a date records when work happened. I kept the real dates and the report shows the plan week beside the real completion date.
- Shailly's PR #9 needed her confirmation that the branch was final and a new Render secret; her branch changed three times in a day, so I did not test it yet.
- Run-to-run noise: of 85 problems, 76% (65) had the same outcome in all three runs (the earlier batch and two repeats of the unchanged prompt). The Doppler problem ClassicalMechanics-1665 flipped between right and wrong with the same engine, because the parser gave a source speed of +10 in one run and -10 in another. One run cannot judge a change, so each variant runs twice against two control runs.
- `v1` answered 4 problems (2 right, 2 wrong) against 6 for the control. "Parsed, no unknown found" rose from 10 to 25 and one parse failed. It fixed one of three target problems.
- The unused-number check would decline 12 of 14 wrong-answer rows and none of 12 right-answer rows. I designed it after seeing these answers, so it is not yet evidence.
- After the merges, the live site showed the sign-in page, the Atwood example solved with its diagram, `/health` ok, and an invalid token got a 401.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude proposed the merge order and the checks before it, and drafted the report, the cover emails and the work-log entries. I ran every command and pasted the output.
- Claude wrote the experiment tools (set builder, variant runner, comparison scripts) and the unused-number check. I ran them on the saved results and read the output.
- Accepted: the order and the checks. Changed: the meeting count (kept two a week), a sentence about a teammate's findings (removed), the long email (replaced by a short one) and the dates for one report row (removed). Rejected: taking Atharva's newer code into my branch before testing it.

**What I understand now, and what I still don't**
- Understand: a merge to `main` is a deploy, so the checks come first.
- Still unsure: whether the team's own live service deployed #8 and has the variables; whether new sign-ups work (the live address may not be in Supabase's redirect list).

**Evidence**
- https://github.com/jashshah127/humanitariansai/pull/6, https://github.com/jashshah127/humanitariansai/pull/7, https://github.com/jashshah127/humanitariansai/pull/8
- https://github.com/jashshah127/humanitariansai/commit/d1fee32 (documents and analysis scripts, 3 Nov)
- https://github.com/jashshah127/humanitariansai/blob/feature-harsh/physics-engine/docs/error-taxonomy.md
- The A/B tools and prompt variants were committed on 9 Nov (`bdf0254`, see week 06).
