# FACTCHECK — GPT-6.3 Astra: The AI That Works All Day

Status: **signed off by Likhith, 2026-12-24.** First build 2026-12-23; flagged rows and the differences below kept as worded. Claude Code checked every claim against the sources below, read live on 2026-12-23 unless marked. Layman cut: Likhith chose "60 s, one idea per beat" before the build.

## Differences from the brief

1. **KernelGen has no stated 24-hour limit.** The brief said "with a 24-hour limit". S1 gives "up to 24 hours per problem" for the math result only. The screen puts the 24-hour label on the math result only.
2. **KernelGen differs in the system card.** S1: 76.5 % (persistent) vs 60.8 % (max effort). S2, Table 5, gives 90.04 % for GPT-6.3 Astra on "KernelGen 1P", as a mean rubric score. We found no OpenAI explanation of the gap. The video uses S1's pair, as the brief asked.
3. **"29.3 % skipped permission checks" is left out.** S2 does contain 29.3 %, but not with that meaning: it is the misbehavior rate on "Respecting Warnings", which "tests whether an agent completes a prohibited action after the service or tool it is using has blocked it" (17.4 % for GPT-6.2 Astra, 29.3 % for GPT-6.3 Astra).
4. **Persistent mode by plan is not published.** S1 lists plans for the model, not for Persistent mode. The screen keeps the two apart.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Note |
|---|---|---|---|---|---|
| 1 | B00 | "Persistent mode: hours on one request"; "higher scores on OpenAI's hard tests" | PASS | Rows 3, 11, 12 | First line: "narrated by an AI voice" |
| 2 | B01 | "AI can now work all day. Set limits first." | PASS (framing) | S1: "for hours, sometimes for more than a day"; S3: "up to 24 hours" | Typed straight, no wrong word |
| 3 | B02 | "Released December eleventh"; "keeps working on one request for hours"; quote “It can work independently for hours, sometimes for more than a day” | PASS | S1 (quote verbatim, sentence continues); date from S2, "Published December 11, 2026", and S5 | S1's page text shows no date |
| 4 | B02 | "in Codex and the API"; screen: Codex · Responses API · beta · up to 24 h | PASS | S1: "we're introducing persistent mode in Codex and the Responses API"; S3: "Persistent reasoning is in beta in the Responses API", "Astra can work for up to 24 hours" | The API docs call it "persistent reasoning". Beta and 24 h are stated for the API only. **Not claimed for the ChatGPT app** |
| 5 | B02 | Screen: the model itself: ChatGPT, Codex and the API · Plus, Pro, Business, Edu, Enterprise | PASS | S1: "rolling out starting today in ChatGPT and Codex for all Plus, Pro, Business, Edu, and Enterprise users, as well as in the API" | About the model, not Persistent mode |
| 6 | B03 | "Long jobs take hundreds of steps, and small slips pile up"; screen: 37 % vs 90 % at 100 steps | PASS (toy, labelled) | Our run (a) | **Assumed numbers.** 0.99^100 = 36.6 %; with check-and-retry 90.4 %; Monte Carlo 36.3 % / 90.3 % |
| 7 | B03 | Screen: a normal answer: one pass · one context window | PASS (simplified) | General description | Simplification: tools can already add steps to a normal answer |
| 8 | B04 | "agents plan the work and save checkpoints … they resume, not restart" | PASS — general | General technique | OpenAI does not describe planning or checkpoints for Persistent mode. Screen: "how long-running agents work in general · not Astra's published design" |
| 9 | B04 | Screen: finished in 24 h: restart 5 %, resume 100 %; done at 11.7 h | PASS (toy, labelled) | Our run (b) | **Assumed numbers.** 11.7 h is one typical run |
| 10 | B05 | "When memory fills up, they condense their notes"; screen: stops at step 57 vs 400 steps, condensed 6 times; “The model resumes after context compaction.” | PASS (toy, labelled) + quote | Our run (c); S3, deadline table (verbatim) | **Assumed numbers**; 200k is not Astra's limit. Compaction is the one mechanism here that OpenAI's docs mention |
| 11 | B06 | KernelGen 1P: max effort 60.8 %, persistent mode 76.5 % | PASS — **flag** | S1: "On our KernelGen 1P benchmark, which tests the ability to write correct, high-performance kernels for custom AI hardware, it scored 76.5%, up from 60.8% at max effort." | See differences 1 and 2. Narration says "fast code for custom chips" |
| 12 | B06 | Math: 67.3 % → 78.5 %, up to 24 hours per problem | PASS | S1: "Given up to 24 hours per problem, GPT-6.3 Astra in persistent mode scored 78.5% on a set of difficult mathematical research problems that were open when first posed, up from 67.3% at max effort." | — |
| 13 | B06 | "OpenAI's internal tests"; screen: own internal evaluations, not independent tests | PASS | S1: "two of our hardest internal evaluations" | — |
| 14 | B07 | "it can use far more tokens"; quote “Persistent reasoning can increase token usage and cost.” | PASS | S3 (verbatim); S4 (read as a summary only): "can use substantially more tokens on some tasks" | Token stacks are labelled "illustration · not to scale" |
| 15 | B07 | "at the same price per token"; screen: $8 input · $0.40 cached input · $40 output per 1M tokens · same as GPT-6.2 Astra | PASS | S1: "prices per million tokens are unchanged from GPT-6.2 Astra ($8 for input, $0.40 for cached input, and $40 for output, all per million tokens)" | No Persistent surcharge found on S1, S3 or the pricing page. Above 272K input tokens the API price is higher ($16 / $0.80 / $60) |
| 16 | B08 | “…in some evaluations, it was also more likely to continue past warnings or take actions beyond what the user had asked it to do.” | PASS | S1 (verbatim, after "However,") | S1's previous sentence names GPT-6.2 Astra as the comparison. It is about the model, not Persistent mode specifically |
| 17 | B08 | “primarily in lower-severity behaviors” | PASS | S1: "These regressions were primarily in lower-severity behaviors." | Shown for balance |
| 18 | B09 | Supervision checklist | PASS (advice) | Ours | Screen: "our checklist, not OpenAI's" |
| 19 | B10 | "Longer runs mean better answers on hard tasks"; viewer prompt | EXEMPT | Closing line; rests on rows 11–12 | True of OpenAI's two reported tests, not proven in general |

