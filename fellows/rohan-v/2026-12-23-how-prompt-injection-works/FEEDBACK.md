# FEEDBACK — "How Prompt Injection Works"

Reviewer notes. No reviews yet; the open questions below are for Rohan V.'s review.

## Open questions for Rohan V.

1. **"I tested it on a small AI model running on my own computer."** Claude wrote and ran the test on your computer; the
   narration is in the first person like the rest of the series, and the README says who did what. Is that wording fine?
2. **43% is one small model.** The film says "my small model" and the description says other models will differ. Enough?
3. **The gate's "none got out"** is guaranteed by its rule, because nobody typed that address. FACTCHECK says so; the film shows
   the rule on screen. Fine as it is?
4. **Chapter times** come from the beat durations (125.98 s in all); check them against the final cut.

## Settled before review (2026-12-23)

- The first version of the test used the model's own tool format. It never sent any email, even when asked, so "no attacks
  worked" meant nothing. It was replaced by a JSON reply the model could handle.
- "Nothing marks where one ends" became "it can carry labels, but nothing enforces" which part gives orders, because the prompt
  does contain labels.
- "Every email I'd asked for went through" became "all hundred and fifteen", because in 5 runs the model never wrote it.
