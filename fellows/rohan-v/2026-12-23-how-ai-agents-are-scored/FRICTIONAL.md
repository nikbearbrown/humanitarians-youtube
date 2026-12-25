# FRICTIONAL — How AI Agents Are Scored

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it resisted, what was
done about it and what was learned, appended as the work goes and never rewritten. What an entry contains, and why:
<https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-23 — Scoring the same 400 runs three ways

> Written during the build (23 Dec), for the week of 21–25 Dec.

**Working on.** One of two explainers about AI agents for this week. I asked for something AI related, then more technical, then
about agents, and picked this one and "How Prompt Injection Works".

**Tried, and expected.**
- No prediction was written down before the build.
- What was tried: a small open model as a booking agent, ten jobs, forty tries each, scored by its steps, its word and the final
  bookings.

**Where it resisted, and what I did next.**
- The scorer itself had a mistake, in a film about scoring. It counted "finished" as "said it worked", but 22 closing messages
  admit a problem. Reading the messages, not just the totals, is what found it.
- Exact steps are a harsh test. Forgiving look-ups and refused actions takes the wrongly failed runs from 121 to 30, so the notes
  give both.
- Checking only the result isn't perfect either: an agent could break something and put it back. The advice says "any safe route".
- Another fellow covered repeat runs earlier this month. It stays, as one part of six, because here it is measured.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude offered the topics, read the sources, wrote the jobs, the test and the narration, built the scenes and drafted the docs.
  I picked the topic, agreed to download the test model and asked for it to be deleted afterwards. Review of the 4K finals was
  pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: an agent's message, its steps and its result can give three very different scores for the same work.
- Still don't: how to score a job where there is no single right result, such as writing.

Evidence: [`evidence/run.log`](./evidence/run.log), [MEASUREMENTS](./MEASUREMENTS.txt).
