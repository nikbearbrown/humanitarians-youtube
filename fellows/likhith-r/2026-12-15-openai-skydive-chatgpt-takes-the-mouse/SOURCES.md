# SOURCES — claude-hai-openai-skydive

Full claim-by-claim table and source list: FACTCHECK.md (S1–S6).

Corrections and notes applied while scripting (DOUBLE-CHECK LAW):
- Disability advocates editing a video: not in OpenAI's post (S1), which names Danny Kurtzman and Steve Way as co-founders of The Good Bad Things. CNBC (S3) reports both details. The card credits CNBC.
- Prompt injection: not in S1 or S3. Kept as a general risk of any screen-reading agent, labelled as ours (Likhith, 2026-12-15).
- "17× faster" is per-action response time, Default tier, against GPT-6.1 Terra on the Fast tier in existing ChatGPT computer use. It is not task time. The screen says "each action (response time)".
- OSWorld: OpenAI says "around 2 minutes … compared to 11 minutes … over 5× faster". The screen's "≈ 5.5×" is 11 ÷ 2 (flagged).
- 13 % waiting / 7.7× ceiling: our Amdahl derivation from OpenAI's rounded numbers, assuming the Default tier. The 26× case is in run.log.
- "Hands-free" is not OpenAI's word. The screen says "no clicking needed".
- Unpublished: Skydive's model name, latency in ms, accuracy %. Shown as unpublished or not shown.
- CNBC was first missed by a site fetch (404 on the date index), then found by search and read live.

Evidence run: evidence/skydive_run.py (numpy, seed 2026). Hesitant-writer seed: skydive-v (no trigger), simulated with evidence/hw_sim.ts.
