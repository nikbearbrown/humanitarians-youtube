# NARRATION-SCRIPT — what-is-rag-eli5

**Format:** CLI-explainer, 12-beat required spine · **Skin:** `claude` · **Persona:** none — direct
author attribution, visible on-screen handle "Supriya" (no "in for X") · **Register:** explain-like-I'm-six
(plain words, no jargon in the narration) · **Voice:** Kokoro `af_bella` · **Words:** see the count at
the bottom · **Ceiling:** the 16:9 must stay under ~175s so the 9:16 (plus its 4.5s endcard) is full-length.

**GATE P PASS — signed by Supriya 2026-12-03 (all flags no change).** Once approved, this text goes into `beat_sheet.json`, which becomes the
source of truth. Every result spoken or shown below is the real, saved output of `py/*.py`
(see `py/*.out`; re-run twice, byte-identical). The pages are made up, on purpose, and labeled "toy
example" on screen.

**Pronunciation (Supriya, 2026-12-03):** the narration text writes **"rag" in lowercase** so Kokoro says it
as the word, like a cloth. Kokoro phonemizes "RAG" as spelled letters (/ɑːɹ ɹeɪ dʒiː/) and "rag" as /ɹæɡ/,
checked with its own pronunciation step. On-screen text keeps "RAG". To be confirmed by listening once
audio exists. If it sounds wrong, flag it to Supriya for a phonetic fix.

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about what rag really is, explained like you're six.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "what is RAG? explain it like I'm six"`;
output lines "RAG = look it up, then answer." / "a librarian, not a guesser".

**B01 — PROBLEM**
> Imagine a clever friend who has read lots and lots of books. Ask them anything, and they answer from memory. So I asked a real AI, running on my own computer: what does the hamster eat? It said: hamster food, fruits, vegetables. Fine for most hamsters. But I meant our class hamster. It can't know about ours. It answered from memory anyway.

*On screen:* a friend with a speech bubble that types out the real reply from `py/memory_only.out`
verbatim: "Hamsters are omnivores and typically eat a diet of commercial hamster food, fruits, vegetables,
and occasional treats like nuts or seeds." Tag: "no pages · real output".

**B02 — CLI**
> So let's build a helper that works like a librarian. Before she answers, she looks it up. Here's the ask.

*On screen:* greeting "The ask,", `claude "build a tiny helper: find the best page, then answer only from it"`.

**B03 — CODE**
> Our shelf has four pages. One of them says what our hamster eats. To pick a page, the helper counts how many words from the question are on each page. Most matches wins. The AI gets only that page, with one rule: if the page doesn't say, say "I don't know."

*On screen:* `py/rag_v1.py` verbatim (the `score` function and the `__main__` block), plus the `RULE`
line from `py/rag.py`. Chip "TOY EXAMPLE".

**B04 — OUTPUT**
> Uh oh. The bus page wins, with four matches. Why? It has the word "the" four times. So the AI reads about the bus, and says: I don't know. That's honest. But it's the wrong page.

*On screen:* four page cards on a shelf; score bars grow to 1 / **4** / 2 / 1 (real `rag_v1.out`);
the four "the"s on the bus page light up; the bus page is pulled; answer "I don't know." appears.

**B05 — CLI**
> The change. Little words like "the" and "what" show up in almost everything we write. They don't help us find anything. So, skip them.

*On screen:* greeting "The change,", `claude "skip little words like 'the' and 'what' when counting matches"`,
running "updating…".

**B06 — CODE**
> One new list: the little words to skip. Now only the important words count. Hamster. And eat.

*On screen:* `py/rag_v2.py` verbatim, with the `LITTLE` set and the `- LITTLE` highlighted.

**B07 — OUTPUT**
> Count again. The bus page drops to zero. The hamster page wins, with two. The AI reads it and says: broccoli and popcorn. That's our hamster.

*On screen:* the B04 bars re-settle to 1 / 0 / **2** / 0 (real `rag_v2.out`); the broccoli page is
pulled; answer "Broccoli and popcorn." appears.

**B08 — PROOF**
> But is it really reading the page? Let's check. I changed one page: our hamster likes to eat peas. Same question. Now it says: peas. The answer came from the page, not from memory.

*On screen:* "broccoli and popcorn" on page 3 is crossed out and rewritten "peas"; same question; answer
"Peas." (real `swap.out`).

**B09 — SUMMARY**
> That's rag. It stands for three big words, but here's what they mean. Find the right pages. Add them to the question, like an open-book test. Then answer from those pages. Real ones search far more pages, and match smarter than counting words. And if a page is wrong, the answer will be too. So keep your shelf right.

*On screen:* three steps build in, each under its real word: **Retrieval** → find · **Augmented** →
add · **Generation** → answer. Then "wrong page → wrong answer" (the B08 peas swap, recalled).

**B10 — NEXT STEPS**
> Your turn. Paste this into Claude: build a tiny look-it-up helper for my own notes, and make it say "I don't know" when my notes don't say. Then ask it something your notes don't cover. A good helper admits it.

*On screen:* greeting "Your turn.", `claude "build a tiny look-it-up helper for my notes. If they don't say, it says 'I don't know'"`,
running "paste this into Claude…".

**B11 — OUTRO**
> What is rag? Look it up, then answer. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled` — "What Is RAG?" with full-size "Supriya".

---

**Word count:** 397 words · estimated ~155s at the measured 2.56 words/s (earlier reels). Short, child-paced sentences may read slower — if measured audio passes ~170s I stop and tighten before rendering.
