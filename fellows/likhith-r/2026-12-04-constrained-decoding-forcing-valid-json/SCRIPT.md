# SCRIPT — Constrained Decoding: Forcing Valid JSON

Narration as generated. **AI voice** (Kokoro `am_onyx`), not a recording of Likhith.

**B00 · ASK** — Hi, I am Likhith, and this video is about constrained decoding.

**B01 · BLUF** — In short: a model can be forced to write valid JSON.

**B02 · HOOK** — Ask for JSON. Your code crashes on a missing brace, or a chatty first sentence.

**B03 · SETUP** — Each step, the model scores every token; softmax makes odds, and a token is sampled. None of it knows JSON.

**B04 · FRAMEWORK** — The fix: turn the schema into a grammar, then a finite-state machine.

**B05 · WORKED_EXAMPLE** — Tokens that would break it get minus infinity. Renormalize, sample what's left: here, just two.

**B06 · MECHANISM** — The hard part: tokens don't match grammar symbols. Willard and Louf precompute each state's legal tokens: a lookup.

**B07 · EVIDENCE** — Twenty-seven percent of our toy's outputs parsed; masked, 100. OpenAI got 100 percent with GPT-4o, under 40 for GPT-4. llama.cpp does it locally.

**B08 · FALSIFIABILITY** — Still, valid isn't correct: a name came out as Sure. A study found strict formats can hurt reasoning, so think first, format last.

**B09 · CLOSE** — Tool calls, agents, data extraction: the model still chooses; the grammar decides what's on the menu.

**B10 · YOUR_TURN** — Your turn. Ask Claude: show me the token mask for my JSON schema.

**B11 · OUTRO** — Constrained decoding. At Humanitarians AI.
