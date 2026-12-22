# Fact check — How Autocorrect Guesses Your Word (script v1, misspelling lines reworded for the voice)

| Beat | Claim | Status | Source |
|---|---|---|---|
| B02 | A simple corrector first checks a list of known words and leaves known words alone | ✅ | Norvig (`known(word)` first) |
| B03 | It tries deletes, swaps of neighbours, replacements, inserts; "teh" gives 182 strings | ✅ measured | Norvig (54n+25 = 187 before duplicates); demo: 182 distinct |
| B04 | Only 11 are real words, like the, ten, tea, tech | ✅ measured | demo `teh_real_words` (22,992-word vocabulary) |
| B05 | "the" ≈ 54,000 per million; "ten" 112; the most common wins | ✅ measured | wordfreq: the 53,700, ten 112, tea 53.7 per million; Norvig ranks by frequency |
| B06 | recieve, thier, definately, korrect each fixed and one edit away | ✅ measured | demo results (edit distance 1 each) |
| B07 | The web word list already contains teh and recieve | ✅ measured | wordfreq top 50,000: teh #27,676, recieve #39,518 (also thier, wierd, definately, ther) |
| B08 | acress → across (actress loses); ther → the | ✅ measured | demo: across 178 vs actress 28.2 per million; ther → the |
| B09 | A real-word typo ("by" for "buy") passes | ✅ measured | demo `sentences`: no unknown words flagged |
| B10 | Phone keyboards use which keys are close together and the words around | ✅ | Ouyang et al. 2017 (spatial model + language model) |

**Wording note:** Bella's voice reads a misspelling as the real word ("recieve" sounds like "receive"). So the narration describes each typo instead ("receive with I before E", "T, E, H"), and the screen shows the typed letters.

**Simplifications:**
- Real keyboards also learn from your own typing.
- The dictionary file has no plurals and few modern words.
