# NARRATION-SCRIPT: why-two-ai-chats-never-give-the-same-answer-twice

**Format:** CLI-explainer, 16-beat spine (the required 10, plus three cycles and two explain beats, TEMPERATURE and
WHICH QUESTIONS WOBBLE; see PEDAGOGY.md) · **Skin:** `claude` · **Persona:** none: the author is credited directly,
with a visible on-screen handle "Supriya" · **Register:** plain language for a non-technical viewer: no unexplained
jargon, but the real mechanism stated precisely · **Voice:** Kokoro `af_bella` · **Ceiling:** the 16:9 must stay under
~175s so the 9:16 is full-length.

**GATE P PASS: signed by Supriya 2027-01-01 (final numbers accepted; flag I, "mathematical shorthand" and the server wording kept as written).** Every number spoken or shown traces to the saved output of a script in `py/` or to a source quoted
in `FACTCHECK.md`.

**The through-line:** a model doesn't look up a finished answer. At every word it works out a list of options with
odds, and the app picks one at random, weighted by those odds. Temperature sets how strongly the favourite wins; at
zero it always wins, so the same question gets the same answer. Questions the model is sure about barely move even with
the dice rolling; where it's unsure, the wording changes, and sometimes the conclusion does too.

**Approved (plan decisions 1–5, 2027-01-01):** ocean / Canberra / hot-dog questions; three cycles (default → the odds →
temperature 0); B08 bars computed from the real hot-dog odds, labelled as computed; the hosted-chatbot caveat in B12;
the intro below.

