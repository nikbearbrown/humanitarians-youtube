# PEDAGOGY — From Prompt to Production: Agents with Mastra (hai cli-explainer, STEM/AI framework video)

A framework video built on one idea: a production agent is a raw model call with four layers around it. It opens on what breaks when a demo meets real users (they want it to act, to remember, to do jobs in order, and to be debuggable), then builds the layers one at a time in Mastra, a TypeScript framework: the Agent itself, tools, memory, workflows and observability. Each method beat shows real Mastra v1 code on screen, using one running example: a support agent answering questions about order 1042. It ends by asking the viewer to pick the one layer their own model call needs first.

## Act structure

- B00A presenter intro (Humanitarians AI team) ✓
- B00 cold open — text in, text out; real users need action, memory, order, visibility ✓
- B01 — Agent: id, name, instructions, 'provider/model'; generate returns text, tool calls, usage; Mastra 1.0, January 2026 ✓
- B02 — Tools: createTool with id, description, Zod input/output schemas, execute; the model picks by description and schema; attached by name ✓
- B03 — Memory: Memory on the agent, storage on Mastra; resource + thread per call; message history by default, plus working memory, semantic recall, observational memory ✓
- B04 — Workflows: createStep, createWorkflow, then, commit; createRun, run.start; an agent can be a step ✓
- B05 — Observability: traces of agent runs, model calls, tools, memory, workflow steps, nested; on in the Mastra config; Studio or external, OpenTelemetry-compatible ✓
- B06 — HANDOFF: pick the one layer your call needs first, build only that ✓
- B07 — OUTRO ✓

## Evidence discipline

All Mastra docs were read on 2026-12-10 at mastra.ai (v1 docs).

| Claim | Source | Verdict |
|---|---|---|
| Mastra is a TypeScript framework for building agents | mastra.ai docs home and agents/overview | OK |
| Mastra reached version 1.0 in January 2026 | Mastra blog, 1.0 announcement, January 20, 2026 | OK — month only |
| An Agent takes an id, a name, instructions and a model given as a 'provider/model' string | docs/agents/overview (`new Agent({ id, name, instructions, model: 'openai/…' })`) | OK |
| generate returns the text, plus the tool calls made and the token usage | reference/agents/generate (result has text, toolCalls, toolResults, steps, usage) | OK — "tokens it used" = usage |
| A tool is defined with createTool: id, description, input and output schemas in Zod, and an execute function | docs/agents/using-tools; createTool from '@mastra/core/tools' | OK |
| The model uses the description and schema to decide when to call a tool | docs/agents/using-tools (description and schema guide tool selection) | OK |
| Tools are attached to the agent by name (`tools: { orderStatus }`) | docs/agents/using-tools | OK |
| Memory is given to the agent as a Memory object; storage such as LibSQL is configured on the Mastra instance | docs/memory/overview (step 4: `storage: new LibSQLStore(...)` on `new Mastra`); reference/memory/memory-class (an agent with no storage on its Memory uses the Mastra instance's storage) | OK — the reference also allows storage on Memory directly; the video shows the quickstart path |
| Each call names a resource (usually the user) and a thread (the conversation) | docs/memory/overview (`memory: { resource, thread }`) | OK |
| Message history is kept by default; working memory, semantic recall and observational memory can be added | docs/memory/overview (memory types) | OK — "what it calls observational memory" marks Mastra's own term |
| A workflow's steps are created with createStep, each with input and output schemas | docs/workflows/overview | OK |
| createWorkflow chains steps with then, and commit finalises the workflow | docs/workflows/overview (`.then(step).commit()`) | OK |
| A run starts with createRun, then run.start with the input | docs/workflows/overview (`await workflow.createRun()`, `run.start({ inputData })`) | OK |
| An agent can be a workflow step | docs/workflows/overview (agents as steps) | OK |
| The observability package traces agent runs, model calls, tool executions, memory operations and workflow steps, nested | docs/observability/tracing/overview | OK |
| Observability is configured on the Mastra instance, where agents and workflows are registered | reference/core/mastra-class; tracing overview (`observability: new Observability({ configs: { default: { serviceName, exporters } } })`) | OK |
| Traces show in Mastra Studio or go to external platforms, including OpenTelemetry-compatible ones | tracing overview (MastraStorageExporter for Studio; Langfuse, Braintrust and others; OpenTelemetry-compatible platforms) | OK |

## On-screen code

- Every snippet is reduced from a docs example. The names (support-agent, order-status, refund-flow) and the order 1042 example are ours.
- Imports shown: '@mastra/core/agent', '@mastra/core/tools', '@mastra/memory', '@mastra/libsql', '@mastra/core/workflows', '@mastra/core' (the import every docs page uses for `Mastra`), '@mastra/observability'.
- B01 calls `supportAgent.generate` directly. The agents overview says a directly imported agent works with its own config but lacks the Mastra instance's shared services. The B03 call needs those shared services (storage), so it goes through `mastra.getAgentById('support-agent')`, as the docs do.
- `new MastraStorageExporter()` with no arguments matches the docs' default usage. `DefaultExporter`, the old name, was deprecated in @mastra/observability 1.12.0, so it isn't shown.
- `lookupStatus` and `issueRefund` stand for the viewer's own code and are labelled that way on screen.
- The model string is 'anthropic/claude-sonnet-5-5', a real model id in the provider/model format the docs use.

## Friction protected

- Kept: Mastra is presented as one way to build these layers, not the only way. The layers come first and the API second, so the video still teaches something if the API changes.
- Kept: the B06 handoff asks for one layer, not all four. Adding layers that aren't needed is the usual mistake.
- Kept: workflows are framed as "jobs that shouldn't be left to the model's judgment", not as better than agents.
- Dropped: the plain-object tool warning (by request, for length).
- Dropped: the B06 "what changed" summary beat (by request). The handoff closes the video.
- Dropped: streaming, evals, scorers, MCP, voice and deployment. They're real Mastra features but outside the four layers.

VERDICT: PASS (signed by the human reviewer, 2026-12-10)
