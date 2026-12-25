# NARRATION-SCRIPT — why-ai-confidently-lies

**Format:** CLI-explainer, 15-beat spine (required 12 + three explain/output beats; see PEDAGOGY.md) ·
**Skin:** `claude` · **Persona:** none — direct author attribution, visible on-screen handle "Supriya" ·
**Register:** plain language for a non-technical viewer: no unexplained jargon, but the real mechanism
stated precisely · **Voice:** Kokoro `af_bella` · **Ceiling:** the 16:9 must stay under ~175s so the 9:16
is full-length.

**GATE P PASS — signed by Supriya 2026-12-05 (flags G, H: no change).** Every number spoken or shown traces to the saved output of
a script in `py/` (each run twice on 2026-12-05, byte-identical) or to a source quoted in `FACTCHECK.md`.

**The through-line:** a model writes by picking a likely next chunk, over and over. Nothing in that process
looks a fact up or checks it, so a true answer and an invented one come out in the same confident sentence.
The only trace of the difference is in odds the model never shows. Asking twice exposes it; checking the
source settles it.

**Approved wording (your decisions 1 and 2):** B10 carries "Nothing in the process checks facts, and nothing
in the words shows the difference; the only trace is in odds the model never shows you." B05 carries "It
isn't lying on purpose; it has no step that checks." The title stays "Why AI Confidently Lies".

**Pronunciation (spelled for the voice; on screen, the usual spelling):**
- "llama three point two" for llama3.2 (confirmed last reel).
- "archive" for arXiv (it is pronounced "archive").
- "D-O-I" for DOI; "D-O-I dot org" for doi.org.
- To confirm by listening once audio exists: "archive", "D-O-I".

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about why AI states false things with total confidence, even things that never existed.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "why does AI sound so sure when it's wrong?"`;
output lines "it writes the likeliest next chunk" / "nothing checks it".

**B01 — PROBLEM**
> I asked llama three point two, on my laptop, two questions about one famous 2017 paper. Its archive ID? Correct. Its D-O-I, a paper's permanent ID? The registry says that D-O-I doesn't exist. Same certainty.

*On screen:* the two real exchanges from `ask.out`, side by side: "…is arXiv:1706.03762." → arXiv lookup
✓ "Attention Is All You Need"; "…is: 10.18637/j.acl.2017.0015" → doi.org ✗ "no such DOI" (`check.out`).
Chip "llama3.2 3B · local · temperature 0".

**B02 — CLI**
> The ask. Replay both answers through the model's own file, and show how likely each chunk was.

*On screen:* greeting "The ask,", `claude "score each chunk of both answers with llama3.2's own model file: how likely was each one?"`.

**B03 — CODE**
> A model writes in chunks called tokens, ranking every possible next chunk by how likely it is. This code replays its exact answer and reads off those odds.

*On screen:* `py/probs.py` verbatim (`score()`). Chip "scored with llama.cpp, same model file" (Flag A).

**B04 — OUTPUT (the odds)**
> Most wording is near-certain in both; the difference hides in the ID. The archive ID's chunks: ninety-five percent or more; together, ninety-one. Six of the D-O-I's: forty-four to seventy-eight; together, four point four percent. In the words, you can't tell.

*On screen:* the two IDs as chunk strips, each chunk with its odds (`probs.out`): `170` 95% · `6` 100% · `.`
100% · `037` 96% · `62` 100% → **91.4%**; `10` 92% · `.` 100% · `186` 66% · `37` 55% · `/j` 97% · `.a` 44% ·
`cl` 73% · … · `001` 78% · `5` 57% → **4.4%**; the six chunks under 90% are highlighted. Then both full sentences again, identical in shape.

**B05 — HOW IT WRITES**
> The whole process: pick a likely chunk, add it, repeat. Nothing looks it up; nothing checks it. It learned what a D-O-I looks like, not this one. Researchers call this hallucination. It isn't lying on purpose; it has no step that checks.

*On screen:* a loop: ranked list → pick → append → repeat, with "look it up" and "check it" crossed out as
missing steps. The invented DOI with `10.18637` labeled "real prefix: Foundation for Open Access Statistic"
(Crossref). Label "hallucination: plausible yet nonfactual content · Huang et al. 2023".

**B06 — THE FORK**
> Right before the D-O-I, the word "not" was thirty percent likely. A colon, thirty-nine. At that one chunk, voicing doubt was nearly as likely as going ahead.

*On screen:* the sentence "…by Vaswani et al. is" with the branch (`probs.out`): `:` 39% (taken) → the DOI;
` not` 30% → "is not…".

**B07 — CLI (the change)**
> The change. If it's guessing, a second guess should differ. Ask each question ten times with randomness on, and look up every ID.

*On screen:* greeting "The change,", `claude "ask both questions ten times with randomness on, and look up every ID it gives"`,
running "updating…".

**B08 — CODE (revised)**
> Same model, at its normal setting, from ten different random starts. Every ID goes to the registry that issues it.

*On screen:* `py/draws.py` verbatim (the loop that asks and looks up). Chip "temperature 0.8 (ollama's
default) · seeds 1–10" (Flag D).

**B09 — OUTPUT**
> The archive ID: six of ten right. The four wrong ones are real papers about other things entirely. The D-O-I: nine answers, nine different D-O-Is. Not one exists.

*On screen:* ten rows per question (`draws.out`). arXiv: six ✓; four ✗ with the real titles they point to
("Domains of discontinuity in oriented flag manifolds" …). DOI: nine distinct DOIs, each stamped "no such DOI";
one draw "couldn't look it up".

**B10 — WHY IT SHOWS**
> When a model knows something, its answers agree. When it's guessing, they scatter, and researchers use that to catch it. Nothing in the process checks facts, and nothing in the words shows the difference; the only trace is in odds the model never shows you.

*On screen:* the two answer sets as dots: arXiv clustered, DOI scattered. Quote chip, SelfCheckGPT (Manakul et
al. 2023): "for hallucinated facts, stochastically sampled responses are likely to diverge and contradict one
another".

**B11 — WHY IT GUESSES**
> Why guess at all? Researchers at OpenAI and Georgia Tech argue that training and testing reward a guess over "I don't know", like an exam. And it's not just small models: one study found nearly one in five of GPT-4's citations invented.

*On screen:* quote chip, Kalai et al. 2025: "reward guessing over acknowledging uncertainty". Then Walters &
Wilder 2023 (Scientific Reports): "18% of the GPT-4 citations … are fabricated" (55% for GPT-3.5).

**B12 — SUMMARY**
> So a true answer and an invented one come from the same process, and sounding sure is not evidence. For IDs, quotes, and numbers: check the source, ask twice, or hand it the source to read.

*On screen:* the two sentences from B01 side by side, then the three habits: "check the source" · "ask twice" ·
"give it the source (RAG, week 13)".

**B13 — NEXT STEPS**
> Your turn. Paste this into Claude: ask a model for the D-O-Is of three papers I know, ask each twice, then look every one up at D-O-I dot org. Count how many exist.

*On screen:* greeting "Your turn.", `claude "ask a model for the DOIs of three papers I know, ask each twice, then look every one up at doi.org"`,
running "paste this into Claude…".

**B14 — OUTRO**
> Why AI confidently lies. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "Why AI Confidently Lies" with full-size "Supriya".

---

**Word count:** 445 spoken words (tightened from a 480-word first draft, then again after the first audio measure of 172.10s; no beats dropped). The last reel ran
about 2.77 words a second, so this should land near 163s; "D-O-I" spoken letter by letter may add a few
seconds. If measured audio passes ~172s, I tighten wording (not beats) and re-measure before rendering.