**Plain words for the voice:** "model" (defined in B02 as the program that writes the replies); "odds" for
probabilities; "word" for token (B07 says once that they're strictly word pieces); "picked at random, weighted by the
odds" for sampling; "temperature" (defined in B08 by what it does); "setting(s)". Never spoken: "token", "logprob",
"logit", "softmax", "sampling", "distribution", "greedy", "deterministic", "LLM", "API", "seed", "top-p", "top-k",
"inference", "batch". The model name and version ("llama3.2") and Ollama stay on screen only (DOUBLE-CHECK LAW).
Percentages are rounded to whole numbers aloud. The exact figure is always on screen.

---

**B00 — INTRO**
> Hi, I am Supriya and this video is about why asking an AI the same question twice gets you two different answers.

*On screen:* composer, greeting "Hi, I am Supriya", ask `claude "why does the same question get a different answer every time?"`;
output lines "it rolls dice, on purpose" / "and we can watch them".

**B01 — PROBLEM**
> Ask a chatbot something, then ask again, word for word. A different answer. Is it broken? Making things up? Neither. It's rolling dice, on purpose, and we can watch the dice.

*On screen:* two chat windows side by side, the same question typed into both; two different replies type out (the real
`ocean_default.out` runs 3 and 1). A "≠" lands between them. Then a die rolls: "on purpose?".

**B02 — CLI**
> The ask. Have a small model called Llama, the program that writes replies, running on my laptop, write one sentence about the ocean, ten times.

*On screen:* greeting "The ask,", `claude "ask my local llama3.2 to write one sentence about the ocean, ten times"`.

**B03 — CODE**
> A plain loop: the same question, ten times, no settings changed. Then count how many different answers came back.

*On screen:* `py/runs.py` lines 5–17, verbatim. Highlights in sync: `SETTINGS = {}` → the loop → `len(set(answers))`.

**B04 — OUTPUT**
> Ten runs, ten different sentences. Same model, same question. Most start "The ocean is". A few start "The ocean, covering". Why?

*On screen:* the 10 real sentences from `ocean_default.out` stack up one by one (trimmed to the first ~10 words, with
"…"); the words where each departs from run 1 light up. Stamp: "**10 of 10** different" (`ocean_default.out`).

**B05 — CLI (the check)**
> The check. Show me the model's top three choices, with their odds, at every word.

*On screen:* greeting "The check,", `claude "show me the model's top three choices, with their odds, at every word"`,
running "checking…".

**B06 — CODE**
> The model can report its odds for every option. They come in a mathematical shorthand, and one line turns them into percentages.

*On screen:* `py/peek.py` lines 6–16, verbatim. Highlights: `top=3` → `step["top_logprobs"]` →
`100*math.exp(c["logprob"])` with the chip "log-odds → percent".

**B07 — OUTPUT**
> Here's the third word. "Is": forty-nine percent. A comma: forty-six. Nearly a coin flip. A model doesn't look up a finished answer. At every word, it works out options with odds, and one is picked at random, weighted by those odds. Strictly, word pieces. One different pick here, and the sentence takes another road: seven runs went "is", three went comma.

*On screen:* `peek_ocean.out` rows 1–3 build word by word: "The" 100.0%, "ocean" 97.4%, then the fork as a bar chart:
**" is" 48.9% · "," 45.6% · " covers" 4.4%**. A weighted spinner lands on "is"; the sentence branches into two roads,
labelled with the real run counts **7 × "The ocean is…"** and **3 × "The ocean, covering…"** (`ocean_default.out`).
Chip: "words = strictly, word pieces (see: why AI can't count letters)".

**B08 — TEMPERATURE**
> That pick is controlled by a setting called temperature. A yes-or-no question: is a hot dog a sandwich? The real odds for the first word: No, eighty-three percent. Yes, seventeen. Turn the temperature down, and the favorite takes over; at zero, it always wins. Turn it up, and the odds flatten. The default here is zero point eight.

*On screen:* the question, then two bars from `reshape.out` "raw": **No 82.6% · Yes 17.4%**. A temperature dial sweeps
while the bars reshape through the real computed values (`reshape.out`): T 0.2 → 100.0 / 0.0; 0.5 → 95.7 / 4.3;
**0.8 → 87.5 / 12.5** (dial rests here, marked "default"); 1.5 → 73.4 / 26.0; 2.0 → 66.2 / 30.4. Then the dial goes
to **0**: "always the top choice". Label throughout: "bars computed from the model's real odds". Small chip: "the app
also trims very unlikely words (top-k 40, top-p 0.9)".

**B09 — CLI (the revision)**
> The revision. Set the temperature to zero, and run all ten again.

*On screen:* greeting "The revision,", `claude "now set the temperature to zero and run all ten again"`, running "updating…".

**B10 — CODE (revised)**
> One line changes: the defaults become temperature zero. Nothing else.

*On screen:* `py/runs_t0.py` lines 5–14, verbatim, with line 5 highlighted, and the old line `SETTINGS = {}` struck
through above it (`diff runs.py runs_t0.py` = that one line).

**B11 — OUTPUT**
> Ten runs, one answer. I ran it again: identical, down to the last character. No dice roll, no difference.

*On screen:* the same sentence stamped down ten times (`ocean_t0.out`); stamp "**1 of 10** distinct". Then "rerun →
identical ✓" (byte-identical on rerun).

**B12 — WHICH QUESTIONS WOBBLE**
> At the default setting, not every question wobbles. The capital of Australia? Canberra, at a hundred percent: ten identical answers, dice and all. The hot dog? In three hundred runs, it said yes thirty-five times. The dice only matter where the model is unsure, and then the answer itself can flip. One caveat: big online chatbots can vary even at zero, because of how their servers juggle many requests.

*On screen:* two panels, both "default setting". Left: "Canberra" **100.0%** (`peek_canberra.out`) → 10 identical
answers (`canberra_default.out`, 1 of 10 distinct). Right: hot dog, 300 runs (`count.out`) as a dot grid: **265 No ·
35 Yes** (11.7%; computed 12.5%), and the one "Yes." from the ten recorded runs (`hotdog_default.out` run 5). Then
the caveat chip: "hosted chatbots: not always identical even at temperature 0, since server results can depend on
what else is being processed (Thinking Machines, 2025)".

**B13 — SUMMARY**
> So: at every word, a model works out odds. An answer is a weighted dice roll through them, and temperature sets how loaded the dice are. Different answers aren't a glitch. They show where the model was unsure.

*On screen:* a three-step chain animates: "odds at every word" → "weighted dice roll" → "temperature = how loaded".
Then "different answers = where it was unsure".

**B14 — NEXT STEPS**
> Your turn. Paste this into Claude: ask my local model a question I care about twenty times, and show me every word where its top choice was under seventy percent. Those close calls are where to double-check it.

*On screen:* greeting "Your turn.", `claude "ask my local model a question I care about twenty times, and show me every word where its top choice was under 70%"`,
running "paste this into Claude…".

**B15 — OUTRO**
> Why two AI chats never give the same answer twice. I am Supriya.

*On screen:* `ClaudeTitleOutroFilled`: "Why Two AI Chats Never Give the Same Answer Twice", with "Supriya" full-size.

---

**Word count:** 473 spoken words (first draft 559; tightened in wording only, no beat or fact removed) (counted from the quoted narration only). The last reel ran 470 words in 170.58s (about
2.76 words a second including beat gaps). If the measured audio passes ~172s, I'll tighten the wording (not the beats)
and re-measure before rendering. First cuts, if needed: B06's second sentence, and "same laptop" in B04.
