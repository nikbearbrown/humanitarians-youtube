# Frictional log — Week of 2026-12-21

Process log for this piece of work, kept beside the evidence it describes. Entries are dated
and appended; earlier entries are never rewritten. See <https://www.humanitarians.ai/fellows>.

## Week of 2026-12-21 — written 2026-12-26

### GLM-5.4, Is the Second Loop Free?

**What I was working on.** An audit of GLM-5.4, Z.ai's first loop transformer, as two 4K masters with the same content, 16:9
and 9:16, built around the series' three checks: read the config, compute the cost, check each claim against its evidence.

**What I tried and expected.** GLM-5.4 runs 28 of its 78 layers twice on every token. SenseNova-Loop-9B, the loop model from
three weeks ago, saved weights but kept a full cache for every pass, so I expected the same here. The video splits the
question into three bills — weights, compute and cache — and counts each one.

**Where the work resisted, and what I did next.** The transformers model code was not where I looked for it, so the cache
claim had to be checked in other serving code. TokenSpeed's `glm_loop.py` shows the second pass reading the first pass's
cache and keeping only its own last 128 tokens: about 4 MB at a million tokens, where a full second set would take 33.8 GB.
That is the opposite of what I expected. The weights came out cleaner than expected too: taking away the vision encoder and
the two loop gates leaves exactly GLM-5.3's parameter count. Z.ai's results are published as images, so those numbers were
read by eye. The PROOF self-review of the first draft scored 12/12 but failed the production gate on four beats where a line
was voiced before its row had landed, and the draft ran past three minutes; both were fixed before any audio was generated.

**What Claude or another person contributed — and what I accepted, changed or rejected.** Claude, as the build agent,
downloaded and checked the config, the 142 weight-file headers, Z.ai's docs, the serving code and the rival model cards,
drafted and narrated the beat list, ran the PROOF self-review against the patterns' reveal timings, and rendered and checked
both cuts. I chose the model, set the PROOF standard, and accepted the cut.

**What I understand now, and what I still don't.** "Looping" is not one design: two models can both run layers twice and pay
very different cache bills. I still don't know how much of GLM-5.4's quality comes from the loop, because the only
with/without test is on a 30B model.

### Week 17 Progress: GLM-5.4 and the Jung AI Quiz

**What I was working on.** The week's progress update, as a second video, in 16:9 only and about a minute long: the GLM-5.4
explainer and what it found, and my work on Jung AI, where I added fixes and a quiz.

**What I tried and expected.** After the plan proposal and the tech spec, this week's Jung AI work moved to the tool itself.
I wanted the update to show that step beside the explainer.

**Where the work resisted, and what I did next.** The update names the fixes and the quiz without describing them, so it
does not claim more than it shows. Its PROOF check failed on one frame (a row voiced before it had landed), which was fixed
before audio.

**What Claude or another person contributed — and what I accepted, changed or rejected.** Claude, as the build agent, drafted
the update from the explainer's build results, ran a short PROOF check on it and rendered it. I did the Jung AI work and
accepted the cut.

**What I understand now, and what I still don't.** The proposal, the spec and the tool are now three separate steps I can
point to. I still don't know how the quiz holds up with people who haven't used Jung AI before.
