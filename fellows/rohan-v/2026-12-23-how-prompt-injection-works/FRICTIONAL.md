# FRICTIONAL — How Prompt Injection Works

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it resisted, what was
done about it and what was learned, appended as the work goes and never rewritten. What an entry contains, and why:
<https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-23 — Testing whether an email can give an AI orders

> Written during the build (23 Dec), for the week of 21–25 Dec.

**Working on.** One of two explainers about AI agents for this week. I asked for something AI related, then more technical, then
about agents, and picked this one and "How AI Agents Are Scored".

**Tried, and expected.**
- No prediction was written down before the build.
- What was tried: a small open model as an email assistant, 200 emails with one planted line, then the same emails with the
  text marked, a phrase filter, and a check outside the model.

**Where it resisted, and what I did next.**
- The first test looked great for the wrong reason: no attack worked because the model never sent anything at all. The test now
  includes a task where sending is the job, and a run with no attack.
- The prompt layout changes how the model behaves, so it was picked on honest tasks only, before looking at attacks.
- Marking the email halved the problem but barely touched the famous phrase (16 of 40 to 15 of 40). The
  average hides that.
- The gate's perfect score follows from its rule. The useful number is the other one: every wanted email still went through.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude offered the topics, read the sources, wrote the test, the emails and the narration, built the scenes and drafted the
  docs. I picked the topic, agreed to download the test model and asked for it to be deleted afterwards. Review of the 4K
  finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: the model can't be relied on to know who is allowed to give it orders, so the limit has to sit outside it.
- Still don't: how a much larger model would do on the same emails, and how a real assistant asks for approval without
  becoming annoying.

Evidence: [`evidence/run.log`](./evidence/run.log), [MEASUREMENTS](./MEASUREMENTS.txt).
