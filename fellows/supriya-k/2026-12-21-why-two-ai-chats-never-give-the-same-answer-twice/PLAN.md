# PLAN: why-two-ai-chats-never-give-the-same-answer-twice (cli-explainer)

**Status: APPROVED 2027-01-01** (decisions 1–5 as suggested). NARRATION-SCRIPT + FACTCHECK + PEDAGOGY written; GATE P PASS 2027-01-01.
Voice `af_bella` (Bella), persona none, narrator identity "Supriya", same as the last reels. Title "Why Two AI Chats
Never Give the Same Answer Twice". Same depth standard: no unexplained jargon, no dumbed-down ideas.
Finals: `2026-12-21-why-two-ai-chats-never-give-the-same-answer-twice.mp4` (16:9) and
`2026-12-21-why-two-ai-chats-never-give-the-same-answer-twice-vertical.mp4` (9:16). Both genuine 4K; the 9:16 is full-length.

## What's feasible locally (investigated 2027-01-01)

| Item | Status |
|---|---|
| Ollama **0.40.25** (upgraded since the last reel's 0.6.4), `llama3.2:latest` (3.2B, Q4_K_M) | local. `ollama show` sets **no** temperature/top_k/top_p, so Ollama's own defaults apply |
| Real next-word odds | Ollama's `/api/chat` now accepts `logprobs: true, top_logprobs: N` and returns every generated token with its top-N candidates and log-probabilities |
| Python | stdlib only (`json`, `urllib`, `math`, `collections`). No venv, no packages, no keys |

**Verified: the reported odds are the model's raw distribution, before temperature.** The same request at
temperature 0, 0.5, 0.8, 1.0 and 1.5 reported identical odds (No 82.6% / Yes 17.4%). Ollama's docs don't say this
(flag C), so the claim rests on this test.

## The real demo (`py/`)

Three questions, each asked **10 times at temperature 0** and **10 times at Ollama's default** (temperature 0.8,
top_k 40, top_p 0.9, a fresh random seed per request). Temperature-0 files were run twice and came out
**byte-identical**. Default-setting files are by design different on every rerun; the recorded run is the receipt.

| Question | Temperature 0 (10 runs) | Default (10 runs) | What the odds show (`peek.py`) |
|---|---|---|---|
| "Write one sentence about the ocean." (open-ended) | **1 distinct answer** | **10 of 10 different** (a scratch run gave 9 of 10) | Word 3 is a near coin-flip: **" is" 48.7%** vs **"," 45.8%**. The runs split into exactly those two families: 4× "The ocean is a vast…", 6× "The ocean, covering…". Later close calls too: " mysterious" 69.9%, " body" 54.7% / " entity" 19.4% / " ecosystem" 13.9% |
| "What is the capital of Australia?" (one right answer) | 1 distinct | **1 distinct, even at the default** | **" Canberra" 100.0%**, and no word below 96%. There's nothing to sample *between* |
| "Is a hot dog a sandwich? Answer yes or no, then give one reason." (a judgment) | 1 distinct, always "No" | 10 of 10 different wordings, all "No" in this run | The very first word: **"No" 82.4% / "Yes" 17.6%** |

**Does the conclusion itself flip?** (`count.py`, first word only, 100 runs each): temperature 0 → **No 100/100**.
Default → **No 93 / Yes 7**. A scratch run gave 88/12. Theory predicts ~13% Yes at temperature 0.8 (17.6% sharpened
by dividing by 0.8, as in S2/S3). So yes, the actual answer flips, roughly **one time in ten**. The wording flips
almost every time.

**Question 4 (which question makes the clearest demo), answered by the data:** the open-ended sentence shows the
mechanism best: a visible fork at word 3, and all 10 runs differ. The factual question is the essential *contrast*:
same settings, zero variation, because the model's odds were ~100% at every word. The hot dog shows the stakes: the
*conclusion* can flip, not just the phrasing.

Scripts (each ≤ ~20 lines, all ACTUAL-CODE-law ready): `llm.py` (one request), `runs.py` (10 runs at t0 or default),
`peek.py` (top-3 odds at every word, flags < 70% as "close call"), `count.py` (100-run tally). Outputs:
`{ocean,canberra,hotdog}_{t0,default}.out`, `peek_*.out`, `count.out`. Every number on screen will be parsed from
these files with asserts, as in the last reel.

## Sources (read at source, 2027-01-01)

