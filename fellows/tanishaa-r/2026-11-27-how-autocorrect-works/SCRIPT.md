# How Autocorrect Guesses Your Word (script draft for approval, v1)

**Fellow:** Tanishaa · **Channel:** @HumanitariansAI · **Narrator:** Bella (Kokoro `af_bella`, an AI voice; disclosed on screen and aloud)
**Target length:** about 2½ minutes (about 400 spoken words) · **Exports:** 16:9 at 3840×2160, plus a native 9:16 at 2160×3840
**Audience:** students new to the topic.
**Hook:** you type "teh" and your phone writes "the". It doesn't understand you. It makes a guess, and you can watch exactly how.
**Sync rules (from your earlier notes):**
- Every on-screen phrase uses Bella's own words and appears as she says it.
- Each scene shows its layout faintly from her first word, so the screen is never empty.
- No self-typing text.

Each beat lists what's **on screen** first, then what Bella **says**. **Bold** on-screen words are the exact words she says when they appear.

---

### B00 · Cold open: the ask (~12 s)
**On screen:**
- The Claude app with the greeting "Hi, Tanishaa".
- The composer shows *"How does my phone know I meant 'the' when I typed 'teh'?"*, and the first lines of the answer appear.
- A label reads "AI narration: Bella".

**Says:** "Hi, I am Tanishaa, and this video is about how autocorrect guesses your word. The voice you're hearing is Bella, an AI narrator reading a script Claude drafted and I approved."

### B01 · The hook (~11 s)
**On screen:** a phone keyboard. The word "teh" turns into "the". Key points: **it doesn't understand you** · **making a guess**.
**Says:** "You type t, e, h, and your phone changes it to the. It doesn't understand you. It's making a guess, and the guess is simpler than you'd think."

### B02 · Step one: is it a word? (~12 s)
**On screen:** a word list with a check. "teh" → **not on the list**.
**Says:** "First, it checks a list of real words. If what you typed is on the list, it leaves it alone. Teh is not on the list, so it needs a guess."

### B03 · Step two: every small change (~16 s)
**On screen:** four edit cards appear as Bella names them, each with an example made from "teh": **delete a letter** (eh) · **swap two neighbours** (the) · **replace one** (ten) · **add one** (tech). Then the count: **182**.
**Says:** "Next, it tries every small change. Delete a letter, swap two neighbours, replace one, or add one. For teh, that makes a hundred eighty-two different strings."

### B04 · Step three: keep the real words (~11 s)
**On screen:** a cloud of 182 grey strings. Most of them fade, and **eleven** real words stay: the, ten, tea, tech, eh, ted…
**Says:** "Most of them are nonsense. Only eleven are real words, like the, ten, tea and tech."

### B05 · Step four: pick the most common (~15 s)
**On screen:** bars showing how often each word appears per million words. **the: about 54,000**, **ten: 112**, **tea: 54**. "the" wins.
**Says:** "Then it picks the most common one. The shows up about fifty-four thousand times in every million words. Ten shows up only a hundred twelve times. So the wins."

### B06 · Worked example, run for real (~16 s)
**On screen:** real output from `demo/autocorrect_demo.py`, one row per word as she says it: **recieve → receive** · **thier → their** · **definately → definitely** · **korrect → correct**. Then: **one edit away**.
**Says:** "I ran this on words people often misspell. Recieve became receive. Thier became their. Definately became definitely. Korrect became correct. Each one was just one edit away."

### B07 · A surprise in the data (~15 s)
**On screen:** the web word list with **teh**, **recieve** and **definately** highlighted inside it. Then: **checked it against a dictionary**.
**Says:** "One surprise: the web word list I started with already had teh, recieve and definately in it, because people type them so often. I had to check it against a dictionary first."

### B08 · When common is wrong (~14 s)
**On screen:** **acress → across** (with "actress?" ghosted beside it) · **ther → the** (with "there?" ghosted). Key point: **common isn't always right**.
**Says:** "But common isn't always right. Acress became across, even if you meant actress. Ther became the, even if you meant there."

### B09 · Mistakes it can't see (~13 s)
**On screen:** the sentence "I want to **by** a book." The word "by" gets a check mark, meaning it's a real word, so nothing changes. Key point: **can't see it at all**.
**Says:** "And if your typo is a real word, this method can't see it at all. I want to by a book gets through, because by is a word."

### B10 · What phones add (~14 s)
**On screen:** a keyboard with the keys next to "e" highlighted: **which keys sit next to each other**. Then the surrounding words light up: **the words around it**.
**Says:** "That's why phone keyboards add more. They know which keys sit next to each other, and they read the words around it, to guess what you really meant."

### B11 · Verdict (~10 s)
**On screen:** a Claude-style card titled "How Autocorrect Guesses". Three lines appear, each on its words:
1. Try every small change.
2. Pick the most common real word.
3. Real-word mistakes slip through.

**Says:** "Three things to keep. Try every small change. Pick the most common real word. And real-word mistakes slip through."

### B12 · Your turn (~15 s)
**On screen:** "Your turn." The prompt is shown whole in a "paste into Claude" card. Steps appear as Bella names them: **1. five misspelled words** · **2. guess what it picks** · **3. check the code**.
> *"Act as my tutor. Give me five misspelled words. For each, have me guess what a simple autocorrect would pick, then show me the edit-distance code to check."*

**Says:** "Your turn. Ask Claude for five misspelled words. Guess what autocorrect would pick for each one, then check the code."

### B13 · Outro (~4 s)
**On screen:** "Autocorrect." in serif with a terracotta period, and @HumanitariansAI below.
**Says:** "How autocorrect guesses your word. At Humanitarians AI."

---

## Fact-check notes
**Real results** (`demo/autocorrect_demo.py`, output in `demo/autocorrect_output.json`):
- The word list is the top 50,000 words in `wordfreq` (English), kept only where the word is also in the macOS dictionary (`/usr/share/dict/words`, Webster's 2nd, public domain). That leaves 22,992 words.
- "teh": 182 strings one edit away, 11 of them real words. "the" is 53,700 per million, "ten" 112, "tea" 53.7.
- Results: recieve → receive, thier → their, definately → definitely, korrect → correct, wierd → weird, speling → spelling. Each was one edit away.
- acress → across (actress came third). ther → the.
- "teh", "recieve", "thier", "wierd", "definately" and "ther" are all in wordfreq's top 50,000.

**Sources to confirm before the build:**
- Peter Norvig, *How to Write a Spelling Corrector*: candidates are 1–2 edits away (delete, transpose, replace, insert), ranked by word frequency. "acress" is his example.
- Damerau (1964): most misspellings are a single error.
- Google's Gboard paper (Ouyang et al., 2017): uses a spatial model of the keys and a language model of the words around.

**Simplifications:**
- Real phones mix many more signals and learn from your own typing.
- The dictionary file has no plurals and few modern words, so the demo misses some words.

---

## Changes after approval (2026-12-12)
Bella's voice reads a misspelling as the real word: "recieve" sounds like "receive", and "teh" sounds like "tay". So these lines now describe each typo, and the screen still shows the typed letters:
- **B02 / B03:** "Teh" became **"T, E, H"**.
- **B06:** "I ran this on words people often misspell: receive with I before E, their with I before E, definitely with an A, and correct with a K. Every one came back fixed, and each was just one edit away."
- **B07:** "…already had T, E, H in it, and receive with I before E, because people type them so often…" ("definately" was dropped from this line).
- **B08:** "Actress, missing its T, became across, even if you meant actress. T, H, E, R became the, even if you meant there."
