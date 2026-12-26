# SCRIPT — Five Queries, Five Numbers

Week ending 2026-12-25 · `ai-` track · second explainer of the week.

Narration as delivered. Kokoro `am_onyx`; measured durations are the master clock.

**Total 2:46.1** across 8 beats. Master 16:9 3840×2160 · 165.46s. The Short
carries no endcard and runs the same length.

---

### B00 — ASK · 19.33s

*ClaudeComposerAsk — greeting `Dia duit, Jainil` (Irish)*

> Dia duit. This is Jainil. Finance says we shipped ninety-one thousand orders in November. Ops says a hundred and seventy-three thousand. Same table, same month, nobody has made a mistake, and both of them can show you the query. Today: one frozen table, one question, five answers that are all correct, and which of the arguments you are having about it actually matters.

### B01 — BLUF · 12.91s (+0.8s lead silence)

*BrutalistHesitantWriter — types **wrong**, deletes it, types **correct***

> Five queries, five answers, and four of them are correct. All five are. The number is not a property of the table — it is a property of four decisions somebody made on the way to writing the query, and nobody wrote those decisions down.

### B02 — SETUP · 26.68s

*ClaudeBarChart — five answers, ascending*

> Here are the five. Require a status of shipped and you get ninety-one thousand. Use the warehouse's local calendar, ninety-nine thousand four hundred and seventy-nine. Use U T C, ninety-nine thousand five hundred and sixteen. Count the rows the source actually sent, a hundred and one thousand. Join to order lines, a hundred and seventy-three thousand. The gap between the smallest and the largest is eighty-two thousand orders, which is ninety percent of the smallest one.

### B03 — BODY · 23.17s

*PairedBars — four decisions against one baseline*

> Now change one decision at a time and hold the rest. Switching the calendar from U T C to local moves the answer by thirty-seven orders, out of ninety-nine thousand. Requiring a status of shipped costs you eight and a half percent, because a NULL status is not the same as a cancellation. Keeping the replayed rows adds two percent. And counting order lines instead of orders adds seventy-four percent. Three of those are arguments. One of them is the whole disagreement.

### B04 — BODY · 32.55s

*CardSet — **Timezones** vs **What a row means***

> And that is worth sitting with, because the timezone argument is the one every team has. Here it is worth thirty-seven orders. Only one and two tenths percent of rows change month at all when you switch the clock, and they cancel out — the ones that leave November at one end are replaced by the ones that arrive at the other. That cancellation is a property of this table, where orders are spread evenly through time. If your volume spikes at month end, it will not cancel, and you should measure it rather than take my word for it. What does not cancel, on any table, is whether a row means an order or a line on an order.

### B05 — LAND · 20.78s

*StageRail — the clock · the grain · the null rule · the dedup rule*

> So, four things, and they belong written down next to the number rather than in somebody's head. Whose midnight ends the month. What one row is counted as. What a missing value means, because missing is not the same as no. And what the source replays. Any figure without those four attached is not a measurement, it is one person's reading. The cheapest fix in analytics is publishing the query beside the number, and almost nobody does it.

### B06 — HANDOFF · 25.94s

*ClaudeComposerAsk — the prompt to paste*

> Your turn. Paste this into Claude. Take the headline number on your main dashboard and write down four things about it: which timezone its day boundary uses, what one row means, what happens to nulls, and whether the source is deduplicated. Then go and ask whoever owns that dashboard the same four questions, without showing them your answers. If the two lists differ, you have just found your spread. And if nobody can answer, then the number was never defined, it was only computed.

### B07 — OUTRO · 3.95s

*HaiTitleOutro — title restate · `@HumanitariansAI`*

> Five queries, five numbers. This is Jainil. Subscribe.

---

## Figures spoken, and where they come from

All from `query_spread_results.json`.

| Spoken | Exact | Key |
|---|---|---|
| 91 thousand | 91,065 | `answers` Q4 |
| 99,479 / 99,516 | exact | `answers` Q2 / Q1 |
| 101 thousand | 101,556 | `answers` Q5 |
| 173 thousand | 173,091 | `answers` Q3 |
| 82 thousand spread, 90% | 82,026 / 90.1% | `spread_abs`, `spread_pct_of_lowest` |
| 37 orders | −37 | `cost_of_each_decision` calendar |
| 8.5% | −8.49% | nulls |
| 2% | +2.05% | duplicates |
| 74% | +73.93% | grain |
| 1.2% of rows change month | 1.22% | `table_facts` |

## The one claim that is not measured, and says so

B04 states that the calendar effect cancels **on this table**, because orders
are uniform in time, and that a month-end volume spike would break it. **The
spike case was not measured.** The narration says so in the same breath:
*"you should measure it rather than take my word for it."*

Four measured figures and one reasoned limitation, with the limitation
labelled out loud rather than left to sit beside them unmarked.
