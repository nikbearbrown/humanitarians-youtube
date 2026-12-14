# FACTCHECK — From Prompt to Production: Agents with Mastra

Scope: a STEM/AI framework video on the four layers between a raw model call and a production agent, shown in Mastra v1. The full evidence table and friction log are in PEDAGOGY.md (GATE P signed 2026-12-10). This file is the per-beat summary.
Method: every API name, import path and argument shape on screen was checked against the Mastra v1 docs at mastra.ai on 2026-12-10.

| Beat | Claim | Status |
|---|---|---|
| B00A | Presenter intro | OK |
| B00 | A raw call is text in, text out; production needs action, memory, order, visibility | Framing. OK |
| B01 | Mastra 1.0 reached in January 2026 | Mastra blog, 1.0 announcement, Jan 20 2026. VERIFIED |
| B01 | `new Agent({ id, name, instructions, model: 'provider/model' })` from '@mastra/core/agent' | docs/agents/overview. VERIFIED |
| B01 | generate returns text, tool calls, usage | reference/agents/generate. VERIFIED |
| B01 | A directly imported agent can call generate | docs/agents/overview (works with its own config, without the instance's shared services). VERIFIED |
| B02 | `createTool({ id, description, inputSchema, outputSchema, execute })` from '@mastra/core/tools', Zod schemas | docs/agents/using-tools. VERIFIED |
| B02 | The model uses description and schema to choose a tool; tools attached by name | docs/agents/using-tools. VERIFIED |
| B03 | `new Memory({ options: { lastMessages } })` from '@mastra/memory'; `new LibSQLStore({ id, url })` from '@mastra/libsql' on Mastra | docs/memory/overview; reference/memory/memory-class. VERIFIED |
| B03 | Calls name a resource and a thread; the call goes through `mastra.getAgentById` | docs/memory/overview; docs/agents/overview. VERIFIED |
| B03 | Message history by default; working memory, semantic recall, observational memory | docs/memory/overview. VERIFIED |
| B04 | `createStep` / `createWorkflow` from '@mastra/core/workflows'; `.then().commit()`; `createRun()`, `run.start({ inputData })` | docs/workflows/overview. VERIFIED |
| B04 | An agent can be a workflow step | docs/workflows/overview. VERIFIED |
| B05 | `Mastra` from '@mastra/core'; `Observability`, `MastraStorageExporter` from '@mastra/observability'; `configs.default.serviceName/exporters` | docs/observability/tracing/overview; reference/core/mastra-class; reference/…/mastra-storage-exporter (no-argument constructor is the documented default). VERIFIED |
| B05 | Traces cover agent runs, model calls, tools, memory, workflow steps, nested; Studio or external, OpenTelemetry-compatible | docs/observability/tracing/overview. VERIFIED |
| B06 | Handoff: pick one layer, build only that | Author's exercise. OK |
| B07 | Outro | OK |

Corrections applied before audio: the B03 call goes through `mastra.getAgentById` so the agent uses the instance's storage. `DefaultExporter` isn't shown because it's deprecated in @mastra/observability 1.12.0. At review, the plain-object tool warning and the B06 summary beat were cut.
Names on screen (support-agent, order-status, refund-flow, order 1042) are ours. `lookupStatus` and `issueRefund` stand for the viewer's own code and are labelled that way.
Limit: author self-check against the public docs, not an independent review. Code is reduced from docs examples and was not compiled for this video.
