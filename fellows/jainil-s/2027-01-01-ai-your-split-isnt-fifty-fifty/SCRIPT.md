# SCRIPT — Your Split Isn't Fifty-Fifty

Week ending 2027-01-01 · `ai-` track · second of three explainers.

Narration as delivered. Kokoro `am_onyx`; measured durations are the master clock.

**Total 2:42.3** across 8 beats. Master 16:9 3840×2160. The Short carries no
endcard and runs the same length.

---

### B00 — ASK · 21.42s

*ClaudeComposerAsk*

> Sveiki. This is Jainil. You hash the user id, take it modulo two, and you get two groups that came out fifty point three to forty-nine point seven. That looks healthy, the test reads plus thirteen percent, and somebody wants to ship. Today: why the group sizes are the least interesting thing about a split, and why the same four lines of bucketing code can inflate a real five percent result to thirteen without anything looking wrong.

### B01 — BLUF · 14.87s (+0.8s lead silence)

*BrutalistHesitantWriter*

> Every experiment you run gets an identical split. If you hash the user id and nothing else, the hash does not know which experiment it is for. The same people land in the treatment arm every single time, forever, and nothing in the group sizes will ever tell you.

### B02 — SETUP · 18.92s

*ClaudeBarChart*

> Start with the thing people do check. A perfect hash gives you fifty-fifty plus noise. Over four hundred experiments at a thousand users, three quarters came out more than one percent lopsided, and the worst was off by ten. At a hundred thousand users it essentially never happens. So at small traffic an imbalance is not a bug. It is a hash working correctly.

### B03 — BODY · 28.67s

*ClaudeBarChart*

> Now the thing people do not check. Run two separate experiments on the same hundred thousand users. If the splits were independent, about half of those users would happen to land in the same arm twice. With an experiment salt mixed into the hash, that is exactly what you get: fifty point zero percent. With no salt, it is a hundred percent. Not ninety-eight, not a near-miss — every single user is in the same arm in both experiments, because the hash only ever saw the user id, and the user id did not change.

### B04 — BODY · 31.82s

*CardSet*

> And here is what it costs you. Say experiment one left a lasting eight percent lift on whoever it treated — a better onboarding flow, say, that those users keep benefiting from. Now you run experiment two, whose real effect is plus five percent. With a fresh salt you measure plus five point zero eight, and you act on it correctly. With the same split, your treatment group is the group that is already eight percent ahead, so you measure plus thirteen point four. That is two point seven times the truth, and there is nothing in the group sizes, the sample ratio check, or the dashboard that will tell you.

### B05 — LAND · 20.80s

*StageRail*

> Three things, and the first is the whole video. Salt the hash with the experiment identifier, so the user and the test together give a different split every time. That is a string concatenation. Second, check the overlap with your last experiment, not just the group sizes. It should be near half. And third, at low traffic expect lopsided sizes and do not go hunting for a cause, because the cause is arithmetic.

### B06 — HANDOFF · 21.16s

*ClaudeComposerAsk*

> Your turn. Paste this into Claude. Find the bucketing code behind your last two experiments and check one thing: does the hash input include the experiment identifier, or only the user id? Then take the assignment lists from both and work out what share of people were in the same arm twice. Near fifty percent and your splits were independent. Near a hundred and every result you have shipped since the first experiment needs looking at again.

### B07 — OUTRO · 3.82s

*HaiTitleOutro*

> Your split isn't fifty-fifty. This is Jainil. Subscribe.
