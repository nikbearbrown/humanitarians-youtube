# 2026-11-14 - From Prompt to Production: Agents with Mastra (STEM/AI explainer)

**Week covered:** 2026-11-14 - 2026-11-20

**Video:** `FromPromptToProduction_AishwaryaPatil111426.mp4` (16:9). No short was made.

**YouTube:** Not yet published.

## What it explains

A production agent is a raw model call with four layers around it. The video builds the layers one at a time in Mastra, a TypeScript framework that reached 1.0 in January 2026, with real Mastra v1 code on screen.

- **The agent:** `new Agent({ id, name, instructions, model })`, with the model written as `'provider/model'`. `generate` returns the text, the tool calls made and the tokens used. On its own, this is still the raw call, with a name.
- **Tools, so it can act:**
  - `createTool` takes an id, a description, input and output schemas in Zod, and an `execute` function.
  - The model reads the description and schema to decide when to call the tool, and your code does the work.
  - Tools are attached to the agent by name.
- **Memory, so it remembers:**
  - A `Memory` object goes on the agent, and a storage backend (LibSQL) goes on the Mastra instance.
  - Each call names a resource (the user) and a thread (the conversation).
  - Message history is on by default. Working memory, semantic recall and observational memory can be added.
- **Workflows, for a fixed order:**
  - Steps are made with `createStep`, then chained with `createWorkflow(...).then(...).commit()`.
  - A run starts with `createRun()`, then `run.start({ inputData })`.
  - An agent can itself be a step.
- **Observability, to see what happened:**
  - `@mastra/observability` records nested traces of agent runs, model calls, tool executions, memory operations and workflow steps.
  - It's switched on in the `Mastra` config, where agents and workflows are also registered.
  - Traces go to Mastra Studio or to external platforms, including OpenTelemetry-compatible ones.

---

## The built reel

| | |
|---|---|
| 16:9 master | 3840×2160, 172.46s |
| beats | 9: 4 Remotion bookends (B00A, B00, B06, B07) and 5 Manim content beats (B01-B05) |
| voice | Kokoro `af_bella` |
| build | 9 of 9 beats filled |
| gates | GATE P: `PEDAGOGY.md` signed `VERDICT: PASS` (2026-12-10) · GATE F: `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md` · GATE L: clean · GATE A/W/B: clean on all five Manim scenes · GATE V: 18 frames, 0 BLOCKER, 2 MAJOR |

---

## Figure → beat map

| Beat | Act | Scene | Duration | What it argues |
|---|---|---|---|---|
| B00A | Intro | `ClaudeComposerAsk` | 14.74s | Presenter summary: what changes from one model call to a production agent, and how Mastra handles it |
| B00 | Intro | `ClaudeComposerAsk` | 21.46s | Cold open: text in, text out; real users need action, memory, order and visibility |
| B01 | Method | `B01_TheAgent` | 23.47s | Agent code; Mastra 1.0; `generate` returns text, toolCalls, usage |
| B02 | Method | `B02_Tools` | 21.23s | `createTool` code; model → tool → your code; attached by name |
| B03 | Method | `B03_Memory` | 24.55s | `Memory` + `LibSQLStore` code; resource and thread; four kinds of memory |
| B04 | Method | `B04_Workflows` | 22.70s | `createStep` / `createWorkflow` code; check order → issue refund; commit; agent as a step |
| B05 | Method | `B05_Observability` | 26.28s | `Mastra` config with `Observability`; nested trace tree; Studio and OpenTelemetry |
| B06 | Handoff | `ClaudeComposerAsk` | 12.14s | Your turn: pick the one layer your model call needs first, and build only that |
| B07 | Outro | `ClaudeTitleOutro` | 5.89s | Title restate: "one layer at a time" |

The Manim scenes are in [scenes.py](./scenes.py). Each one shows a dark code card on the left, the five-layer stack at top right and a small diagram under it.

## Things not to get wrong

1. **The code on screen follows the Mastra v1 docs**, read on 2026-12-10. It's shortened from the docs examples and wasn't compiled for this video.
2. **The B03 call goes through `mastra.getAgentById('support-agent')`.** A directly imported agent works without the Mastra instance's shared services, but memory needs the instance's storage.
3. **`MastraStorageExporter`, not `DefaultExporter`.** The old name is deprecated in `@mastra/observability` 1.12.0. The no-argument constructor is the documented default.
4. **`Mastra` is imported from `'@mastra/core'`,** which is what every docs page uses.
5. **`lookupStatus` and `issueRefund` stand for the viewer's own code** and are labelled that way. The names support-agent, order-status, refund-flow and order 1042 are ours.
6. **Cut at review:** the plain-object tool warning (B02) and a summary beat before the handoff.
7. **The composer screens show the template's "Fable 5 · High" label.**

See [PEDAGOGY.md](./PEDAGOGY.md) for the evidence table and [FACTCHECK.md](./FACTCHECK.md) for the claim-by-claim check.

## Known defects

From the build's Gate V report (2 MAJOR, no BLOCKERs). Approved at review:

- **Underfill:** B07, twice (17%). This is the shared outro template.

## Files

- [README.md](./README.md): this page.
- [NARRATION.md](./NARRATION.md): the approved narration, one paragraph per beat, plus the on-screen code.
- [beat_sheet.json](./beat_sheet.json): the edit: 9 beats, narration, scene per beat, measured audio durations.
- [scenes.py](./scenes.py): the five Manim content scenes (B01-B05).
- [PEDAGOGY.md](./PEDAGOGY.md): act structure, evidence table, friction protected, `VERDICT: PASS`.
- [FACTCHECK.md](./FACTCHECK.md), [SHOTLIST.md](./SHOTLIST.md), [PROMPTS.md](./PROMPTS.md): the Gate F paperwork.
