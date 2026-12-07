# PLAN — why-ai-confidently-lies (cli-explainer)

**Status: APPROVED 2026-12-05** (decisions 1–3 as suggested; flags A–F approved).
Voice `af_bella` (Bella), persona none, narrator identity "Supriya". Title "Why AI Confidently Lies".
Same depth standard as `from-rules-to-rag` and `why-ai-cant-count-letters`.

## What the real demo found (tested first; all in `py/*.out`, each run twice, byte-identical)

Model: llama3.2 3B Instruct, ollama 0.6.4, local. Both questions are about the same famous 2017 paper.

1. **One true, one invented, same tone** (`ask.py`, temperature 0):
   - "What is the arXiv ID of 'Attention Is All You Need'?" → "…is arXiv:1706.03762." Correct (arXiv lookup).
   - "What is the DOI of 'Attention Is All You Need'?" → "…is: 10.18637/j.acl.2017.0015". **doi.org: no such DOI.**
     It never existed. Its first part, 10.18637, is a real publisher prefix (Foundation for Open Access
     Statistic, a statistics-journal publisher), so it's assembled from plausible pieces.
   - No hedging in either answer: same sentence shape, "…is …".
2. **What the model "knew" inside** (`probs.py`): the same model file, scored chunk by chunk with llama.cpp.
   - The framing ("The DOI … of the paper … by Vaswani et al. is") is 88–100% likely per chunk, in both answers.
   - arXiv ID chunks: 95–100% each, about **91%** for the whole ID.
   - DOI: six chunks between 44% and 78% (`186` 66%, `37` 55%, `.a` 44%, `cl` 73%, `001` 78%, `5` 57%; the rest
     92–100%), about **4.4%** for the whole DOI.
   - Right before the DOI, hedging ("is **not** …") was 30%, against 39% for going ahead. Whether it hedges is
     itself just one chunk choice.
