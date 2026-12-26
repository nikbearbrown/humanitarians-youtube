# SCRIPT — Every Step Worked

Week ending 2026-12-11 · `ai-` track.

Narration as delivered. Kokoro `am_onyx`; measured durations are the master clock.

**Total 2:27.4** across 8 beats. Master 16:9 3840×2160 · 146.75s.

---

### B00 — ASK · 19.16s

*ClaudeComposerAsk* — greeting `Habari, Jainil` (Swahili)

> Habari. This is Jainil. You build a pipeline out of twenty steps, and every single one of them is ninety-nine percent reliable — a number most teams would be delighted with. The whole thing finishes about eighty-two percent of the time. Stretch it to a hundred steps and it is thirty-seven. Today: the arithmetic nobody does before building the chain, and what actually helps once you have.

### B01 — BLUF · 10.67s (+0.8s lead silence)

*BrutalistHesitantWriter* — types **succeeded**, deletes it, types **failed**

> Every step worked, and the run failed. Not because anything broke — because ninety-nine percent, a hundred times over, is thirty-seven percent. Nobody along the way did a single thing wrong.

### B02 — SETUP · 18.01s

*ClaudeBarChart* — four bars collapsing 95.1% → 36.6%

> Here it is, at ninety-nine percent a step. Five steps: ninety-five percent of runs finish, which is fine. Twenty steps, eighty-two. Fifty steps, sixty. A hundred steps, thirty-seven percent. Every step in that pipeline is doing exactly what it was built to do, at exactly the rate it was built to do it. The failure is multiplication.

### B03 — BODY · 21.12s

*CardSet* — two cards: the per-step rate a 95% target demands

> So turn it around. Say you want the whole thing to finish ninety-five percent of the time. At twenty steps, every step has to manage ninety-nine point seven four percent — about one failure in four hundred. At a hundred steps it is ninety-nine point nine five — about one in two thousand. That is the number that belongs on the design document, and it is nothing like the number anybody quotes for a single model call.

### B04 — BODY · 29.28s

*PairedBars* — five rows, retries vs permanent-failure share; the no-retries bar never moves

> Retries, then. Three retries a step, across a hundred steps. If every failure is random, you go from thirty-seven percent to effectively a hundred — which is exactly why retries are the first thing everybody reaches for. But a failure is only worth retrying if it would come out differently next time. Make half of them deterministic — a malformed record, an unsupported case, a prompt the model simply will not handle — and you are back at sixty-one. Make all of them deterministic, and three retries buy you nothing whatsoever.

### B05 — LAND · 18.56s

*StageRail* — count the steps · work out the demand · measure the split

> So, three things worth doing, in this order. Count your steps — most people have more than they think, because every tool call and every parse is one of them. Work out the per-step reliability that number actually demands. And then find out what fraction of your failures come out the same every single time, because that is precisely the fraction retries will never touch.

### B06 — HANDOFF · 26.47s

*ClaudeComposerAsk* — the prompt to paste

> Your turn. Paste this into Claude. Take one pipeline you actually run — an agent chain, an ETL job, anything with stages — count the steps honestly, including the ones you do not think of as steps, and work out the per-step success rate you need for the end-to-end number you have already promised somebody. Then go and look at last month's failures and sort them into the ones a retry fixed and the ones it did not. That ratio decides whether you need better retries or fewer steps.

### B07 — OUTRO · 3.33s

*HaiTitleOutro* — title restate · `@HumanitariansAI`

> Every step worked. This is Jainil. Subscribe.

---

## Rounding note

B03 says **"about one failure in four hundred"** and **"about one in two
thousand"**. The exact figures are **1-in-390** and **1-in-1,950**. The first
draft said "one in four hundred" and "one in two thousand" without the
hedge, which overstates the reel's own argument by about 2.5%; the word
"about" was added before audio generation and the exact figures are in
`README.md` and `FACTCHECK.md`.

## Numbers spoken, and where they come from

Every figure above is in `reliability_results.json`, computed in closed form
and confirmed by a 200,000-run Monte Carlo (worst disagreement 0.0048).

| Spoken | Exact | Key |
|---|---|---|
| 82% at 20 steps | 81.79% | `collapse_at_99[1]` |
| 37% at 100 steps | 36.60% | `collapse_at_99[3]` |
| 95% at 5 steps | 95.10% | `collapse_at_99[0]` |
| 60% at 50 steps | 60.50% | `collapse_at_99[2]` |
| 99.74% | 99.7439% | `required[1]` |
| 99.95% | 99.9487% | `required[3]` |
| "effectively a hundred" | 99.9999% | `retries[0]` |
| 61% at half deterministic | 60.58% | `retries[2]` |
| "nothing whatsoever" | 36.60% both sides | `retries[4]` |
