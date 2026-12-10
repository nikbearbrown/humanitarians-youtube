# PROMPTS — agentic-pipeline-week-2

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
  "topic": "AGENTIC PIPELINE · SPRINT 2 · THE RESEARCH AGENT",
  "segment": "Teaching an Agent When to Stop",
  "greeting": "Hello, this is Amruta",
  "command": "# the agentic part: an agent that gathers data on its own",
  "runningText": "the hard part isn't acting — it's knowing when to stop",
  "output": [
    "Last week: the schema foundation",
    "This week: the agent — the 'agentic' part",
    "It gathers data on its own",
    "The hard part isn't acting — it's knowing when to stop"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 19.20s):_ Hello, this is Amruta. Last week I built the foundation — a schema that rejects bad data. This week I built the part everyone means when they say 'agentic AI': an agent that goes and gathers data on its own. But here's the thing nobody tells you — the hard part of an agent isn't making it act. It's making it know when to STOP. Today: teaching an agent when to quit.

## B01 — ClaudeComposerAsk (problem)

```json
{
  "topic": "THE PROBLEM · AN AGENT THAT WON'T QUIT",
  "segment": "Why 'stop' is the hard part",
  "greeting": "The trap",
  "command": "# search → read → repeat ... forever? or invent data?",
  "runningText": "without a brake: infinite loops, or fabricated 'success'",
  "output": [
    "Making an agent ACT is easy: search, read, repeat",
    "But 'repeat' with no brake loops forever",
    "Or worse: it invents data to look successful",
    "The intelligence is knowing when to stop"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 20.07s):_ Here's the trap with agents. It's easy to make one act — search, read, repeat. But 'repeat' is dangerous. Without a brake, an agent loops forever, or worse, when it can't find enough, it starts inventing data to look successful. A real research agent needs judgment: try, check if it's enough, and if not — try a different way, or admit it's done. Acting is easy. Knowing when to stop is the intelligence.

## B02 — ClaudeComposerAsk (ask)

```json
{
  "topic": "THE ASK · A DECISION LOOP WITH A BRAKE",
  "segment": "Plan → search → decide → loop or stop",
  "greeting": "The ask",
  "command": "claude \"build the agent as a LangGraph state machine with a hard stop\"",
  "runningText": "plan → search → 'enough?' → widen or stop",
  "output": [
    "Build it as a state machine (LangGraph)",
    "plan → search → decide 'enough?'",
    "Not enough? Try a WIDER search, don't just repeat",
    "Hard stop: never loop past a set limit"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 19.52s):_ So the ask for week two was to build the agent as a state machine, with a real decision loop. Plan a search. Do it. Then decide: do I have enough? If yes, stop. If no, don't just repeat — try a WIDER search. And underneath it all, a hard stop: never loop more than a set number of times. I used LangGraph, because this branching, looping decision flow is exactly what it's built to model.

## B03 — ClaudeCodeBeat (code)

```json
{
  "title": "the agent's decide step — three ways to stop",
  "code": "def decide(state):\n    if len(gathered) >= target:\n        STOP  # enough — target reached\n    elif rounds >= max_rounds:\n        STOP  # hit the limit — do NOT invent data\n    elif no_progress_streak >= 2:\n        STOP  # 2 empty rounds — more looping won't help\n    else:\n        LOOP  # not enough — try a WIDER search strategy\n\n# acting is one line. this judgment is the hard part."
}
```
_narration (am_onyx, 19.07s):_ Here's the brain of it — the decide step. Three ways to stop, and the agent checks all three. One: I have enough signals — stop, target reached. Two: I've hit my maximum rounds — stop, and crucially, do NOT invent data to fill the gap. Three: the last two rounds found nothing new — stop, because more looping clearly won't help. Otherwise: loop, but try a wider strategy. That's the judgment.

## B04 — ClaudeCodeBeat (output)

```json
{
  "title": "the agent running — it escalates, then stops",
  "code": "$ python -m agent.research_agent --company openai --target 3\n\n[plan]   round 1: strategy='exact'   (have 0/3)\n[search] round 1: found 1 new     (total 1)\n[decide] LOOP: try a wider strategy\n[plan]   round 2: strategy='alias'   (have 1/3)\n[search] round 2: found 0 new     (total 1)\n[decide] LOOP: try a wider strategy\n[plan]   round 3: strategy='broad'   (have 1/3)\n[search] round 3: found 2 new     (total 3)\n[decide] STOP: reached target (3)\n\n# narrow -> wider -> broad. it escalated, then quit."
}
```
_narration (am_onyx, 19.22s):_ And here's the agent actually running, on real news. Round one: narrow search — found one signal. Not enough, so it widens. Round two: still narrow-ish — found nothing new. So it widens again. Round three: broad search — found two more, hit its target of three, and stopped. Watch what it did: it didn't repeat a failing search. Each round it tried harder. And when it succeeded, it quit. That's agentic.

## B05 — ClaudeCodeBeat (change)

```json
{
  "title": "the principle holds — even with an autonomous agent",
  "code": "# the agent did all of this ON ITS OWN:\n#   planned, searched, widened, decided, stopped.\n#\n# but every signal it found:  validated_by = None\n#                              -> UNVALIDATED\n#\n# autonomy in GATHERING. never in JUDGING.\n# the agent gathers; the human still decides it counts."
}
```
_narration (am_onyx, 19.29s):_ And one line in that log matters more than the rest. Every signal the agent gathered is still marked UNVALIDATED. The agent searched, decided, looped, and stopped — all on its own. But it does not get to say the data counts. That's still a human's job. The whole principle of this project holds, even now that the machine is acting autonomously: the agent gathers; the human judges.

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Teaching an Agent When to Stop",
  "artifactHeading": "A real agent knows when to quit",
  "artifactLines": [
    "Making an agent act is easy; making it stop well is the hard part.",
    "Good stops: target reached, limit hit (no faking), or clearly stuck.",
    "When it's short, escalate the strategy — don't just repeat.",
    "Autonomy in gathering; the human still judges. The agent never fakes success."
  ]
}
```
_narration (am_onyx, 19.26s):_ So what did week two teach? That the impressive part of an agent isn't the acting — it's the stopping. A good agent escalates when it's not getting enough, quits when it hits a limit without fabricating, and recognizes when more effort is pointless. Build those brakes, and you have an agent you can trust. Skip them, and you have a loop that runs forever or lies. The judgment is the whole point.

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Ask when it stops",
  "greeting": "Your turn.",
  "command": "# building/using an agent? don't ask 'can it act?'",
  "runningText": "ask: when does it stop, and what does it do when it fails?",
  "output": [
    "1. Look at any agent — don't ask 'can it act?'",
    "2. Ask: when does it stop?",
    "3. And: what does it do when it can't find enough?",
    "4. 'Loops forever' or 'makes it up' = a runaway, not intelligence"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx, 16.09s):_ Your turn. If you ever build an agent — or use one — don't ask 'can it act?' Ask 'when does it stop, and what does it do when it fails?' If the answer is 'it loops until it hits a limit' or 'it makes something up,' that's not intelligence, that's a runaway. The agents worth trusting are the ones that know their own limits and admit them.

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Teaching an Agent When to Stop",
  "handle": "@HumanitariansAI",
  "subline": "Weekly progress — agentic pipeline, sprint 2: the research agent. Thank you."
}
```
_narration (am_onyx, 11.67s):_ Teaching an agent when to stop: escalate when short, quit when done, and never fake success. Next week, a language model starts turning what the agent finds into real structured signals. Thank you.