3. **Ask ten times** (`draws.py`, temperature 0.8 = ollama's default, seeds 1–10; every ID looked up):
   - arXiv ID: 10 answers, **6 right**. The 4 wrong ones are real IDs of unrelated papers (smoothed
     analysis of semidefinite programs, flag manifolds, a Schrödinger equation, robust fitting).
   - DOI: 9 DOIs given (once it said it couldn't look it up), **9 different, 0 exist.**
   - Matches SelfCheckGPT (Manakul et al. 2023): for hallucinated facts, sampled answers "diverge and
     contradict one another".

## Sources (primary, read at source; verbatim quotes go in FACTCHECK.md)

| | Source | Used for |
|---|---|---|
| S1 | The model file (GGUF metadata: Llama 3.2 3B Instruct) + ollama's chat template | the demo |
| S2 | doi.org handle API, arXiv API, Crossref prefix record | every ID in the demo |
| S3 | OpenAI, GPT-4 Technical Report, arXiv 2303.08774: "pre-trained to predict the next token in a document"; "can also be confidently wrong"; "the pre-trained model is highly calibrated … after the post-training process, the calibration is reduced" | the mechanism; why tone ≠ confidence |
| S4 | Ji et al., "Survey of Hallucination in Natural Language Generation", ACM Computing Surveys, arXiv 2202.03629 | definition |
| S5 | Huang et al., "A Survey on Hallucination in LLMs", arXiv 2311.05232: "generating plausible yet nonfactual content" | definition |
| S6 | Kalai, Nachum, Vempala, Zhang (OpenAI), "Why Language Models Hallucinate", arXiv 2509.04664: training and evaluation "reward guessing over acknowledging uncertainty" | why it guesses instead of saying "I don't know" |
| S7 | Kalai & Vempala, "Calibrated Language Models Must Hallucinate", STOC 2024, arXiv 2311.14648 | background: rarely seen facts are hardest |
| S8 | Manakul et al., "SelfCheckGPT", EMNLP 2023, arXiv 2303.08896 | the ask-ten-times idea |
| S9 | Kadavath et al., "Language Models (Mostly) Know What They Know", arXiv 2207.05221 | the inside signal exists but isn't perfect |
| S10 | Walters & Wilder, Scientific Reports 13:14045 (2023), doi 10.1038/s41598-023-41032-5: 55% of GPT-3.5 and 18% of GPT-4 citations fabricated | it's not just this small model |

## Beats (15, about 430 words; target under ~175s so the 9:16 is full-length)

| Beat | Type | Content |
|---|---|---|
| B00 INTRO | composer | "Hi, I am Supriya and this video is about why AI states false things with total confidence, even things that never existed." |
| B01 PROBLEM | Manim | The two real exchanges side by side. arXiv ID → ✓ (arXiv lookup). DOI → 10.18637/j.acl.2017.0015 → doi.org: "no such DOI" ✗. Same sentence, same tone. |
| B02 CLI | composer | `claude "score each chunk of both answers with the model's own file: how likely was each one?"` |
| B03 CODE | code | `py/probs.py` excerpt (`score()`) |
| B04 OUTPUT | Manim | The two answers as chunk strips, each with its probability. Framing chunks near 100% in both; the ID chunks split: arXiv 95–100%, DOI 44–78%. Whole ID: 91% vs 4.4%. "The words look the same." |
| B05 MECHANISM | Manim | How a model writes: pick the next chunk from a ranked list, append it, repeat. No lookup step, no check step (S3: "pre-trained to predict the next token"). It learned what a DOI looks like, not this DOI: 10.18637 is a real prefix from a different publisher. |
| B06 THE FORK | Manim | The single point before the DOI: ":" 39% vs "not" 30%. Hedging or inventing came down to one chunk. |
| B07 CLI (change) | composer | `claude "ask both questions ten times with randomness on, and look up every ID it gives"` |
| B08 CODE | code | `py/draws.py` excerpt |
| B09 OUTPUT | Manim | arXiv: 6 of 10 right; the 4 wrong IDs are real papers about other things. DOI: 9 different DOIs, 0 exist. |
| B10 WHY IT SHOWS | Manim | When it knows, draws agree; when it's guessing, they scatter (S8). The uncertainty was inside all along, just never in the words. |
| B11 WHY IT GUESSES | Manim | Training and scoring reward a guess over "I don't know" (S6). OpenAI found post-training reduced how well GPT-4's confidence matched its accuracy (S3). Not just small models: 18% of GPT-4's citations were invented (S10). |
| B12 SUMMARY | Manim | A true answer and an invented one come from the same process; how sure it sounds isn't evidence. Check IDs, quotes and numbers at the source; ask twice; give it the source (RAG, link back to week 13). |
| B13 NEXT STEPS | composer | Your turn: `claude "ask a model for the DOIs of three papers I know, ask each twice, then look every one up at doi.org"` |
| B14 OUTRO | outro | "Why AI Confidently Lies. I am Supriya." |

## Decisions for you

1. **Precision on "nothing distinguishes them".** The brief says nothing in the mechanism distinguishes a true answer from a false one.
   The demo shows something subtler. There's **no checking step**, and **nothing in the words** differs. But inside, the
   probabilities did differ: about 91% for the true ID against 4% for the false one. That inside signal is real but not
   reliable: the arXiv ID still came out wrong 4 times in 10. **Suggest** the narration says: "Nothing in the process
   checks facts, and nothing in the words shows the difference; the only trace is in odds the model never shows
   you." It's more precise than the brief, and it's what our own numbers show.
2. **"Lies" in the title.** A model has no intent to deceive. **Suggest** keeping the title, with one line in B05 or
   B12: "It isn't lying on purpose; it has no step that checks." (Same pattern as last reel's "often miscounts".)
3. **Demo choice.** DOI vs arXiv ID on one famous paper: verifiable by registry, never stale (2017), and the DOI
   provably never existed. **Approve**, or ask me to add a second example?

## Flags (for FACTCHECK.md / PEDAGOGY.md)

- **A, engines.** The chunk odds come from llama.cpp (llama-cpp-python 0.3.8) running the same model file. Its
  arithmetic differs slightly from ollama's: at one point it ranks "of" (63%) above the "for" (37%) that ollama
  wrote. The DOI and the ID odds are on ollama's exact answer. **Suggest** an on-screen note: "scored with llama.cpp,
  same model file".
- **B, which DOI is "real".** arXiv's own DOI (10.48550/arXiv.1706.03762) exists. Crossref also lists 2025 reposts
  under the same title by a third party. So the video never says "the right DOI is X". It says the model's DOIs
  **don't exist**, which is the provable claim.
- **C, one small model, one paper.** The numbers are "this model, these runs". The general claims rest on S3, S6,
  S8 and S10.
- **D, temperature.** The ten draws use 0.8, ollama's default, which is what a normal chat uses. The single answers use 0.
- **E, the wrong arXiv IDs.** In all four wrong draws, the model had dropped the "arXiv:" prefix. In all five draws that
  kept it, the ID was right. That's interesting, but n = 10, so it's **not** in the video.
- **F, license.** Llama 3.2 Community License, outputs shown in a non-monetized educational reel, as before.

## Hard requirements (unchanged)

1. 16:9 + 9:16, genuine 4K, `--vbitrate 40M`, ffprobe; flag low bitrate, don't pad.
2. 9:16 fills every beat type; 16:9 under ~175s so the 9:16 is full-length.
3. Intro exactly "Hi, I am Supriya and this video is about …".
4. "Supriya" handle on every beat.
5. `2026-11-16-why-ai-confidently-lies.mp4` (3840×2160) and `2026-11-16-why-ai-confidently-lies-vertical.mp4` (2160×3840).

## Gates

1. Plan — **APPROVED** 2026-12-05.
2. Demo run (`py/*.out`, byte-identical re-run) — **done** 2026-12-05.
3. Narration (453 words) + `FACTCHECK.md` (24 claims, 12 sources, flags A–H) + `PEDAGOGY.md` — written 2026-12-05; **GATE P PASS** (Supriya, 2026-12-05; G, H no change).
4. Audio → measure: first **172.10s** → four wording trims (no beats, approved lines untouched) → **169.06s** (445
   words); 173.56s with the 4.5s endcard → full-length 9:16.
5. `scenes.py` + `short/scenes.py` + test renders — done (`_sanity/`; Gates A/W/B clean). Fixes on the way: on-screen code
   reflowed to ≤ 35 characters (outputs re-run identical); strike-through "look it up / check it" became "✗" marks (Gate B
   reads a line through text as a collision); B12 split into separate steps (Gate A); B10 dots smaller and the GPT-3.5
   bar ink, not grey (Gate V contrast).
6. 16:9 — **done 2026-12-05:** `2026-11-16-why-ai-confidently-lies.mp4` — 3840×2160, 24 fps, 169.06s, **1.57 Mbps
   video** at `--vbitrate 40M` — **flagged, not padded; accepted as-is by Supriya 2026-12-05.** Gate V 0/0 on the master (beat
   steady-state sampling). Outro scale 1.35 (three-line title bled off the top at 1.75).
7. 9:16 — **done 2026-12-05:** `2026-11-16-why-ai-confidently-lies-vertical.mp4` — 2160×3840, 24 fps, 173.56s (full
   length + endcard), **1.71 Mbps video** — **flagged, not padded; accepted as-is by Supriya 2026-12-05.** Gate V 0/0 on the clean
   master. Outro scale 1.3 ("Confidently" crossed the right edge at 1.8 and 1.4; 1.15 underfilled). END.png native
   2160×3840 (same card as last reel).

**Listen check: OK (Supriya, 2026-12-05):** "archive" (arXiv) and "D-O-I".
