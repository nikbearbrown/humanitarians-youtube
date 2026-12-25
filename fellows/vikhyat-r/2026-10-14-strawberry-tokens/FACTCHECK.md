# FACTCHECK.md — hai-strawberry-tokens

Every claim that reaches the screen or the narration. Verified 2026-10-13.

Verdicts: **MEASURED** — produced by running OpenAI's own tokenizers (`tiktoken` 0.14.0) on
this machine; the command is below and anyone can repeat it · **SUPPORTED (primary)** ·
**SUPPORTED (secondary)** · **AUTHOR'S FRAMING / REASONING**.

```python
import tiktoken
e = tiktoken.get_encoding("o200k_base")          # GPT-4o
[(e.decode([i]), i) for i in e.encode("How many r's are in strawberry?")]
```

`tiktoken.encoding_for_model("gpt-4o")` → `o200k_base`; `"gpt-4"` and `"gpt-3.5-turbo"` →
`cl100k_base` (measured). Vocabulary sizes: o200k_base 200,019; cl100k_base 100,277 (measured).

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | For a while, a famous answer to "how many R's in strawberry" was two | SUPPORTED (secondary) | A viral 2024 post showed ChatGPT answering "There are two 'R's' in the word 'strawberry'", reproduced with GPT-4o on [the legoktm blog, 10 Aug 2024](https://blog.legoktm.com/2024/08/10/how-many-rs-are-in-the-word-strawberry.html). Widely discussed since; the reel says "a famous answer", not that every model said it |
| B00 | The counting isn't really the problem; it's what the model sees | AUTHOR'S FRAMING | Set up by B01–B03. B06 notes the limit of this explanation |
| B01 | A tokenizer cuts text into tokens and swaps each for a number | SUPPORTED (primary) | How `tiktoken` works: `encode` returns integer IDs |
| B01 | "Models read tokens, not letters." → Models · read · tokens · , · not · letters · . = 15999 · 1729 · 20290 · 11 · 625 · 18151 · 13 | MEASURED | o200k_base |
| B02 | The question is 31 characters long | MEASURED | `len("How many r's are in strawberry?")` = 31 |
| B02 | One of OpenAI's tokenizers turns it into 8 tokens: How · many · r · 's · are · in · strawberry · ? | MEASURED | o200k_base (GPT-4o); cl100k_base also gives 8 |
| B03 | " strawberry", with its space, is a single token | MEASURED | o200k_base ID 101830; cl100k_base ID 73700 |
| B03 | To the model it's one number, with no letters inside | SUPPORTED (primary) | The model's input is the ID sequence |
| B04 | The pieces are learned from text; common words get their own token, rarer ones are built from fragments | SUPPORTED (primary) | Byte pair encoding: [Sennrich et al., 2016 (arXiv 1508.07909)](https://arxiv.org/abs/1508.07909), "encoding rare and unknown words as sequences of subword units". OpenAI's tokenizers are byte-level BPE |
| B04 | " the" → one token (290); "tokenization" → token · ization (10346 · 2860) | MEASURED | o200k_base |
| B05 | Without a space, "strawberry" becomes three pieces: st · raw · berry | MEASURED | o200k_base (302 · 1618 · 19772) |
| B05 | An older tokenizer cuts it differently: str · aw · berry | MEASURED | cl100k_base (496 · 675 · 15717), used by GPT-4 and GPT-3.5-Turbo |
| B05 | Neither splits it into letters | MEASURED | Both above |
| B06 | To count the R's the model has to rely on what it learned about how each piece is spelled, and that can be shaky | AUTHOR'S REASONING | Follows from B03–B05: letters are not in the input. Not the whole story: models can often spell a word and still miscount, so the counting step can fail on its own too. The reel says "can be shaky", not "always wrong" |
| B07 | Spelled with spaces, every letter is its own token: 10 tokens, three are r | MEASURED | o200k_base on "s t r a w b e r r y": s · t · r · a · w · b · e · r · r · y; ID 428 (" r") three times |
| B08 | A long number is cut into chunks of up to three digits, from the left | MEASURED | "12345678" → 123 · 456 · 78 in both o200k_base and cl100k_base. Singh & Strouse confirm GPT-3.5/GPT-4 use "separate tokens for each 1-, 2-, and 3-digit numbers" |
| B08 | With commas: 12 · , · 345 · , · 678 | MEASURED | Both tokenizers |
| B08 | In one study, adding commas so the chunks lined up made GPT-3.5 and GPT-4 much better at arithmetic | SUPPORTED (primary) | [Singh & Strouse, 2024 (arXiv 2402.14903)](https://arxiv.org/abs/2402.14903): "right-to-left tokenization (enforced by comma separating numbers at inference time) leads to largely improved performance" |
| B09 | The same question: 8 tokens in English, 28 in Hindi, 53 in Telugu with the older tokenizer | MEASURED | cl100k_base. Sentences: "How many letters are in this word?" · "इस शब्द में कितने अक्षर हैं?" · "ఈ పదంలో ఎన్ని అక్షరాలు ఉన్నాయి?" (my translations; a native check is welcome) |
| B09 | The newer tokenizer, with twice the vocabulary, needs 8, 9 and 11 | MEASURED | o200k_base; vocabulary 100,277 → 200,019 |
| B09 | More tokens means higher cost and less room; up to 15× between languages | SUPPORTED (primary) | [Petrov et al., NeurIPS 2023 (arXiv 2305.15425)](https://arxiv.org/abs/2305.15425): differences "up to 15 times in some cases", affecting cost, latency and how much fits as context |
| B10 | When an AI fumbles a spelling or letter count, it may never have seen the letters | SUPPORTED (inference) | B03 |
| B10 | Asking it to spell the word out first gives it something to work with | SUPPORTED (inference) | B07; shown as "a workaround, not a guarantee" |

## Cut, and why

- **Which current models still fail.** One 2026 blog claims some do and some don't; it is a single
  unreviewed source, so the reel makes no claim about today's models.
- **"1 token ≈ 4 characters."** OpenAI's help page returns 403 to automated fetches, and the reel
  doesn't need it.
- **o1 "solved" strawberry.** Reported in coverage, but it is beside the point of the reel.
