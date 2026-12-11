# STEM Video: From Prompt to Production: Agents with Mastra — Narration Draft

## B00A — Presenter intro
Hi, I'm Aishwarya from the Humanitarians AI team.
This video is about what changes when a single call to a language model becomes a production agent, and how Mastra, a TypeScript framework, handles each of those changes.

## B00 — Cold open
A raw model call is one function: text in, text out. That's enough for a demo. Then real users arrive. They ask it to look things up and do things. They come back tomorrow and expect it to remember. They need multi-step jobs done in the right order. And when something breaks, you need to see what happened. Each of those is a layer the raw call doesn't have.

## B01 — The agent
Method: build the layers one at a time. Mastra reached version 1.0 in January 2026. Its starting point is an Agent: an id, a name, instructions, and a model, written as a provider and model name. Calling generate returns the text, and also the tool calls it made and the tokens it used. So far, that's still the raw call, with a name.

## B02 — Tools: letting it act
A model can't check an order status on its own. A tool lets it. In Mastra, you define one with createTool: an id, a description, input and output schemas written with Zod, and an execute function. The model reads the description and schema to decide when to call it, and your code does the work. You attach tools to the agent by name.

## B03 — Memory: remembering across calls
Each model call starts from nothing. Memory fixes that. You give the agent a Memory object, and give Mastra a storage backend, like a LibSQL database. Then each call names a resource, usually the user, and a thread, the conversation. Mastra keeps the message history by default, and can add working memory, semantic recall of older messages, and what it calls observational memory.

## B04 — Workflows: steps in a fixed order
Some jobs shouldn't be left to the model's judgment. A refund should check the order before it pays anything. A workflow fixes the order. Each step is created with createStep, with its own input and output schemas. createWorkflow chains them with then, and commit seals the chain. You start a run with createRun, then run.start with the input. An agent can be a step too.

## B05 — Observability: seeing what happened
When an agent gives a wrong answer, you need to know why. Mastra's observability package records traces: agent runs, model calls, tool executions, memory operations and every workflow step, nested inside each other. You switch it on in the Mastra config, where you also register your agents and workflows. Traces show up in Mastra Studio, or go to external platforms, including OpenTelemetry-compatible ones.

## B06 — Handoff
Your turn. Take one model call you already have. Write down which of the four it needs first: a tool, memory, a fixed workflow, or a trace. Then build only that layer, and see what changes.

## B07 — Outro
From Prompt to Production: Agents with Mastra. Built with Claude, for Humanitarians AI.

---

# On-screen code (shown, not read aloud)

Every snippet follows the Mastra v1 docs (mastra.ai, checked 2026-12-10). `lookupStatus` and `issueRefund` stand for the viewer's own code and are labelled that way on screen.

### B01 — Agent (docs: agents/overview)
```ts
import { Agent } from '@mastra/core/agent'

export const supportAgent = new Agent({
  id: 'support-agent',
  name: 'Support Agent',
  instructions: 'You answer questions about orders.',
  model: 'anthropic/claude-sonnet-5-5',
})

const result = await supportAgent.generate('Where is order 1042?')
console.log(result.text)
```

### B02 — Tool (docs: agents/using-tools)
```ts
import { createTool } from '@mastra/core/tools'
import { z } from 'zod'

export const orderStatus = createTool({
  id: 'order-status',
  description: 'Look up the shipping status of an order',
  inputSchema: z.object({ orderId: z.string() }),
  outputSchema: z.object({ status: z.string() }),
  execute: async ({ orderId }) => ({ status: await lookupStatus(orderId) }),
})

// on the agent:  tools: { orderStatus }
```

### B03 — Memory (docs: memory/overview; the call goes through mastra.getAgentById so the agent uses the Mastra instance's storage)
```ts
import { Memory } from '@mastra/memory'
import { LibSQLStore } from '@mastra/libsql'

// on the agent
memory: new Memory({ options: { lastMessages: 20 } }),

// on new Mastra({ ... })
storage: new LibSQLStore({ id: 'mastra-storage', url: 'file:./mastra.db' }),

const agent = mastra.getAgentById('support-agent')
await agent.generate('Any update?', {
  memory: { resource: 'user-123', thread: 'order-1042' },
})
```

### B04 — Workflow (docs: workflows/overview)
```ts
import { createStep, createWorkflow } from '@mastra/core/workflows'

const checkOrder = createStep({
  id: 'check-order',
  inputSchema: z.object({ orderId: z.string() }),
  outputSchema: z.object({ status: z.string() }),
  execute: async ({ inputData }) => ({ status: await lookupStatus(inputData.orderId) }),
})

export const refundFlow = createWorkflow({ id: 'refund-flow', inputSchema, outputSchema })
  .then(checkOrder)
  .then(issueRefund)
  .commit()

const run = await refundFlow.createRun()
const result = await run.start({ inputData: { orderId: '1042' } })
```

### B05 — Observability and registration (docs: observability/tracing/overview, reference/observability/tracing/exporters/mastra-storage-exporter, reference/core/mastra-class)
```ts
import { Mastra } from '@mastra/core'
import { Observability, MastraStorageExporter } from '@mastra/observability'

export const mastra = new Mastra({
  agents: { supportAgent },
  workflows: { refundFlow },
  storage: new LibSQLStore({ id: 'mastra-storage', url: 'file:./mastra.db' }),
  observability: new Observability({
    configs: {
      default: { serviceName: 'support', exporters: [new MastraStorageExporter()] },
    },
  }),
})
```
