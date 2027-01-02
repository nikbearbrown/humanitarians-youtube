# FACTCHECK — How AI Text Watermarks Work

Status: checked claim by claim by Claude, 2027-01-01, against the run and the sources; Rohan V.'s review pending.

Every spoken or on-screen claim, with where it comes from. Two kinds of source:

- **MEASURED**: `watermark.py` → `evidence/run.log`, `evidence/measurements.json`. A small open model (Qwen2.5-1.5B-Instruct, 4-bit) wrote
  short stories on this computer, with and without the watermark. Everything it wrote is in `evidence/answers.jsonl`; running
  `python watermark.py` recomputes every number from it without the model (done: identical).
- **SOURCED**: the paper the method comes from (arXiv 2301.10226), Google's paper on its own text watermark (Nature, 2024) and OpenAI's
  post, listed in [SOURCES.md](./SOURCES.md).

"Found" or "caught" means the checker's score is above 4, the paper's own bar (about 3 false alarms in 100,000 texts).

| Beat | Claim (as narrated / shown) | Value | Source | Verdict |
|---|---|---|---|---|
| B00 | Tested with a small AI model on my own computer | Qwen2.5-1.5B-Instruct, 4-bit | MEASURED | PASS |
| B01 | An AI writes one small piece at a time, often a whole word | word pieces | SOURCED: Nature paper: text is generated one token at a time from a probability for each | PASS |
| B01 | In this story the likeliest word was sharing, then bringing, enjoying and having | 47, 25, 14 and 6% | MEASURED (word piece 41 of the story "a rainy picnic") | PASS (one real step, chosen because all four words read well) |
| B02 | A secret key marks every possible word green or red, about half of each, and it changes after every word | green list, half | SOURCED: arXiv 2301.10226 (the previous word seeds the split) | PASS |
| B02 | The AI leans gently toward green; sharing 47 to 66 percent, bringing down to 3 | lean of 2, 46.8 → 66.3%, 24.9 → 2.9% | MEASURED; the lean is the paper's own setting | PASS |
| B03 | By luck you'd get about half green; my marked stories had about three quarters | 49.2% ordinary; 74.7% marked | MEASURED | PASS |
| B03 | The checker found the mark in 99 of 100, and in none of the ordinary ones | 99 of 100; 0 of 100 | MEASURED | PASS |
| B03 | An old novel passed as unmarked too | 0 of 150 passages, highest score 3.29 | MEASURED (a public-domain novel from 1865) | PASS |
| B03 | Without the key it looks like any other text | the wrong key finds 0 of 100, 50.1% green | MEASURED | PASS |
| B04 | First 25 pieces: nothing; 100: seven in ten; 190: nearly all | 0 of 100; 70 of 100; 91 of 92 | MEASURED | PASS (the paper's abstract says "as few as 25 tokens"; not with this model and these settings) |
| B04 | When there's only one right answer, there's nothing to choose, so there's no mark | 0 of 30, 49.4% green | MEASURED (counting, alphabets, tables); SOURCED: arXiv 2301.10226 and Nature: marks are weaker when the model has little choice | PASS |
| B05 | One word in ten swapped: 92 in 100 still caught; three in ten: 28; half: only two | 922, 280 and 15 of 1,000 | MEASURED (ten different random swaps of each of the 100 stories; 1.5% shown as 2) | PASS |
| B05 | By then the stories made no sense | random words in place of half the words | MEASURED (read by eye in the saved texts' recipe) | PASS |
| B06 | Reworded by the AI without the mark: 71 still caught | 71 of 100 (95% interval 61 to 79%) | MEASURED | PASS (a light rewrite: 69% of its three-word runs were unchanged) |
| B06 | Through French and back: 21 | 21 of 100 (interval 14 to 30%); 38% of runs unchanged | MEASURED | PASS |
| B06 | Retold from short notes: only two | 2 of 100 (interval 1 to 7%); 12% of runs unchanged | MEASURED | PASS |
| B06 | The mark fades as the words really change | the three rewrites in order | MEASURED | PASS |
| B06 | Google marks text from its Gemini app in a different way, and rewriting weakens that too | SynthID-Text | SOURCED: Nature: a different sampling method, "currently watermarking responses in Gemini"; such marks "are weakened by edits to the text, such as through LLM paraphrasing" | PASS |
| B07 | Finding the mark is good evidence; finding nothing proves nothing | advice | SOURCED: Nature: other methods are needed for text from systems that don't add a mark; MEASURED: short and rewritten texts go unfound | PASS |
| B07 | Never accuse someone because of one test | advice | SOURCED: OpenAI: even a low false-alarm rate gives many wrong results over a lot of text, and a mark could stigmatise people writing in a second language | PASS |

## Honest limits (said or shown where they matter)

- **One small model and one published method.** Other models, settings and companies will give other numbers. Google's own text
  watermark was not tested.
- **Each story is about 200 word pieces**, roughly 150 words. Longer texts are easier to check.
- **The word swaps are random.** Someone choosing words that still read well would do better at keeping the sense; the mark only cares
  how many words changed.
- **The "light" and "deep" rewrites are this small model's work.** It often copied whole sentences when asked to reword. A larger model
  changes more at once, so its light rewrite may remove more of the mark.
- **Four topics were replaced** because the model refused them or stopped early (under 150 pieces). That rule looks at length only,
  not at whether the mark was found.
- **The checker needs the key.** In this test I have it. With real products, only the company does.