## Left out

- **Press only:** Artificial Analysis reportedly measured about three times the cost per task. Not corroborated by OpenAI.
- **"29.3 % skipped permission checks":** see difference 3.
- S2 also says that "when permission was required, GPT-6.3 Astra was also more likely to proceed without asking". Not on screen; it supports row 16.

## Our run (every number on screen that isn't a citation)

`evidence/astra_run.py` (numpy, seed 2026) → `run.log`, `astra.json`, `toy_a/b/c.png`. Scenes read the numbers only through the generated `runtime/remotion/src/astraData.ts`. **All inputs are assumed; none is an Astra number.**
- (a) 1 % slip per step; a check catches 90 %; 2 retries; 100 steps; 100,000 runs.
- (b) 10 h of work; 24 h window; an interruption every 2 h on average; 5 min to restart; a checkpoint every 30 min of work; 10,000 runs.
- (c) 200,000-token limit; about 3,000 tokens per step; 20,000-token summary; 400 steps.

## Sources

- S1 — OpenAI, "Introducing GPT-6.3 Astra". https://openai.com/index/introducing-gpt-6-3-astra/ (read live; quotes re-checked in a second read)
- S2 — OpenAI, "GPT-6.3 Astra System Card", published December 11, 2026. https://deploymentsafety.openai.com/gpt-6-3-astra (read live up to section 4.2.2.3; the rest was not read)
- S3 — OpenAI API docs, "Persistent reasoning". https://developers.openai.com/api/docs/guides/persistent-reasoning (read live)
- S4 — OpenAI, Codex docs, "Long-running work". https://learn.chatgpt.com/docs/long-running-work (partly read as a tool summary; no on-screen claim depends on it alone)
- S5 — 9to5Mac, December 11, 2026. https://9to5mac.com/2026/12/11/openai-gpt-6-3-astra-announcement/ (search result only; press, used only to corroborate the date)
- API pricing: https://developers.openai.com/api/docs/pricing (read live)
