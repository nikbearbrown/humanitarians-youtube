# SCRIPT — It Only Happens At Scale

Week ending 2026-12-25 · `ai-` track.

Narration as delivered. Kokoro `am_onyx`; measured durations are the master clock.

**Total 2:47.3** across 8 beats. Master 16:9 3840×2160 · 166.63s.

---

### B00 — ASK · 21.29s

*ClaudeComposerAsk — greeting `Moi, Jainil` (Finnish)*

> Moi. This is Jainil. You ran the job over a thousand rows, it came back clean, you shipped it, and it fell over the same afternoon. The usual explanation is that the bug only happens at scale. It does not. It was there the whole time at exactly the same rate, and your test was never big enough to meet it. Today: what a clean run actually proves, which is far less than anyone assumes, and the one line of arithmetic that tells you how much less.

### B01 — BLUF · 12.57s (+0.8s lead silence)

*BrutalistHesitantWriter — types **fine**, deletes it, types **untested***

> The test came back clean, so the code is untested. Those are not the same claim, and a green run does not distinguish between them. A rare defect and no defect at all produce exactly the same output on a small sample.

### B02 — SETUP · 19.86s

*ClaudeBarChart — five bars climbing 1.0% to 95.0%*

> Say the defect fires once in ten thousand rows. Run your test over a hundred rows and you have a one percent chance of ever seeing it. A thousand rows, nine and a half percent. Five thousand, thirty-nine. You need ten thousand rows just to make it a coin flip, and thirty thousand before you are ninety-five percent likely to meet it even once. Most test fixtures are a few hundred rows.

### B03 — BODY · 26.96s

*PairedBars — the test column against a constant 40 in production*

> And this is where the phrase comes from. The same defect, the same rate, counted two ways. In a hundred test rows it is expected to fire one hundredth of a time. In a thousand, a tenth of a time. In one week of production at four hundred thousand rows, forty times. Nothing about the code changed between those columns. Nothing about the bug changed. The only thing that changed is how many rows walked past it, and that is the entire content of the phrase it only happens at scale.

### B04 — BODY · 30.93s

*CardSet — **What you ran** vs **What you ruled out***

> So here is the line of arithmetic. You tested a thousand rows and saw zero failures. The strongest thing you can say from that, at ninety-five percent confidence, is that the failure rate is probably no worse than one in three hundred and thirty-four. Not one in a thousand — one in three hundred and thirty-four, because zero out of a thousand is a perfectly ordinary outcome for a defect that common. And one in three hundred and thirty-four, across four hundred thousand rows a week, is about twelve hundred failures. That is what your clean test run is compatible with.

### B05 — LAND · 29.43s

*StageRail — three stages*

> Three things, and none of them need a bigger test machine. First, say out loud what failure rate would actually hurt you — one in a hundred, one in ten thousand, whichever it is, because until you name it you cannot size anything. Second, size the test to that rate: roughly three divided by it gets you ninety-five percent confidence of seeing it. And third, if you cannot run a test that big, then stop reporting absence. Report the bound instead. Saying we have ruled out anything worse than one in three hundred is a real result. A green tick is not.

### B06 — HANDOFF · 21.70s

*ClaudeComposerAsk — the prompt to paste*

> Your turn. Paste this into Claude. Take the last green test run you shipped on, find out how many rows it actually covered, and divide three by that number. That is the failure rate you have genuinely ruled out. Multiply it by your weekly volume, and you have the number of failures your clean run still permits. If that is larger than your error budget, the run proved nothing. And if nobody can tell you how many rows the test covered, that is the finding.

### B07 — OUTRO · 3.75s

*HaiTitleOutro — title restate · `@HumanitariansAI`*

> It only happens at scale. This is Jainil. Subscribe.

---

## Figures spoken, and where they come from

Every figure is in `rare_event_results.json`, computed in closed form and
confirmed by 200,000 simulated runs (worst disagreement 0.0006).

| Spoken | Exact | Key |
|---|---|---|
| 1% at 100 rows | 0.995% | `detection[0]` |
| nine and a half percent | 9.52% | `detection[1]` |
| thirty-nine | 39.35% | `detection[2]` |
| coin flip at 10,000 | 63.21% | `detection[3]` |
| 95% at 30,000 | 95.02% | `detection[4]` |
| forty times a week | 40.0 | `scale_gap[*].expected_in_production` |
| one in three hundred and thirty-four | 1 in 334 | `rule_of_three[1].one_in` |
| about twelve hundred failures | 1,196.5 | `rule_of_three[1].defects_per_week_at_bound` |
| three divided by the rate | 29,956 rows at 1-in-10,000 | `rows_needed[2]` |

## One claim in here is not a measurement

B02 closes on *"Most test fixtures are a few hundred rows."* That is an
assertion about practice, not something this script measured. It is offered
as context and the reel draws no number from it. Recorded in `FACTCHECK.md`.

## The 400,000 rows a week is stipulated

It is the scenario's premise, not a measurement of any real system. Every
per-week figure scales linearly with it, and the reel says "four hundred
thousand rows a week" rather than implying it is anybody's actual volume.
