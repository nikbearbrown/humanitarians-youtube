# NARRATION-SCRIPT — from-rules-to-rag

**Format:** CLI-explainer, 14-beat spine (required 12 + three era beats; see PEDAGOGY.md) · **Skin:**
`claude` · **Persona:** none — direct author attribution, visible on-screen handle "Supriya" · **Register:**
plain language for a non-technical viewer: no unexplained jargon, but each era's real mechanism stated
precisely · **Voice:** Kokoro `af_bella` · **Ceiling:** the 16:9 must stay under ~175s so the 9:16 is
full-length.

**GATE P PASS — signed by Supriya 2026-12-05 (D, E: on-screen lines added; H and the rest: no change).** Every number spoken or shown traces to the saved output of
a script in `py/` (re-run twice on 2026-12-05, byte-identical) or to a source quoted in `FACTCHECK.md`.

**The through-line:** each era is a different answer to "what should the machine say next?", and each
answer fails in a specific way that the next era fixes.

**Pronunciation (spelled for the voice; on screen, the usual spelling):**
- "rag" lowercase (the word), as in the last two reels.
- "bert" lowercase, so it's said as the name, not spelled B-E-R-T.
- "word to vec" for word2vec, and "Eliza" for ELIZA.
- "point six six" for 0.66.
- To be confirmed by listening once audio exists.

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about how machines learned to choose the next word, from hand-written rules to rag.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "how did AI get from hand-written rules to RAG?"`;
output lines "1966 rules → 1990 counts → 2013 vectors" / "2017 attention → 2020 scale → 2020 RAG".

**B01 — PROBLEM**
> Every system in this story answers one question: what should the machine say next? Each answer failed in a specific way, and the next one fixed it.

*On screen:* the question builds; a timeline lays out six dated stops (1966 · 1990 · 2013 · 2017 · 2020 ·
2020), each with a one-word mechanism label (rules · counts · vectors · attention · scale · lookup).

**B02 — CLI**
> The ask. Rebuild one rule from Eliza, Joseph Weizenbaum's 1966 program.

*On screen:* greeting "The ask,", `claude "rebuild one ELIZA rule exactly as Weizenbaum published it: (0 YOU 0 ME)"`.

**B03 — CODE**
> A person writes the pattern: anything, "you", anything, "me". The program finds those keywords, cuts the sentence there, and pastes the middle into a fixed reply. Find, cut, paste.

*On screen:* `py/eliza_rule.py` verbatim (header comment with Weizenbaum's published rule, and `eliza()`).

**B04 — OUTPUT (era 1: rules)**
> On his own example, "It seems that you hate me," it answers: what makes you think I hate you? But "You are not like me" becomes "I are not like you." And "I feel hated by you" matches nothing. It never knew what a word meant.

*On screen:* the three real lines from `eliza_rule.out`. Each input is cut into its pieces (YOU · middle ·
ME) and the middle slides into the reply. The first lands ✓; "I ARE" is stamped "no grammar"; the third
gets "(no rule matches)", stamped "no meaning". Source chip "Weizenbaum, Comm. ACM, Jan 1966".

**B05 — CLI**
> The change. Stop writing rules. Count which word follows which in real text, and predict the most common.

*On screen:* greeting "The change,", `claude "stop writing rules: count which word follows which in real text"`,
running "updating…".

**B06 — CODE**
> IBM's translation team built on this in 1990. Here, a real Wall Street Journal sample, every next word counted.

*On screen:* `py/bigram.py` verbatim (loading the text, the `nxt` counter, `predict()`). Chip
"Penn Treebank sample (NLTK) · Wall Street Journal · 94,084 tokens incl. punctuation".

**B07 — OUTPUT (era 2: counts)**
> After "new", it predicts "york", 107 times out of 328. But about half the word pairs in fresh text never appeared once. It saw "stock fell", never "shares fell". To a counter, they're unrelated.

*On screen:* "new →" with bars for its most common next words; "york 107 / 328" (real `bigram.out`). Then
a 50.2% "never seen" bar. Then two rows: "stock fell: 1" ✓ / "shares fell: 0" ✗, with "stock ≠ shares"
for a counter. Quote chip from Brown et al. 1990: "n-gram models are linguistically simpleminded".

**B08 — ERA 3: word vectors**
> 2013, word to vec. Every word gets a list of numbers, tuned over billions of words to predict its neighbors. Words in similar company get similar lists. In real vectors, stock and shares score point six six; stock and banana, point three six. The catch: one fixed list per word, in every sentence.

*On screen:* "word2vec · Mikolov et al. 2013". The word "stock" unfolds into its first 5 real numbers
(`vectors.out`), "…50 numbers". Two similarity bars: stock–shares **0.656**, stock–banana **0.358**
(also cat–dog 0.943, cat–car 0.653). Label: "real vectors: GloVe (Stanford, 2014), a close follow-up to
word2vec · 50 numbers per word". Then the catch: "it" gets one list whatever it refers to.

**B09 — ERA 4: attention**
> 2017, the Transformer. Older models read one word at a time, squeezing everything into one running memory. A Transformer sees every word at once. For each word, it scores how relevant every other word is, then rebuilds it as a weighted mix of them. That's attention. In a real one, bert, "it" here draws most from "animal".

*On screen:* "Attention Is All You Need · Vaswani et al. 2017". First, a row of words read one by one into
a single box ("one running memory"). Then all words at once: lines from "it" to every word, thickness =
the real weight. Then the real BERT row (`attention.out`, average over all 12 layers × 12 heads): animal
**0.091** is the largest of any word. On screen (Flags D, E, approved): "attention: 2014 · attention-only:
2017" and "BERT base (2018) · average of 12 layers · not proof it understands".

**B10 — ERA 5: scale**
> 2020, GPT-3. Same task, predict the next word, but with 175 billion adjustable numbers. Error falls on a smooth, predictable curve as size, data and computing grow. And it learned new tasks from a few typed examples, with no retraining. But its knowledge freezes when training ends.

*On screen:* "GPT-3 · Brown et al. 2020 · 175B". A smooth falling curve labeled "error vs. size, data,
compute — Kaplan et al. 2020 (a power law)", drawn as the shape only, with no invented points. Then a
few-shot card quoting the paper: tasks "specified purely via text interaction", "without any gradient
updates or fine-tuning". Then "knowledge frozen at training".

**B11 — SUMMARY (era 6: lookup)**
> Rag adds the last step: look things up when the question arrives. In my last video, one page moved the same model from López Obrador to Claudia Sheinbaum. Rules, counts, vectors, attention, scale, lookup: each fixed the last one's failure.

*On screen:* "RAG · Lewis et al. 2020". The last reel's real result recalled (memory: López Obrador → with a
page: Claudia Sheinbaum). Then the six-step chain, each link showing the failure it fixed: no meaning →
unseen pairs → one list per word → one running memory → frozen knowledge.

**B12 — NEXT STEPS**
> Your turn. Paste this into Claude: build a tiny next-word predictor that counts word pairs in my text, then test it on a sentence it's never seen. Watch where counting breaks.

*On screen:* greeting "Your turn.", `claude "build a tiny next-word predictor that counts word pairs in my text, then test it on a sentence it's never seen"`,
running "paste this into Claude…".

**B13 — OUTRO**
> From rules to rag. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "From Rules to RAG" with full-size "Supriya".

---

**Word count:** first measured at 178.1s (460 words) — over the ceiling. Tightened 2026-12-05 per option
(a), wording only (all six eras and every mechanism sentence kept): B06, B07, B08, B10, B11, B12.
