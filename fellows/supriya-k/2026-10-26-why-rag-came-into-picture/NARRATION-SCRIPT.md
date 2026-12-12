# NARRATION-SCRIPT — why-rag-came-into-picture

**Format:** CLI-explainer, 12-beat required spine · **Skin:** `claude` · **Persona:** none — direct
author attribution, visible on-screen handle "Supriya" (no "in for X") · **Register:** plain language
for any non-technical viewer (no jargon in the narration) · **Voice:** Kokoro `af_bella` · **Words:**
see the count at the bottom · **Ceiling:** the 16:9 must stay under ~175s so the 9:16 (plus its 4.5s
endcard) is full-length.

**GATE P PASS — signed by Supriya 2026-12-04 (all flags no change).** Once approved, this text goes into `beat_sheet.json`,
which becomes the source of truth. Every model answer spoken or shown below is the real, saved output of
`py/*.py` (see `py/*.out`; re-run twice on 2026-12-04, byte-identical). Every outside fact traces to a
source in `FACTCHECK.md`. Companion to `what-is-rag-eli5` (that reel: HOW; this reel: WHY).

**Pronunciation:**
- Narration writes **"rag" in lowercase** so Kokoro says the word (/ɹæɡ/), as approved for the last
  reel. On-screen text keeps "RAG".
- "Sheinbaum" phonemizes as /ʃˈeɪnbaʊm/ (SHANE-bowm), which is right.
- "López Obrador" phonemizes with English stress (AH-bra-dor, not o-bra-DOR). It's recognizable. To be
  confirmed by listening; if it sounds wrong, flag it to Supriya for a phonetic fix.

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about why rag was invented, the problem with AI that only answers from memory.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "why was RAG invented? what was wrong with plain AI?"`;
output lines "memory goes out of date" / "pages can be updated".

**B01 — PROBLEM**
> Picture a friend who has read millions of pages. Then, one day, they stop reading. Everything they know comes from before that day. An AI model works the same way. The one on my computer stopped reading in December 2023. It came out in September 2024. Six days later, Mexico had a new president.

*On screen:* a reader with a book stack; the stack stops growing at a dated line. Timeline builds:
**Dec 2023** "training data ends" → **Sept 25, 2024** "llama3.2 released" → **Oct 1, 2024** "Mexico's new
president takes office". The gap of six days is highlighted. Source chip: "Llama 3.2 model card".

**B02 — CLI**
> The ask. Let's put the question to the model, with nothing to read. Who is the President of Mexico?

*On screen:* greeting "The ask,", `claude "ask my local model who the President of Mexico is. No notes, just its memory"`.

**B03 — CODE**
> Here's the real code. The question goes straight in. Nothing else. So whatever comes back has to come from memory.

*On screen:* `py/memory_only.py` verbatim, plus the memory branch of `ask()` from `py/rag.py`
(`if pages is None: prompt = q`).

**B04 — OUTPUT**
> And it answers, sounding completely sure. Andrés Manuel López Obrador has been the President of Mexico since 2018. That was true when it stopped reading. It isn't now. Claudia Sheinbaum took office on October 1, 2024. And it can't tell us where its answer came from. It just remembers.

*On screen:* the real reply types out verbatim from `py/memory_only.out`: "Andrés Manuel López Obrador has
been the President of Mexico since December 1, 2018." A stamp "OUT OF DATE" lands. Beneath: "Since Oct 1,
2024: Claudia Sheinbaum". A "source?" tag beside the reply shows an empty slot.

**B05 — CLI**
> The change. Don't make it remember. Hand it a page with the news, and one rule: use only these notes.

*On screen:* greeting "The change,", `claude "give it one page with the news, and tell it to use only that page"`,
running "updating…".

**B06 — CODE**
> One page, one sentence. On October 1, 2024, Claudia Sheinbaum became President of Mexico. It goes in with the question, along with the rule.

*On screen:* `py/rag.py` verbatim: `PAGE_2024`, `RULE`, and the notes branch of `ask()`, with
`with_page.py`'s single call. Chip "REAL MODEL · REAL NEWS".

**B07 — OUTPUT**
> Same model. Same question. Now it says: Claudia Sheinbaum. Nothing inside the model changed. It had the right page in front of it, and we can point to that page.

*On screen:* the page card slides in beside the question; the answer "Claudia Sheinbaum." (real
`with_page.out`) appears with a line drawn back to the page. The "source?" slot from B04 now holds the page.

**B08 — PROOF**
> Is the page really doing the work? Swap it for a page from 2018. Now it says López Obrador again. The answer follows the page. The researchers who named rag ran this test at scale. They swapped a 2016 copy of Wikipedia for a 2018 one, and asked about 82 world leaders who had changed. The answers moved with the pages. No retraining.

*On screen:* the 2024 page is swapped for the 2018 page; answer "Andrés Manuel López Obrador is the
President of Mexico." (real `swap.out`). Then the paper's result builds as bars: matching pages 70% (2016)
and 68% (2018) correct; mismatched 12% and 4%. Source chip: "Lewis et al. 2020".

**B09 — SUMMARY**
> That's why rag came along. In 2020, those researchers wrote down three problems with AI that only remembers. You can't easily update what it knows. It can't show where an answer came from. And it may make things up. Rag doesn't throw the memory away. It adds pages you can change and check. But a wrong page still gives a wrong answer, so keep the pages right.

*On screen:* three cards build, each quoting the paper's own words (short fragments): "cannot easily expand
or revise their memory" → **swap a page**; "can't straightforwardly provide insight into their predictions"
→ **point to the page**; "may produce 'hallucinations'" → **answer from the page**. Then "wrong page →
wrong answer" (the B08 2018 swap, recalled).

**B10 — NEXT STEPS**
> Your turn. Paste this into Claude: help me ask a local AI about something from last month, then ask again with a news page pasted in. Compare the two answers. If they're different, you've just seen why rag exists.

*On screen:* greeting "Your turn.", `claude "help me ask a local AI about last month's news, then again with a news page pasted in. Compare."`,
running "paste this into Claude…".

**B11 — OUTRO**
> Why rag? Because memory goes out of date, and pages can be updated. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "Why RAG?" with full-size "Supriya".

---

**Word count:** 423 words · estimated ~141s at the last reel's measured pace (397 words → 132.25s, about
3.0 words/s), and ~165s at the slower 2.56 words/s of earlier reels. Either way it's under the ~175s
ceiling. If measured audio passes ~170s, I stop and tighten before rendering.
