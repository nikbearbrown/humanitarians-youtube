# SHOTLIST — Constrained Decoding: Forcing Valid JSON

Native 16:9 (3840×2160) and 9:16 (2160×3840, `vertical/`). 12 beats · Kokoro `am_onyx` (speed 1.25; B03, B06, B07, B08 at 1.3) · @HumanitariansAI · 60.000 s.
Every number from our run comes from `evidence/cd_toy.py` via the generated `runtime/remotion/src/cdData.ts`.

| # | Act | Pattern (→ 916 twin) | Show |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | "Namaskaram, Likhith" (9:16 "Hey, Likhith") · ask · 4 lines, first = "narrated by an AI voice" |
| B01 | BLUF | BrutalistHesitantWriter | "A model can be asked to write valid JSON." → "forced" |
| B02 | HOOK | CdCrash | `data = json.loads(reply)` · reply 1 "Sure! Here it is: {…}" → JSONDecodeError: Expecting value · reply 2 missing brace → Expecting ',' delimiter |
| B03 | SETUP | CdSample | our 30-token vocabulary · top-6 logits morph into softmax probabilities · `"}` sampled · 4.1% of the step's odds would break the JSON |
| B04 | FRAMEWORK | CdFsm | JSON schema card → grammar card → FSM chain, current state lit · our toy: 27 states |
| B05 | WORKED EXAMPLE | CdMask | same step: illegal tokens → −∞ (greyed), `"}` 0.546 → 0.569, `"` 0.414 → 0.431, legal 95.9% → 100%, `"}` sampled |
| B06 | MECHANISM | CdIndex | `"},` = three grammar symbols · Willard & Louf · Outlines · arXiv 2023 · our index rows · scan 30 tokens → 1 lookup |
| B07 | EVIDENCE | CdProof | our toy 272 / 1,000 vs 1,000 / 1,000 · OpenAI Structured Outputs (Aug 2024): gpt-4-0613 under 40%, gpt-4o-2024-08-06 + Structured Outputs 100% · llama.cpp GBNF |
| B08 | FALSIFIABILITY | CdCatch | `{"age":12,"name":"Sure"}` valid but not a name · "Let Me Speak Freely?" Tam et al. 2024 · think freely → format last |
| B09 | CLOSE | CdMenu | tool calls · agents calling APIs · data extraction · the menu: `"}` 0.569 picked, `"` 0.431 |
| B10 | YOUR TURN | ClaudeComposerAsk | prompt read aloud |
| B11 | OUTRO | HaiOutro | HAI mark · title · Subscribe · "Narrated by an AI voice." |
