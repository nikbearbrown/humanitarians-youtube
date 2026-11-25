# PROMPTS — agentic-pipeline-week-1

Beat-prefixed prompts for open slots.

**No open slots.** All 9 beats are filled by reel-local Remotion
compositions rendered via `runtime/scripts/remotion_scenes.py`; none requires a
generated still, an AI video beat, or a pantry asset. Nothing was sourced from
Higgsfield or Smithsonian — the free path carries the whole reel. Recorded below
is the pattern + prop contract each beat was rendered from, so a re-render is
reproducible.

All four patterns were confirmed RENDERABLE via `./art scenes --check` before
any render: `ClaudeComposerAsk`, `ClaudeCodeBeat`, `ClaudeVerdictArtifact`,
`ClaudeTitleOutro`. No slate was authored and no template miss was logged.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "AGENTIC PIPELINE · SPRINT 1 · FOUNDATION & SCHEMA",
  "segment": "Building the Foundation",
  "greeting": "Hello, this is Amruta",
  "command": "# before the agent: build the gate that rejects bad data",
  "runningText": "week 1: the unglamorous foundation everything sits on",
  "output": [
    "Next phase: an agentic pipeline that gathers real data",
    "But week 1 is the foundation, not the agent",
    "A typed schema that rejects bad data at the door",
    "If garbage gets in, nothing above it can be trusted"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 21.21s):_ Hello, this is Amruta. I already built a runway-risk scorer that reads a company's funding signals and produces a sourced brief. Now I'm building the next version — an agentic pipeline that gathers real data on its own. But before any of the clever agent stuff, week one is the least glamorous, most important part: the foundation. Because if bad data can get in, nothing built on top of it can be trusted.

## B01 — ClaudeComposerAsk (problem)

