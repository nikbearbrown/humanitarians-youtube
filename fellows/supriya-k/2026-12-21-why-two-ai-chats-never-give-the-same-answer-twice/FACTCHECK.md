# Sources & Fact-Check: why-two-ai-chats-never-give-the-same-answer-twice

**Checked:** 2027-01-01. Every number and mechanism claim traces either to a primary source below (a standard
textbook on how language models pick words, the research paper that measured the trade-off, the documentation of the
tool used, a published investigation of temperature-0 drift) or to the saved output of a script in `py/` that was
actually run. Nothing is approximated beyond the rounding stated in the narration (whole percentages aloud, one
decimal on screen).

## Sources

| # | Source | Read via | Used for |
|---|---|---|---|
| S1 | Ollama docs: docs.ollama.com/modelfile ("Valid Parameters and Values"); docs.ollama.com/api/chat and /api/generate (request and response schema) | the pages | B08: the default temperature 0.8 (and top-k 40 / top-p 0.9 on the chip); B06: what the `logprobs` / `top_logprobs` fields are |
| S2 | Jurafsky & Martin, *Speech and Language Processing*, 3rd ed. draft, ch. 7 "Transformers and Pretraining", §7.6 "Decoding" (draft of August 19, 2026; web.stanford.edu/~jurafsky/slp3/) | the chapter PDF, text extracted locally and §7.6.1–7.6.3 read verbatim | B07: odds at every word, a random pick weighted by the odds; B08: temperature, what low/high/zero do; B11: zero → the same text |
| S3 | Holtzman, Buys, Du, Forbes, Choi, "The Curious Case of Neural Text Degeneration", ICLR 2020 (arXiv 1904.09751, v2 14 Feb 2020) | arXiv abstract + HTML v2 (§3 read verbatim) + the PDF's first page (venue line) | B08: the temperature formula and its effect; why apps pick at random instead of always taking the top word |
| S4 | Horace He and Thinking Machines Lab, "Defeating Nondeterminism in LLM Inference", *Connectionism*, Sep 10, 2025 (thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) | the page | B01: the same question to a hosted chatbot gives different results; B12: the caveat that temperature 0 can still vary on hosted services, and why |
| S5 | `ollama show llama3.2` (local, Ollama 0.40.25) | the local CLI | B02: a small model (3.2B parameters); it sets no temperature of its own, so Ollama's default (S1) applies |

### What the sources say (verbatim)

- **S1.** temperature: "The temperature of the model. Increasing the temperature will make the model answer more
  creatively. (Default: 0.8)" · top_k: "Reduces the probability of generating nonsense." "(Default: 40)" · top_p: "Works
  together with top-k." "(Default: 0.9)" · seed: "Setting this to a specific number will make the model generate the
  same text for the same prompt." · API schema: temperature "Controls randomness in generation (higher = more
  random)"; top_logprobs "Number of most likely tokens to return at each token position when logprobs are enabled";
  logprob "The log probability of this token".
- **S2.** "The simplest way to generate tokens is to always generate the most likely token given the context, which is
  called greedy decoding." · "greedy decoding is so predictable that it is deterministic; if the context is identical,
  and the probabilistic model is the same, greedy decoding will always result in generating exactly the same string." ·
  "In practice, however, we don't use greedy decoding with large language models." · "The idea of temperature sampling
  is to reshape the probability distribution to increase the probability of the high probability tokens and decrease
  the probability of the low probability tokens." · "We implement this intuition by simply dividing the logit by a
  temperature parameter τ before passing it through the softmax." · "as τ approaches 0, dividing by τ means the
  probability of the most likely word approaches 1, resulting in greedy decoding." · "high-temperature sampling, in
  which case we use τ > 1" (to "flatten the word probability distribution").
