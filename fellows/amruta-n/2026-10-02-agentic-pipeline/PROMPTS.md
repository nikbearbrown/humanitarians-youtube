# PROMPTS — agentic-pipeline-week-3

Beat-prefixed prompts for open slots.

**No open slots.** All 9 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none requires a generated still, an AI video
beat, or a pantry asset. Nothing was sourced from Higgsfield or Smithsonian — the
free path carries the whole reel. Recorded below is the pattern + prop contract
each beat is rendered from, so a re-render is reproducible.

All four patterns confirmed RENDERABLE via `./art scenes --check` before any render:
`ClaudeComposerAsk`, `ClaudeCodeBeat`, `ClaudeVerdictArtifact`, `HaiTitleOutro`.

**BOUT pattern change:** the sheet as supplied named `ClaudeTitleOutro`, which
hardcodes `@NikBearBrown` and silently drops `handle`/`subline` (OUTRO-LOCK.md).
Swapped to `HaiTitleOutro` — the library's @HumanitariansAI outro, whose `handle`
and `subline` are real props — so the card matches `metadata.channel`. Props unchanged.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "AGENTIC PIPELINE · SPRINT 3 · LLM EXTRACTION",
  "segment": "Teaching a Model to Read the News",
  "greeting": "Hello, this is Amruta",
  "command": "# raw headline -> precise, typed signal",
  "runningText": "let the model read and structure — never let it decide",
  "output": [
    "The pipeline gathers raw headlines",
    "But a headline is just text to a scorer",
    "This week: an LLM turns headlines into typed signals",
    "The rule: the model reads — it never decides"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 21.08s):_ Hello, this is Amruta. So far my pipeline could gather news headlines about a company — but a raw headline is useless to a scoring system. 'OpenAI safety employee resigns' is just text. Is that a layoff? An executive change? Nothing important? This week I taught a language model to read those headlines and turn them into precise, structured signals. But with one firm rule: the model reads — it never decides.

## B01 — ClaudeComposerAsk (problem)