```json
{
  "topic": "THE PROBLEM · MESSY DATA CORRUPTS SILENTLY",
  "segment": "Why the foundation comes first",
  "greeting": "The trap",
  "command": "# real data: missing fields, bad dates, malformed URLs",
  "runningText": "let mess in → it silently corrupts everything downstream",
  "output": [
    "Real data is messy and often broken",
    "Bad data flows downstream and corrupts silently",
    "Scores, storage, dashboards — all poisoned",
    "Build the gate first: prove valid, or don't get in"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 21.70s):_ Here's the problem I'm designing against. Real-world data is messy — missing fields, impossible dates, malformed values, source links that aren't even valid URLs. If you let that mess flow into your pipeline, it quietly corrupts everything downstream: your scores, your storage, your dashboards. And the worst part is it fails silently. So the first thing to build isn't the smart part. It's the gate that says: prove you're valid, or you don't get in.

## B02 — ClaudeComposerAsk (ask)

```json
{
  "topic": "THE ASK · SCHEMA + REAL INGESTION",
  "segment": "Two jobs for week 1",
  "greeting": "The ask",
  "command": "# 1. typed schema  2. real ingestion through it",
  "runningText": "define clean data, then prove real data flows through",
  "output": [
    "1. A typed schema — reject malformed signals automatically",
    "2. Real ingestion — pull live news for real AI vendors",
    "No agent yet. No LLM yet.",
    "Just: define clean data + prove real data flows"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 21.08s):_ So the ask for week one was two things. First: a typed schema — a strict definition of what a valid signal is, so anything malformed gets rejected automatically. Second: wire up real ingestion — actually pull live news signals about real AI companies and run them through that schema. No agent yet, no language model yet. Just: define clean data, and prove real data can flow through the gate.

## B03 — ClaudeCodeBeat (code)

```json
{
  "title": "schema/signal.py — the typed gate (pydantic)",
  "code": "class Signal(BaseModel):\n    signal_id: str\n    company_id: str\n    signal_type: SignalType        # must be a known type — typos rejected\n    signal_value: str\n    occurred_date: date            # validated: cannot be in the future\n    source_url: HttpUrl            # must be a real URL (provenance, P3)\n    score: int = Field(ge=0, le=100)   # must be 0-100\n    validated_by: Optional[str] = None # P2: null until a human validates\n\n# build a Signal that breaks a rule -> ValidationError.\n# bad data never gets created."
}
```
_narration (am_onyx, 21.06s):_ Here's the heart of it — the schema, written with pydantic. Every field is typed. The source URL must be well-formed. The date can't be in the future. The score must sit between zero and a hundred. And the signal type must be one of a known set — a typo like 'funding-rnd' is rejected automatically. Build a signal that breaks any of these rules, and it never gets created. The gate does its job before a human ever looks.

## B04 — ClaudeCodeBeat (output)

```json
{
  "title": "real news → through the validator (it works)",
  "code": "$ python -m ingest.fetch_news --out data/raw/news_signals.json\n  Candidate signals found: 2\n    - google-ai : Google's Gemini ...   (real date, real URL)\n    - nvidia    : Nvidia's Jensen Huang ...\n\n$ python -m ingest.load_signals data/raw/news_signals.json\n  Valid signals:    2\n  Rejected records: 0\n    - google-ai / news_mention  [UNVALIDATED (won't score)]\n    - nvidia    / news_mention  [UNVALIDATED (won't score)]\n\n# real data in. schema passed. waiting for a human (P2)."
}
```
_narration (am_onyx, 21.89s):_ And here's the proof it works, on real data. I pointed the ingestion at live tech-news feeds, tracking real AI companies. It pulled two real signals — an actual Google Gemini article and an actual Nvidia one, each with a real date and a real source link. Both passed the schema. And both came through marked UNVALIDATED — because a human hasn't confirmed them yet. Real data flowed through the gate, exactly as designed.

## B05 — ClaudeCodeBeat (change)

```json
{
  "title": "the principle, even at the foundation",
  "code": "# every ingested signal:  validated_by = None\n#                          -> UNVALIDATED -> won't score\n\nthe machine GATHERS.        # automatic, at scale\nthe human VALIDATES.        # before anything counts, P2\n\n# this holds from the foundation all the way up:\n# automation feeds the gate; it never bypasses it."
}
```
_narration (am_onyx, 20.27s):_ One detail in that output matters more than it looks. Both real signals came through marked UNVALIDATED — 'won't score.' That's not a bug. That's the whole principle of this project, holding even at the foundation: the machine gathers the data, but it does not get to decide it counts. A human validates first. The pipeline can pull a thousand signals automatically, and every one still waits at the human gate.

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Building the Foundation",
  "artifactHeading": "Trustworthy data first — then build clever on top",
  "artifactLines": [
    "A typed schema rejects malformed data automatically — at the door, before anything downstream can be poisoned.",
    "Proven on real news: two live signals, from TechCrunch and The Verge, flowed through the validator — zero rejected.",
    "The human gate holds — the machine gathers automatically, at scale, but a human decides whether it counts at all.",
    "Foundation first — the agent and the LLM come next, standing on ground that has already been proven to hold."
  ]
}
```
_narration (am_onyx, 20.25s):_ So what did week one actually accomplish? Not the exciting part — no agent, no AI reasoning yet. Something more important: a foundation you can trust. A schema that rejects bad data automatically, proven with real news flowing through it, and a human gate that holds even when the machine does the gathering. Build this first, and everything clever you add next has solid ground to stand on.

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Build the gate first",
  "greeting": "Your turn.",
  "command": "# before the model/agent: what stops bad data getting in?",
  "runningText": "if the answer is 'nothing' — build that gate first",
  "output": [
    "1. Before the exciting part, find your data's front door",
    "2. Ask: what rejects bad data here?",
    "3. If nothing does — build that gate first",
    "4. It's what makes everything above it trustworthy"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 17.62s):_ Your turn. Before you build the exciting part of any data project — the model, the agent, the dashboard — ask one question: what stops bad data from getting in? If the answer is 'nothing,' build that gate first. It feels like a detour from the fun part. It isn't. It's the thing that makes the fun part trustworthy instead of a pile of confident garbage.

## BOUT — ClaudeTitleOutro (outro)

```json
{
  "title": "Building the Foundation",
  "handle": "@HumanitariansAI",
  "subline": "Weekly progress — agentic pipeline, sprint 1: schema & real ingestion. Thank you."
}
```
_narration (am_onyx, 9.39s):_ Foundation first: a schema that rejects bad data, and a human gate that holds. Next week, the agent that gathers the data starts taking shape. Thank you.
