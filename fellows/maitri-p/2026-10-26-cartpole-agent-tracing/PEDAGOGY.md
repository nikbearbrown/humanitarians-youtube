# PEDAGOGY — policy-decompilation-baseline

**Audience:** PM, fellows and early-career engineers.

**Goal:** after about 90 seconds, a viewer can say what was built this week, why the network uses ReLU, and what is *not* proven yet.

**Order and why:**
1. **Ask (B00):** open with the question "what is a trained agent doing inside?" so the rest of the video has a purpose.
2. **Plan (B01):** show the five-step pipeline and highlight steps 1–2, so this week sits inside the whole project.
3. **Agent (B02):** give the concrete shape and size before any theory. Small numbers (234 parameters, 24 neurons) make "fully traceable" believable.
4. **Why ReLU (B03):** the one idea that makes the project possible. Each neuron is off or a straight line, so the network becomes linear rules. It comes after the network so it has something to attach to.
5. **Recorder (B04):** what is saved and why it matters: one fixed dataset to check every method against.
6. **First look (B05):** the first evidence of structure (neurons that never switch), stated as a sign, not a result.
7. **Limits (B06):** said plainly. No rules yet, and the reproducibility gap. This keeps the claims honest.
8. **Next (B07):** the bridge to next week: fit rules, rebuild the network, test it.
9. **Your turn (B08):** the viewer tries the core idea (ReLU network → if/else rules) on a two-neuron example.

**Left out on purpose:**
- Training curves and exact scores, because they were not reported this week.
- Any rule-extraction numbers, because that is week 7's work.