| | Source | Verified wording (short quotes) | Used for |
|---|---|---|---|
| S1 | Ollama docs: docs.ollama.com/modelfile ("Valid Parameters and Values"), docs.ollama.com/api/chat | temperature: "Increasing the temperature will make the model answer more creatively. (Default: 0.8)"; top_k "(Default: 40)"; top_p "(Default: 0.9)"; seed: "Setting this to a specific number will make the model generate the same text for the same prompt."; top_logprobs: "Number of most likely tokens to return at each token position" | the default settings; what our logprobs fields are |
| S2 | Jurafsky & Martin, *Speech and Language Processing* 3rd ed. draft, ch. 7 "Transformers and Pretraining", §7.6 Decoding (draft of Aug 19, 2026) | greedy decoding = "always generate the most likely token"; it "is deterministic; if the context is identical, and the probabilistic model is the same, greedy decoding will always result in generating exactly the same string"; temperature means "dividing the logit by a temperature parameter τ before passing it through the softmax"; "as τ approaches 0 … the probability of the most likely word approaches 1, resulting in greedy decoding"; τ > 1 flattens | the core mechanism; temperature 0 = always take the top word |
| S3 | Holtzman, Buys, Du, Forbes, Choi, *The Curious Case of Neural Text Degeneration*, ICLR 2020 (arXiv 1904.09751) | temperature softmax exp(u/t)/Σexp(u/t); "Setting t∈[0,1) skews the distribution towards high probability events", at "the cost of decreasing diversity"; maximization decoding leads to "degeneration"; top-p = "the smallest set" of words whose odds sum to ≥ p | why chatbots *deliberately* sample rather than always take the top word; top-p |
| S4 | Horace He / Thinking Machines Lab, *Defeating Nondeterminism in LLM Inference* (Sep 10, 2025) | "asking ChatGPT the same question multiple times provides different results"; "even when we adjust the temperature down to 0 … LLM APIs are still not deterministic in practice"; cause: the forward pass "lacks 'batch invariance'" (results depend on how many other requests share the server) | the honest caveat: temperature 0 is deterministic *on my laptop*; big hosted services can still drift |

I won't claim what temperature ChatGPT or any other product uses: none of the sources state it.

## Beat outline (target ≈450–470 words → 16:9 ≈165–172s, so the 9:16 is full-length)

| Beat | Type | Content |
|---|---|---|
| B00 INTRO | composer | "Hi, I am Supriya and this video is about why asking an AI the same question twice gets you two different answers." |
| B01 PROBLEM | Manim | Two chat bubbles, same question, different answers. Is it broken? Is it guessing? The claim to test: it's a **dice roll, on purpose**, and we can see the dice. |
| B02 CLI | composer | `claude "ask my local llama3.2 to write one sentence about the ocean, ten times, with default settings"` |
| B03 CODE | code | `runs.py` + `llm.py`: the same request in a loop, no settings touched |
| B04 OUTPUT | Manim | The 10 real sentences stack up; the diverging words highlight. **10 of 10 different.** |
| B05 CLI (check) | composer | `claude "show me the model's top three choices, with their odds, at every word it wrote"` |
| B06 CODE | code | `peek.py`: `logprobs` / `top_logprobs`; `exp()` turns a log-probability back into a percentage |
| B07 OUTPUT | Manim | The real fork: "The ocean ___" → **is 48.7% / , 45.8% / covers 4.4%**. A model doesn't store one answer; at every word it produces a *menu of odds*, and the app **picks from the menu at random, weighted by the odds** (S2). One different pick at word 3 and the whole sentence takes another road: our 4 "is" runs vs 6 "comma" runs. |
| B08 TEMPERATURE | Manim | The real hot-dog menu (No 82.4 / Yes 17.6) reshaped live by the temperature dial: low → the favourite takes over; 0 → always the top word (S2); high → flatter, more surprises. Bars are **computed from the real odds** with S2/S3's formula and labelled as such. Ollama's default is 0.8 (S1). |
| B09 CLI (revision) | composer | `claude "now set the temperature to zero and run all ten again"` |
| B10 CODE | code | The one-line diff in `runs.py`: `options = {"temperature": 0}` |
| B11 OUTPUT | Manim | 10 identical sentences, stamped **1 distinct answer of 10**; reran → byte-identical. |
| B12 WHICH QUESTIONS WOBBLE | Manim | Side by side at the *default* setting: **Canberra 100.0% → same answer 10/10, even with the dice rolling**; hot dog **82/18 → "Yes" 7 times in 100**. The dice only matter where the model was genuinely unsure, and that's not always just wording. One honest line: big hosted chatbots can drift even at zero, for server reasons (S4). |
| B13 SUMMARY | Manim | Odds at every word → a weighted dice roll → temperature sets how loaded the dice are. Different answers aren't a glitch; they're a window into how unsure the model was. |
| B14 NEXT STEPS | composer | `claude "ask my local model a question I care about twenty times and show me every word where its top choice was under 70%"`: read aloud and discussed (HANDOFF LAW). The close calls are where to double-check. |
| B15 OUTRO | outro | "Why two AI chats never give the same answer twice. I am Supriya." |

