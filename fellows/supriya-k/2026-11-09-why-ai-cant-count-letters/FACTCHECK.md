# Sources & Fact-Check — why-ai-cant-count-letters

**Checked:** 2026-12-05. Every number and mechanism claim traces either to a primary source below
(the paper itself on arXiv or the ACL Anthology, the tool's own documentation, or the model file's own
metadata) or to the saved output of a script in `py/` that was actually run. Nothing is approximated.

## Sources

| # | Source | Read via | Used for |
|---|---|---|---|
| S1 | The local model file: ollama `llama3.2:latest`, blob `sha256-dde5aa3f…7ccdff` (2,019,377,376 bytes). Metadata: `general.name` "Llama 3.2 3B Instruct", `tokenizer.ggml.model` "gpt2" (byte-level BPE), `tokenizer.ggml.pre` "llama-bpe", 128,256 tokens, 280,147 merge rules | Read with the `gguf` package (0.19.0); tokenizer loaded from the same file by `transformers` (`gguf_file=`) | B03–B05, B08, B11: every token and number |
| S2 | Sennrich, Haddow, Birch. "Neural Machine Translation of Rare Words with Subword Units." arXiv [1508.07909](https://arxiv.org/abs/1508.07909), v1 31 Aug 2015; ACL 2016 | arXiv abstract (API) | B05: merging common pieces (byte pair encoding) |
| S3 | OpenAI, `tiktoken` README | [github.com/openai/tiktoken](https://github.com/openai/tiktoken) | B03, B05: what a token is; why chunks (background) |
| S4 | Meta, "Introducing Meta Llama 3" (blog) | [ai.meta.com](https://ai.meta.com/blog/meta-llama-3/) | B05: the 128K vocabulary, matching S1 |
| S5 | Meta, Llama 3.2 model card | [github.com/meta-llama/llama-models](https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/MODEL_CARD.md) | B01: "1B and 3B sizes"; 3B = 3.21B parameters (not spoken) |
| S6 | Kaushal, Mahowald. "What do tokens know about their characters and how do they know it?" NAACL 2022, pp. 2487–2507; arXiv [2206.02608](https://arxiv.org/abs/2206.02608) | [ACL Anthology 2022.naacl-main.179](https://aclanthology.org/2022.naacl-main.179/) + arXiv abstract | B06: letters learned indirectly |
| S7 | Shin, Kaneko. "Large Language Models Lack Understanding of Character Composition of Words." arXiv [2405.11357](https://arxiv.org/abs/2405.11357), v1 18 May 2024 | arXiv abstract | Background: the failure is widespread across models |
| S8 | Fu, Ferrando, Conde, Arriaga, Reviriego. "Why Do Large Language Models (LLMs) Struggle to Count Letters?" arXiv [2412.18626](https://arxiv.org/abs/2412.18626), v1 19 Dec 2024 | arXiv abstract | B10: recognize ≠ count; repeated letters |
| S9 | Vaswani et al. "Attention Is All You Need." arXiv [1706.03762](https://arxiv.org/abs/1706.03762), 2017 | ar5iv full text | B11: a model reads back what it has written |
| S10 | Wei et al. "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models." arXiv [2201.11903](https://arxiv.org/abs/2201.11903), v1 28 Jan 2022 | arXiv abstract | B11: writing out steps helps |

### What the sources say (verbatim)

- **S2.** "making the NMT model capable of open-vocabulary translation by encoding rare and unknown words as
  sequences of subword units" · "a segmentation based on the byte pair encoding compression algorithm".
- **S3.** "It's reversible and lossless, so you can convert tokens back into the original text" · "It
  compresses the text: the token sequence is shorter than the bytes corresponding to the original text" ·
  "On average, in practice, each token corresponds to about 4 bytes" · "It attempts to let the model see
  common subwords".
- **S4.** "Llama 3 uses a tokenizer with a vocabulary of 128K tokens that encodes language much more
  efficiently".
- **S6.** "Pre-trained language models (PLMs) that use subword tokenization schemes can succeed at a
  variety of language tasks that require character-level information, despite lacking explicit access to
  the character composition of tokens." · "We find that these models robustly encode character-level
  information and, in general, larger models perform better at the task." · "this knowledge is acquired
  through multiple phenomena, including a systematic relationship between particular characters and
  particular parts of speech, as well as natural variability in the tokenization of related strings."
- **S7.** "most of them fail to reliably carry out even the simple tasks that can be handled by humans with
  perfection".
- **S8.** "Several works have studied this problem and linked it to the tokenization used by LLMs, to the
  intrinsic limitations of the attention mechanism, or to the lack of character-level training data." ·
  "1) models are capable of recognizing the letters but not counting them" · "5) the strongest
  correlation occurs with the number of letters with counts larger than one, with most models being unable
  to correctly count words in which letters appear more than twice."
- **S9.** "At each step the model is auto-regressive [10], consuming the previously generated symbols as
  additional input when generating the next."
- **S10.** "We explore how generating a chain of thought -- a series of intermediate reasoning steps --
  significantly improves the ability of large language models to perform complex reasoning."

## Run provenance

| | |
|---|---|
| Model | llama3.2 (3B Instruct) in ollama 0.6.4, on this laptop. `temperature: 0`, `seed: 6`. `/api/generate` (ollama wraps the question in the model's chat template; checked on 2026-12-05 that the word's tokens are the same inside it: str · aw · berry quoted, one token 73700 unquoted) |
| Python | 3.13.1 (system). `llm.py`, `strawberry.py`, `count38.py`: standard library only. `tokens.py`, `letters.py`: transformers 4.48.3, tokenizers 0.21.0, plus `gguf` 0.19.0 (free, `pip install gguf`; installed in a scratch environment, not added to the toolkit) |
| Tokenizer check | `tokens.py` compares its count with ollama's own `prompt_eval_count` (raw mode, start marker included): "strawberry" 4 = 4; the full question 19 = 19 |
| Repeatability | All five scripts run twice on 2026-12-05; outputs byte-identical. To verify, run each `py/*.py` yourself (ollama running) and compare to `py/*.out` |
| Code width | On-screen code (`tokens.py` from `tok =` to `chunks()`; `count38.py` `spaced()` and `steps()`) is ≤ 35 characters per line, shown verbatim. The `__main__` blocks run wider and are not shown |
| Known quirk | `transformers` hangs on this machine unless TensorFlow is disabled; `tokens.py` sets `USE_TF=0` |

## Claims

| # | Beat | Claim (spoken or on screen) | Evidence | Status |
|---|---|---|---|---|
| 1 | B01 | Asked how many times r appears in strawberry, llama3.2 says 2 | `strawberry.out`: "Answer with just the number." → "2"; without it → "appears twice"; unquoted → "2" | ✓ |
| 2 | B01 | There are three | `strawberry.out`: Python `"strawberry".count("r")` → 3 | ✓ |
| 3 | B01 | It spells the word perfectly | `strawberry.out`: "S-T-R-A-W-B-E-R-R-Y" | ✓ |
| 4 | B01 | "running on my laptop" | ollama local; no network model | ✓ |
| 5 | B03 | A tokenizer cuts text into chunks (tokens) and swaps each for its number in a fixed list | S3; S1 (`tokens.out`: chunks with ids) | ✓ |
| 6 | B03 | Loads from the model's own file; counts match | S1; `tokens.out` count check 4 = 4, 19 = 19 | ✓ |
| 7 | B04 | In the question, strawberry = str · aw · berry → 496 · 675 · 15717 | `tokens.out` ("in the question" row) | ✓ |
| 8 | B04 | The model receives numbers, not letters | S1/S3: the model's input is the token ids | ✓ |
| 9 | B05 | The list was built by merging common neighboring pieces, so frequent words become single tokens | S2 (byte pair encoding); S1 (280,147 merge rules in the file; " strawberry" is one token) | ✓, Flag E |
| 10 | B05 | Text gets shorter | S3 "It compresses the text" | ✓ |
| 11 | B05 | 128,256 tokens (on screen) | S1 / `tokens.out`; S4 "128K" | ✓ |
| 12 | B05 | Without quote marks, strawberry is one token; still answers two | `tokens.out` (" strawberry" 73700 in the unquoted question); `strawberry.out` → "2" | ✓ |
| 13 | B06 | Studies find models learn which letters a token contains indirectly | S6 | ✓, Flag F |
| 14 | B07–B08 | 38 words, three ways, each word's most repeated letter; same model and settings | `count38.py` | ✓, Flags A–C |
| 15 | B08 | With spaces, every letter is its own token | `tokens.out`: `s t r a w b e r r y` → 10 one-letter tokens | ✓ |
| 16 | B09 | Plain 14/38; said "2" for 30; 13 of its 14 hits were "2" | `count38.out` (13/14 tallied from its rows) | ✓ |
| 17 | B09 | Letter 3+ times: 1 of 18 | `count38.out` | ✓ |
| 18 | B09 | Spaced 5/38; letter by letter 31/38 | `count38.out` | ✓ |
| 19 | B10 | With spaces, strawberry became four | `count38.out` (strawberry spaced=4) | ✓ |
| 20 | B10 | A study of many models: they recognize letters but can't count them, especially letters appearing more than twice | S8 | ✓, Flag G |
| 21 | B11 | A model rereads everything it has written | S9 | ✓ |
| 22 | B11 | Each R it writes is its own token; then it counts three | `letters.out` (" R" = 432 ×3; "Total: 3") | ✓ |
| 23 | B11 | Writing out steps first helps (on-screen chip) | S10 | ✓, Flag H |
| 24 | B11 | Still 7 of 38 wrong | `count38.out` (38 − 31) | ✓ |
| 25 | B12 | Python says three, every time | `strawberry.out`; `str.count` is exact | ✓ |
| 26 | B12 | "often miscounts" | `count38.out`: 24/38 wrong (plain) | ✓ |

## Flags for your decision (in PEDAGOGY.md)

- **Flag A: the word list (B07–B09).** I chose the 38 common words myself before running the test, picking
  ones with repeated letters, and the test letter is each word's most repeated letter. Repeats are the
  hard case (S8), so the test leans toward failures. **Suggest** an on-screen line "38 common words with
  repeated letters (hard case)". The full list is in `count38.py`.
- **Flag B: "Answer with just the number" (B09).** The plain and spaced versions ask for a bare number, so
  the model can't work it out in writing; that's the point of the comparison with letter-by-letter. The
  free-form question also fails on strawberry ("appears twice", `strawberry.out`). No change.
- **Flag C: scoring rule.** Plain and spaced: the first number in the answer; letter-by-letter: the last
  number on the last line (its "Total:"). Stated in `count38.py`. No change.
- **Flag D: one small model.** llama3.2 is a 3B model; S6 finds larger models encode letters better. The
  numbers are "this model, these runs", which the narration says ("I asked llama three point two"). The
  general claims (B06, B10) rest on S6 and S8, which test many models. No change.
- **Flag E: the merge illustration (B05).** The on-screen merge steps (s·t → st …) illustrate the method;
  they aren't this tokenizer's actual merge order. **Suggest** the label "illustration" on screen.
- **Flag F: "studies find" (B06).** S6 probes models like GPT-J and BERT, not llama3.2, and explains the
  "patterns" as part-of-speech links and variable tokenization. "Indirectly, from patterns in their training
  text" is a plain summary of that. No change.
- **Flag G: "can't count them" (B10).** S8's words are "capable of recognizing the letters but not counting
  them", across the models it tested. The on-screen chip quotes it verbatim. No change.
- **Flag H: Wei et al. (B11).** Wei et al. showed worked examples in the prompt to large models; my prompt
  instead tells the model the steps to take. The chip says "writing steps out first", the shared idea, not
  their exact method. No change.
- **Flag K: license.** llama3.2 is under the Llama 3.2 Community License (`ollama show llama3.2 --license`).
  The reel shows its outputs in a non-monetized educational video, as in the last two reels. No change.