```json
{
  "topic": "THE PROBLEM · A HEADLINE ISN'T A SIGNAL",
  "segment": "From vague text to structured meaning",
  "greeting": "The gap",
  "command": "# every gathered headline: tagged generically as 'news_mention'",
  "runningText": "someone must read each one — but by hand doesn't scale",
  "output": [
    "The agent tags everything 'news_mention'",
    "Too vague to score — what KIND of event is it?",
    "By hand: doesn't scale across hundreds",
    "All-AI judgment: the thing this project refuses"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 21.61s):_ Here's the gap. My agent collects headlines, but every one comes in tagged the same generic way: 'news mention.' That's not enough to score anything. Somebody has to read each headline and judge: what KIND of event is this? A funding round? A layoff? A security breach? Doing that by hand across hundreds of headlines doesn't scale. But handing the judgment entirely to an AI is exactly the thing this project refuses to do. So — where's the line?

## B02 — ClaudeComposerAsk (ask)

```json
{
  "topic": "THE ASK · EXTRACT, DON'T DECIDE",
  "segment": "The model structures; the human judges",
  "greeting": "The ask",
  "command": "claude \"use an LLM to extract typed signals — but keep the human gate\"",
  "runningText": "read + structure + rate confidence — then stop",
  "output": [
    "Use an LLM to EXTRACT: type, amount, date, confidence",
    "LangChain forces clean typed output, not loose text",
    "The model does NOT score risk or decide truth",
    "Extract and structure; a human still validates"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 22.25s):_ So the ask drew the line carefully. Use a language model to EXTRACT structure — read the headline, decide what type of signal it is, pull out any amount or date, and rate its own confidence. But stop there. The model does not score risk. It does not decide the signal is true. It extracts and structures; a human still validates before anything counts. I wired this with LangChain, which forces the model to return clean, typed fields instead of loose text.

## B03 — ClaudeCodeBeat (code)

```json
{
  "title": "the extraction schema — typed, not free text",
  "code": "class ExtractedSignal(BaseModel):\n    signal_type: str   # funding_round / layoff / executive_change / ...\n    amount_usd: Optional[str]   # only if it's in the text\n    occurred_date: Optional[str]\n    confidence: int    # 0-100 — low if vague\n    reasoning: str     # one sentence: why\n\n# prompt rule: NEVER invent an amount or date not in the\n# headline. unsure -> low confidence, don't fabricate.\n# every output stays validated_by = None (human gate, P2)."
}
```
_narration (am_onyx, 20.46s):_ Here's the heart of it — the schema I force the model to fill. Not a paragraph of text, but exact typed fields: what signal type, any dollar amount, any date, a confidence score from zero to a hundred, and one line of reasoning. And a hard instruction in the prompt: never invent an amount or a date that isn't in the headline. If the model is unsure, it must say so with low confidence — not make something up.

## B04 — ClaudeCodeBeat (output)

```json
{
  "title": "the model reading real headlines (real output)",
  "code": "\"OpenAI safety employee resigns...\"\n  -> type = executive_change   confidence = 70\n     reasoning: a resignation is a personnel change.\n\n\"It's not AI anymore, it's 'super intelligence'...\"\n  -> type = news_mention        confidence = 20\n     reasoning: no funding, layoff, exec change, or breach.\n\n# the gap matters: 70 vs 20. it flagged the real signal\n# confidently, and the non-signal as low-trust. both still\n# UNVALIDATED — waiting for a human."
}
```
_narration (am_onyx, 29.11s):_ And here's the model actually reading two real headlines. First: 'OpenAI safety employee resigns.' The model typed it as an executive change, confidence seventy — and explained why: a resignation is a personnel change. Second: a vague headline about 'super intelligence.' The model typed it as a plain news mention, confidence twenty — reasoning: no funding, no layoff, no real event. Look at that confidence gap. Seventy versus twenty. The model didn't just classify — it told me how much to trust it.

## B05 — ClaudeCodeBeat (change)

```json
{
  "title": "the line that keeps it honest",
  "code": "# the LLM did a lot: read, typed, dated, scored confidence.\n# what it did NOT do:\n#   decide the signal is true\n#   decide the company is risky\n#\n# every extracted signal:  validated_by = None  (UNVALIDATED)\n#\n# the AI makes the human FASTER, not ABSENT.\n# it reads and structures; the human still judges."
}
```
_narration (am_onyx, 21.59s):_ And this is the line that keeps the whole thing honest. Both of those extracted signals — the confident one and the vague one — came out marked UNVALIDATED. The model read them, typed them, scored its own confidence — and then stopped. It does not get to say they count. A human reviews the confidence, checks the reasoning, and decides. The AI made the human faster, not absent. That's the entire difference between a tool you can trust and one you can't.

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Teaching a Model to Read the News",
  "artifactHeading": "Let the LLM read — keep the decision human",
  "artifactLines": [
    "An LLM turns vague headlines into precise, typed signals — at scale.",
    "Force typed output; forbid invented amounts and dates.",
    "Confidence scores flag real signals vs. noise for the reviewer.",
    "Every signal stays unvalidated — the model reads, the human decides."
  ]
}
```
_narration (am_onyx, 18.99s):_ So what did week three teach? That the right way to use an LLM in a serious pipeline isn't to hand it the decision — it's to let it do the reading. Turn messy text into structured data, rate its own confidence, show its reasoning — and then hand all of that to a human who makes the call. The model did the tedious part at scale. The judgment stayed where it belongs. Extract, don't decide.

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Reading, or deciding?",
  "greeting": "Your turn.",
  "command": "# putting an LLM in a workflow? ask: reading or deciding?",
  "runningText": "reading = cheap mistakes, human checks. deciding = trust breaks.",
  "output": [
    "1. Adding an LLM to a workflow? Ask one question",
    "2. Is it READING (structuring text) or DECIDING?",
    "3. Reading: it shines, mistakes are cheap, humans check",
    "4. Keep the deciding for a person"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 19.14s):_ Your turn. If you're putting an LLM into a workflow, ask one question: is it reading, or is it deciding? Reading — pulling structure out of messy text — is where these models shine, and where mistakes are cheap because a human checks them. Deciding — letting the model make the final call unchecked — is where trust breaks. Use the LLM for the reading. Keep the deciding for a person.

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Teaching a Model to Read the News",
  "handle": "@HumanitariansAI",
  "subline": "Weekly progress — agentic pipeline, sprint 3: LLM extraction. Thank you."
}
```
_narration (am_onyx, 10.71s):_ Teaching a model to read the news: extract structure, rate confidence, and leave the decision to a human. Next week, I run this on a model that lives entirely on my own machine. Thank you.