- **S3.** The softmax "is re-estimated as" exp(u/t) / Σ exp(u/t) (Eq. 4) · "Setting t∈[0,1) skews the distribution
  towards high probability events" · "it comes at the cost of decreasing diversity" · "maximization-based decoding
  methods such as beam search lead to degeneration" · top-p: "the smallest set" of words whose odds add up to at least
  p · title page: "Published as a conference paper at ICLR 2020".
- **S4.** "asking ChatGPT the same question multiple times provides different results" (which "by itself is not
  surprising") · "even when we adjust the temperature down to 0 … LLM APIs are still not deterministic in practice" ·
  footnote: at temperature 0 "the LLM always chooses the highest probability token, which is called greedy sampling" ·
  the cause: the forward pass "lacks 'batch invariance'", so a request's numbers depend on how many other requests
  are processed alongside it (server load).
- **S5.** `ollama show llama3.2`: "architecture llama · parameters 3.2B · quantization Q4_K_M · Capabilities:
  completion, tools"; the Parameters block lists only `stop` tokens (no temperature, top_k or top_p).

## Run provenance

| | |
|---|---|
| Software | Ollama 0.40.25 (local server, `localhost:11434/api/chat`); Python 3.13.1, standard library only (`json`, `urllib`, `math`, `collections`, `sys`). No packages, no keys, nothing paid |
| Model | `llama3.2:latest` (id a80c4f17acd5), 3.2B parameters, Q4_K_M; weights blob `sha256-dde5aa3fc5ffc171…` |
| Questions | ocean: "Write one sentence about the ocean." · Canberra: "What is the capital of Australia?" · hot dog: "Is a hot dog a sandwich? Answer yes or no, then give one reason." |
| Default runs | `runs.py` (`SETTINGS = {}` → Ollama's defaults: temperature 0.8, top_k 40, top_p 0.9, a fresh random seed per request). **Unseeded by design**, so every rerun differs: the recorded files are the receipts. → `ocean_default.out`, `canberra_default.out`, `hotdog_default.out` |
| Temperature-0 runs | `runs_t0.py`, identical to `runs.py` except line 5 `SETTINGS = {"temperature": 0}` (`diff` = that one line). → `*_t0.out`; each run twice, **byte-identical** (`cmp`) |
| The odds | `peek.py`: one request at temperature 0 with `top_logprobs=3`; `100*math.exp(logprob)` per candidate. → `peek_{ocean,canberra,hotdog}.out`; each run twice, byte-identical |
| Odds are before temperature | scratch test: the same request at temperature 0, 0.5, 0.8, 1.0 and 1.5 reported identical odds (No 82.6 / Yes 17.4). S1 doesn't say which; this test is the evidence (flag C) |
| Temperature bars | `reshape.py`: the real first-word odds of the hot-dog answer (top 20 candidates), reshaped as p^(1/T), renormalised: the same thing as S2/S3's "divide the logit by T" (logit ∝ log p). → `reshape.out` |
| Tally | `count.py`: hot-dog question, first word only (`num_predict` 2), 300 runs at temperature 0, then 300 at default. → `count.out` |
| Code on screen | B03: `py/runs.py` lines 5–17; B06: `py/peek.py` lines 6–16; B10: `py/runs_t0.py` lines 5–14 with the old line 5 shown struck through. Verbatim; lines ≤ 39 characters |
| Repeatability | all scripts finalized (short-line format) *before* the recorded runs; the draft outputs from the plan stage are kept out of `py/` (their numbers differ slightly from the final ones; see flag A) |

## Claims

| # | Beat | Claim (spoken or on screen) | Evidence | Status |
|---|---|---|---|---|
| 1 | B01 | Ask a chatbot the same thing twice, word for word, and you get a different answer | S4 ("asking ChatGPT the same question multiple times provides different results"); `ocean_default.out` | ✓ |
| 2 | B01 | It isn't broken or making things up; it's rolling dice, on purpose | S2 (random sampling is how models are used: "we don't use greedy decoding" in practice); S3 (why: maximization "lead[s] to degeneration") | ✓, Flag E |
| 3 | B02 | A small model called Llama, running on my laptop | S5 (3.2B, local Ollama) | ✓ |
| 4 | B03 | The code: the same question, ten times, no settings changed; then count the different answers | `runs.py` lines 5–17 (`SETTINGS = {}`, `len(set(answers))`) | ✓ |
| 5 | B04 | Ten runs, ten different sentences | `ocean_default.out`: "distinct answers: 10 of 10" | ✓ (the recorded run; flag A) |
| 6 | B04 | Most start "The ocean is"; a few start "The ocean, covering" | `ocean_default.out`: runs 3, 5–10 "The ocean is…" (7); runs 1, 2, 4 "The ocean, covering…" (3) | ✓ |
| 7 | B06 | The model can report its odds for every option, in a mathematical shorthand; one line turns them into percentages | S1 (`logprobs`, "The log probability of this token"); `peek.py` line 14 (`100*math.exp(…)`) | ✓ |
| 8 | B07 | Third word: "is" 49%, comma 46% (on screen 48.9 / 45.6 / "covers" 4.4) | `peek_ocean.out` row 3 | ✓ |
| 9 | B07 | A model doesn't look up a finished answer; at every word it works out options with odds, and one is picked at random, weighted by those odds | S2 §7.6 (a probability over the vocabulary at each step; random sampling); S3; `peek_ocean.out` (odds at every word) | ✓ |
| 10 | B07 | Strictly, word pieces | S1 ("tokens"); `peek_hotdog.out` splits "Merriam" into " Mer" + "ri" + "am"; the tokenization reel | ✓ |
| 11 | B07 | One different pick there, and the sentence takes another road: 7 runs "is", 3 comma | `ocean_default.out` (claim 6); the comma runs continue differently ("covering over 70% … is a vast…") | ✓ |
| 12 | B08 | The pick is controlled by a setting called temperature | S1, S2, S3 | ✓ |
| 13 | B08 | Hot dog, first word: No 83%, Yes 17% (on screen 82.6 / 17.4) | `reshape.out` "raw"; `peek_hotdog.out` row 1 (same values) | ✓, Flag B |
| 14 | B08 | Turn it down and the favorite takes over | S2 ("increase the probability of the high probability tokens"); S3 ("skews the distribution towards high probability events"); `reshape.out` T 0.5 → 95.7 / 4.3 | ✓ |
| 15 | B08 | At zero, it always wins | S2 (τ → 0 "resulting in greedy decoding"); S4 footnote; `count.out` No 300/300; `*_t0.out` | ✓, Flag F |
| 16 | B08 | Turn it up and the odds flatten | S2 (τ > 1 to "flatten"); `reshape.out` T 2.0 → 66.2 / 30.4 | ✓ |
| 17 | B08 | The default here is 0.8 | S1 ("(Default: 0.8)"); S5 (the model sets no temperature of its own) | ✓ |
| 18 | B08 (screen) | The bars are computed from the real odds | `reshape.py` / `reshape.out`; S2/S3 formula | ✓ (labelled on screen, as approved) |
| 19 | B08 (screen) | The app also trims very unlikely words (top-k 40, top-p 0.9) | S1 defaults; S3 (top-p definition) | ✓, Flag G |
| 20 | B10 | One line changes: the defaults become temperature zero; nothing else | `diff runs.py runs_t0.py` = line 5 only | ✓ |
| 21 | B11 | Ten runs, one answer | `ocean_t0.out`: "distinct answers: 1 of 10" | ✓ |
| 22 | B11 | Ran again: identical, down to the last character | `cmp` of two full runs of `runs_t0.py` (all three questions) | ✓ |
| 23 | B12 | Canberra, at a hundred percent | `peek_canberra.out` row 6: " Canberra" 100.0%, " Sydney" 0.0% | ✓, Flag H |
| 24 | B12 | Ten identical answers at the default setting, dice and all | `canberra_default.out`: "distinct answers: 1 of 10" | ✓, Flag H |
| 25 | B12 | Hot dog: in 300 runs it said yes 35 times | `count.out`: default {Yes 35, No 265}; temperature 0 {No 300} | ✓, Flag A |
| 26 | B12 | The dice only matter where the model is unsure, and then the answer itself can flip | claims 8, 13, 23–25; `hotdog_default.out` run 5 = "Yes." | ✓, Flag I |
| 27 | B12 | Big online chatbots can vary even at zero, because of how their servers juggle many requests | S4 (not deterministic in practice; batch invariance / server load) | ✓ |
| 28 | B13 | An answer is a weighted dice roll through the odds; temperature sets how loaded the dice are | S2, S3; claims 9, 14–16 | ✓ |
| 29 | B14 | The handoff prompt (20 runs, flag words under 70%) | a suggestion; `peek.py` already prints the odds that would do it | n/a |

## Flags

- **A. Default-setting numbers change from batch to batch.** That's the phenomenon itself. The narration quotes only
  the recorded final files ("ten runs, ten different sentences"; "yes thirty-five times" in 300). Earlier scratch
  batches during planning gave: ocean 9/10 and 10/10 distinct; hot-dog Yes 7/100, 12/100, 20/100 (pooled with the
  final 300: 74/600 = 12.3%). The temperature formula predicts **12.5%** at 0.8 (`reshape.out`). The final 35/300 =
  **11.7%** is in line. The plan quoted the 4/6 ocean split and 93/7 from scratch runs; the final receipts say 7/3
  and 265/35, and the script uses the final ones.
- **B. The raw odds jitter slightly between requests.** The hot-dog "No" read 82.4% in some plan-stage requests and
  82.6% in the final `peek_hotdog.out` and `reshape.out`. The ocean fork moved 48.7/45.8 → 48.9/45.6. The top choice
  never changed, and the temperature-0 *text* was identical in every rerun (and 300/300 in `count.out`). This is
  consistent with S4 (numbers can differ slightly with how requests are processed). On screen: the final files only;
  aloud: rounded whole percentages, which are the same either way.
- **C. "The odds are before temperature."** Not stated in S1. The evidence is our test: identical reported odds at five
  temperatures. It matters for B08: the bars show odds *reshaped* by temperature, computed from the raw odds, not
  reported by the model.
- **D. "Word" vs "token".** Spoken once as "Strictly, word pieces", with a chip pointing to the tokenization reel.
- **E. B01 "on purpose".** S2 and S3 explain why apps use random picks (always taking the top word is "generic and
  often quite repetitive", S2). No source says what temperature any particular product uses, so the script doesn't
  name one.
- **F. "At zero, it always takes the top choice" in Ollama.** Supported by S2's limit, S4's footnote, and our runs
  (300/300; byte-identical reruns). Ollama's prose docs don't say it in words.
- **G. Top-k / top-p.** On screen only, as a small chip. Not spoken (word budget; plan flag G).
- **H. Canberra "a hundred percent".** Rounded to one decimal (100.0%; " Sydney" 0.0%). One nuance: the *first* word
  is "The" at 96.0% vs "Can" 3.8%, so a default run could in principle start "Canberra is…" instead of "The capital
  of Australia is…": the same answer in different wording. It didn't happen in the recorded 10 runs. The narration
  only claims the recorded result ("ten identical answers").
- **I. B12–B13 "the dice only matter where the model is unsure" / "different answers show where it was unsure".**
  True for a local run, where the only randomness is the weighted pick. For hosted chatbots, S4's server-side drift is
  a second, unrelated cause of difference, and B12's caveat line says exactly that, right before the summary.
  **Suggest:** keep.
- **J. The hot-dog reason is not endorsed.** The model cites a Merriam-Webster definition, and we haven't checked it
  (and it's cited by both a "No" and the "Yes" run). On screen: only the first word, "No." / "Yes.".
- **K. Bitrate.** Flat frames gave ~1.2–1.9 Mbps in prior reels. If it comes out low, I'll flag it for your decision,
  not pad.
