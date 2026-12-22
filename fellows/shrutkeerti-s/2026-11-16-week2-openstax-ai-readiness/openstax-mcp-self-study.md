# OpenStax MCP Server — self-study (part 2)

*Self-study done Nov 16–20, 2026 (week 2); notes written Dec 15, 2026. Builds on [week 1 notes](../2026-11-11-week1-onboarding/openstax-mcp-understanding.md).*

Repo: [openstax-mcp-server](https://github.com/pythpythpython/openstax-mcp-server)

## 1. MCP building blocks

An MCP server can offer three kinds of things to a client:

| Primitive | What it is | Who triggers it | OpenStax example |
| --- | --- | --- | --- |
| **Tools** | Functions the model can call with arguments | The model decides | Search a textbook, generate practice problems |
| **Resources** | Read-only data the client can load as context | The app / user | A textbook module's text |
| **Prompts** | Reusable prompt templates | The user picks one | "Build a study guide for <topic>" |

Messages between client and server use **JSON-RPC 2.0**. A session starts with an `initialize` handshake, then the client asks what's available (`tools/list`) and calls a tool (`tools/call` with a name and arguments).

## 2. Transports: why OpenStax needs a bridge

| Transport | How it works | Used by |
| --- | --- | --- |
| **stdio** | Client starts the server as a local process and talks over stdin/stdout | Claude Desktop, Cursor (command-type servers) |
| **HTTP (streamable HTTP / SSE)** | Client talks to a server at a URL | Remote / hosted servers |

OpenStax runs remotely on Cloudflare, but desktop clients expect a local stdio command. `openstax-mcp-bridge` is started with `npx`, reads MCP messages on stdio, forwards them over HTTPS to the Worker, and passes the replies back.

## 3. The Cloudflare pieces

| Service | Role in this server |
| --- | --- |
| **Workers** | Runs the server code on Cloudflare's edge network; no server to manage, scales automatically |
| **Workers KV** | Key–value cache: parsed textbook XML and generated problems, so repeat requests are fast and cheap |
| **Vectorize** | Vector database: stores embeddings of textbook text for semantic search |
| **Workers AI** | Runs the embedding model and the LLM used to generate problems |
| **wrangler** | Cloudflare's CLI; `wrangler.jsonc` declares the Worker and its KV / Vectorize / AI bindings |

## 4. How semantic search works (general pipeline)

1. **Fetch** textbook source (OpenStax publishes books as XML on GitHub).
2. **Chunk** each module into passages.
3. **Embed** each passage into a vector with an embedding model.
4. **Store** vectors in Vectorize with a pointer back to the book and module.
5. **Query:** embed the user's question, find the nearest passages, return them to the model.

This is why "How do markets reach equilibrium?" can find the "supply and demand" section even without matching words.

## 5. Notebook and practice-problem generation

- **Notebooks:** the server takes a module's content and has the LLM produce an `.ipynb` (JSON format with markdown and code cells) containing explanations, Python examples and plots.
- **Practice problems:** the LLM generates easy / medium / hard problems with step-by-step solutions from the module text; results are cached in KV.

## 6. Ideas this gives me for Medhavy

- Same split could work for Medhavy: a hosted server plus a thin local bridge.
- Embedding + caching pattern applies to any textbook or course content.
- An AI Readiness auditor could be exposed as MCP tools (e.g. "audit a course export", "draft suggestions").

## 7. Open questions

- How does OpenStax chunk its XML — by section, paragraph, or fixed size?
- How are generated problems checked for correctness?
- What does `mcp-proxy.js` do that the CLI in `packages/cli/` doesn't?
- Would Medhavy host on Cloudflare too, or elsewhere?
