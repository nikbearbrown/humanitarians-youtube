# NARRATION-SCRIPT — why-ai-cant-count-letters

**Format:** CLI-explainer, 15-beat spine (required 12 + three explain/output beats; see PEDAGOGY.md) ·
**Skin:** `claude` · **Persona:** none — direct author attribution, visible on-screen handle "Supriya" ·
**Register:** plain language for a non-technical viewer: no unexplained jargon, but the real mechanism
stated precisely · **Voice:** Kokoro `af_bella` · **Ceiling:** the 16:9 must stay under ~175s so the 9:16
is full-length.

**GATE P PASS — signed by Supriya 2026-12-05 (A, E: on-screen lines added; others no change).** Every number spoken or shown traces to the saved output of a script in `py/` (each run
twice on 2026-12-05, byte-identical) or to a source quoted in `FACTCHECK.md`.

**The through-line:** the model never sees letters, only numbered chunks. Handing it letters isn't enough
on its own; making it go one letter at a time helps a lot but not completely. For an exact count, use a
program.

**Precision (your decision 3):** the on-screen title stays "Why AI Can't Count Letters"; the narration says
"often miscounts" and gives the real rates (14/38 plain, 31/38 at best).

**Pronunciation (spelled for the voice; on screen, the usual spelling):**
- "llama three point two" for llama3.2.
- "S-T-R, A-W, berry" for the three tokens: to be confirmed by listening once audio exists.

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about why AI can't count the letters in a word, and what it sees instead.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "why can't AI count the r's in strawberry?"`;
output lines "it doesn't see letters" / "it sees tokens: str · aw · berry".

**B01 — PROBLEM**
> I asked llama three point two, running on my laptop, how many times r appears in strawberry. It said two. There are three. Yet ask it to spell the word, and it's perfect.

*On screen:* the real exchange from `strawberry.out`: the question → **2**, stamped ✗ "true: 3". Then the
spell question → "S-T-R-A-W-B-E-R-R-Y" ✓. Chip "llama3.2 3B · local · temperature 0".

**B02 — CLI**
> The ask. Show the exact pieces this model reads, from the tokenizer inside its own file.

*On screen:* greeting "The ask,", `claude "show the exact tokens llama3.2 reads for “strawberry”, using the tokenizer inside its own model file"`.

**B03 — CODE**
> A tokenizer cuts text into chunks called tokens, and swaps each one for its number in a fixed list. This one loads from the model's own file, and its counts match.

*On screen:* `py/tokens.py` verbatim (loading the tokenizer from the model file, and `chunks()`). Chip
"count check: ollama 19 = tokenizer 19" (`tokens.out`).

**B04 — OUTPUT (what it sees)**
> In my question, strawberry arrives as three tokens: S-T-R, A-W, berry. Each one becomes a number. The model never receives letters, only the numbers. There's no r inside a number.

*On screen:* "strawberry" splits into three boxes `str` | `aw` | `berry`; each box flips to its number
**496 · 675 · 15717** (`tokens.out`). The letters fade; only the numbers go into a box labeled "the model".
The three r's highlight in the word, then vanish inside the numbers: "no r to count".

**B05 — WHY CHUNKS**
> Why chunks? The list was built by merging the most common neighboring pieces of text, so frequent words become single tokens, and text gets shorter. Drop the quote marks, and strawberry is one token. Still, two.

*On screen:* a short merge animation on letters (s·t → st, st·r → str, …) labeled "byte pair encoding ·
Sennrich et al. 2016", labeled "illustration" on screen (Flag E, approved): the method, not this model's actual merge order. Then
"vocabulary: 128,256 tokens" (`tokens.out`). Then the two real cuts side by side: `"strawberry"` →
str | aw | berry (3) and ` strawberry` → one token 73700; both answers: **2** (`strawberry.out`).

**B06 — HOW IT SPELLS**
> So how can it spell? Studies find models learn which letters a token contains indirectly, from patterns in their training text. It can recall a spelling. It never looks at one.

*On screen:* the token `berry` as a sealed box; beside it, a learned note "contains: b, e, r, r, y?",
labeled "learned indirectly · Kaushal & Mahowald, NAACL 2022". "recall ≠ look".

**B07 — CLI (the change)**
> The change. If it can't see letters, hand it letters. Thirty-eight words, three ways: plain, spelled with spaces, and one letter at a time with a running count.

*On screen:* greeting "The change,", `claude "test 38 words three ways: the plain question, the word spelled with spaces, and one letter at a time with a running count"`,
running "updating…".

**B08 — CODE (revised)**
> Same model, same settings, each word's most repeated letter. With spaces, every letter is its own token. The last version makes it write each letter out before giving a total.

*On screen:* `py/count38.py` verbatim (`spaced()` and `steps()`). Under `spaced()`, the real tokens of
`s t r a w b e r r y`: ten one-letter tokens (`tokens.out`).

**B09 — OUTPUT**
> Plain: fourteen of thirty-eight. It said two for thirty words; thirteen of its fourteen hits were that two. A letter three or more times: one of eighteen. Spaced: five. Worse. Letter by letter: thirty-one.

*On screen:* three bars fill in turn (`count38.out`): plain **14/38**, spaced **5/38**, letter by letter
**31/38**. Under "plain": "answered 2 for 30 of 38 · 13 of 14 hits were a 2" and "letter 3+ times: 1 of 18". Disclosure (Flag A, approved): "38 common words with repeated letters (hard case)".

**B10 — THE TWIST**
> Handing it letters wasn't enough: with spaces, strawberry became four. A study of many models found the same: they recognize letters but can't count them, especially letters that appear more than twice.

*On screen:* `s t r a w b e r r y` → **4** ✗ (`count38.out`). Quote chip, Fu et al. 2024: "models are
capable of recognizing the letters but not counting them". Then "letters appearing more than twice".

**B11 — WHAT HELPED**
> What helped was slowing down. A model rereads everything it has written, so each letter it writes, S, T, R, becomes a token it can see. Then it counts three. Still, seven of thirty-eight were wrong.

*On screen:* the real answer from `letters.out` writes out line by line (1. S … 10. Y, "Total: 3"); each
R lights up as its own token (`R` = 432). Chip "writing steps out first · Wei et al. 2022". Then
"31/38 · 7 still wrong".

**B12 — SUMMARY**
> A program counts characters directly: Python says three, every time. The model reads chunks and recalls spellings, so it often miscounts. For an exact count, have it use a tool.

*On screen:* `"strawberry".count("r")` → **3** (`strawberry.out`). Then the chain: letters → tokens →
numbers → a recalled spelling → a guess. Then "best method here: 31/38".

**B13 — NEXT STEPS**
> Your turn. Paste this into Claude: show me the tokens for my name and three tricky words, then ask a model to count a letter in each. Watch where the chunks fall when it slips.

*On screen:* greeting "Your turn.", `claude "show me the tokens for my name and three tricky words, then ask a model to count a letter in each"`,
running "paste this into Claude…".

**B14 — OUTRO**
> Why AI can't count letters. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "Why AI Can't Count Letters" with full-size "Supriya".

---

**Word count:** 432 spoken words. The last reel was 460 words at a first measure of 178.1s, so this
should land at about 170s. If measured audio passes ~172s, I tighten wording (not beats) and re-measure
before rendering.
