# Sources — How Autocorrect Guesses Your Word

Checked 2026-12-12 (the text of each source was read).

1. Peter Norvig, "How to Write a Spelling Corrector": https://norvig.com/spell-correct.html. It covers:
   - candidates from deletes, transposes ("swap two adjacent letters"), replaces and inserts, one edit and then two
   - ranking by word probability, counted from a corpus
   - "for a total of 54n+25" strings one edit away. For "teh" that's 187 before duplicates; the demo counts 182 distinct strings.
2. Tom Ouyang, David Rybach, Françoise Beaufays, Michael Riley (Google), "Mobile Keyboard Input Decoding with Finite-State Transducers", 2017: https://arxiv.org/abs/1704.03987. It covers:
   - "a spatial model is used to provide a probability distribution over" the keys, "typically a Gaussian distribution centered on each key center"
   - candidates ranked by "combined spatial and language model scores"
3. wordfreq (Robyn Speer), Python package 3.1.1: word frequencies for English (https://github.com/rspeer/wordfreq).
4. macOS `/usr/share/dict/words` (Webster's Second International, public domain).
5. My own experiment: `demo/autocorrect_demo.py`, output in `demo/autocorrect_output.json`.