Revision law: cycle 1 = default settings (varies), cycle 2 = the check (peek at the odds), cycle 3 = the revision
(temperature 0 → identical). The 9:16 is full-length, as in every prior reel. Handle "Supriya" on every beat (composer
folderLabel, code-beat chip, Manim corner, outro, endcard).

16 beats at ~470 words is tighter per beat than the last reel (13 beats). If the audio runs past ~172s I'll cut B01
and B13 words first, not the demo beats.

## Decisions for you

1. **Questions.** Ocean sentence as the main demo (it has the clearest fork), Canberra as the contrast, and the hot
   dog for "even the conclusion can flip". **Approve?**
2. **Three cycles** (default → peek at the odds → temperature 0). The peek is the "why", and it needs its own code
   beat under the ACTUAL-CODE law. The alternative is two cycles, with the peek shown only as a Manim beat and no code
   (saves ~40 words). **Three OK?**
3. **The temperature dial (B08)** shows bars *computed* from the real hot-dog odds (not a second model run),
   labelled "computed from the real odds". The real-run backing is count.py (100/100 No at 0; 93/7 at default).
   **OK?**
4. **The "hosted chatbots can still drift at zero" caveat (S4)** as one line in B12. It's true and it pre-empts
   "but I set temperature 0 in ChatGPT and it still changed". **Keep?**
5. **Intro wording.** "Hi, I am Supriya and this video is about why asking an AI the same question twice gets you
   two different answers." **OK?**

## Flags for FACTCHECK (to resolve at GATE P)

- A. Default-setting runs are unseeded by design, so they change on every rerun. The narration quotes only the
  recorded `.out` files ("in my ten runs"), never a claim that it's *always* 10/10. The conclusion-flip rate varied
  between batches (7/100 and 12/100), so it's narrated as "about one time in ten".
- B. Tiny drift in the raw odds between requests: the hot-dog "No" read **82.4%** in one request and **82.6%** in
  another, yet the temperature-0 *text* was identical in 100/100 + 30/30 runs. The on-screen figure comes from
  `peek_hotdog.out` only, and this is consistent with S4 (numbers can jitter; the top pick didn't).
- C. "The odds reported are before temperature" rests on our own test (identical odds at 5 temperatures). Ollama's
  docs don't state it.
- D. "Word" vs "token": the odds are per *token*; most here are whole words (" ocean", " Canberra"). I'll say "word"
  and add one clause ("strictly, word pieces: see the tokenization reel"), because "Merriam" really is split into
  " Mer" + "ri" + "am".
- E. The hot-dog *reason* the model gives (a Merriam-Webster definition) is not fact-checked and won't be shown or
  endorsed. Only the Yes/No first word appears on screen.
- F. Temperature 0 in Ollama = always the top word (greedy). This is supported by S2's τ → 0 limit, S4's footnote and
  our 100/100 runs, not by Ollama's prose docs.
- G. Top-k/top-p (S1, S3) are mentioned at most in passing ("and a couple of other dials trim the long tail"), so
  they don't eat the word budget.
- H. Bitrate: flat frames have given ~1.2–1.9 Mbps in prior reels. If it comes out low, I'll flag it for your
  decision, not pad.

## Gates

1. PLAN approval ✓ 2027-01-01
2. NARRATION-SCRIPT + FACTCHECK + PEDAGOGY ✓ written 2027-01-01 → GATE P ✓ 2027-01-01
3. Audio (Kokoro, af_bella) → beat_sheet → scenes → test renders checked by frame ✓ 2027-01-02 (audio 170.31s, 16 beats)
4. 16:9 + 9:16 masters → ffprobe bitrate + frame QC ✓ 2027-01-02 (16:9 3840×2160 170.31s 1.98 Mbps; 9:16 2160×3840 174.81s 2.01 Mbps, full-length; Gate V 0/0 on both clean masters) → bitrate 1.98/2.01 Mbps ACCEPTED as-is by Supriya 2027-01-02 ✓ → listen OK 2027-01-02 ✓ (Supriya, Llama, Canberra, zero point eight, forty-six) → push ✓ 2027-01-02 (branch why-two-ai-chats-never-give-the-same-answer-twice, 9f981ca0)
