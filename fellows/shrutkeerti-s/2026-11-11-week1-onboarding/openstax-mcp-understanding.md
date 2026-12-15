# OpenStax MCP Server — what I understood

*Reading done Nov 11–13, 2026 (week 1); notes written Dec 15, 2026.*

Repo: [openstax-mcp-server](https://github.com/pythpythpython/openstax-mcp-server) (shared by Prof. Brown, MIT license)

## 1. What MCP is

MCP (Model Context Protocol) is an open standard that lets an LLM client, such as Claude Desktop or Cursor, call external tools and data sources through a common interface. A server exposes tools; the client discovers them and the model decides when to call them.

## 2. What the OpenStax MCP server does

It is an MCP server that gives an LLM access to OpenStax textbooks (40+ peer-reviewed books, including Spanish editions). Through it, a model can:

- list textbooks and fetch a book's table of contents and module content
- search by meaning (semantic search), not just keywords
- generate a Jupyter notebook (`.ipynb`) for a module, with code, plots and practice data
- generate easy, medium or hard practice problems with step-by-step solutions

It runs on Cloudflare Workers, so there is no server to host or manage. A live endpoint is already deployed.

## 3. How a request flows

```
LLM client (Claude Desktop / Cursor)
   │  stdio (MCP)
   ▼
openstax-mcp-bridge  (npx CLI — packages/cli)
   │  HTTPS
   ▼
Cloudflare Worker  (src/)  ──►  Workers KV      (cache: parsed textbook XML, generated problems)
                           ──►  Vectorize       (embeddings for semantic search)
                           ──►  Workers AI      (embedding model + LLM for problem generation)
                           ──►  OpenStax GitHub (source textbook XML, CC BY 4.0)
```

**Why the bridge exists:** desktop MCP clients start servers as local commands that talk over stdio, but this server lives at a remote HTTPS URL. The bridge is a small local process, started with `npx -y openstax-mcp-bridge <endpoint>`, that passes messages between the two.

## 4. Repo layout

| Path | What it holds |
| --- | --- |
| `src/` | The Cloudflare Worker code (the MCP server itself) |
| `packages/cli/` | The `openstax-mcp-bridge` CLI (stdio ↔ HTTPS) |
| `mcp-proxy.js` | A proxy script at the repo root |
| `test/`, `vitest.config.mts` | Tests, run with Vitest |
| `wrangler.jsonc` | Cloudflare Workers configuration |
| `worker-configuration.d.ts` | TypeScript types for the Worker environment |
| `package.json`, `tsconfig.json` | Node / TypeScript project setup |

## 5. How to connect it

- **Cursor:** Settings → Features → MCP Servers → add a server named `openstax`, type `command`, with the `npx -y openstax-mcp-bridge <endpoint>` command.
- **Claude Desktop:** add an `openstax` entry under `mcpServers` in `claude_desktop_config.json`, using `npx` with the same arguments.

## 6. What I understand now

- Semantic search needs embeddings: the text is turned into vectors (Workers AI), stored in Vectorize, and a question is matched by meaning rather than exact words.
- Caching parsed textbook XML and generated problems in Workers KV avoids re-fetching and re-processing the same content, which cuts latency and cost.
- The server is split in two: a remote Worker that does the work, and a thin local bridge so standard desktop clients can reach it.

## 7. What I still don't understand

- How the textbook XML is split into chunks before it is embedded.
- How generated practice problems are checked for correctness.
- How `mcp-proxy.js` differs from the CLI in `packages/cli/`.

## Attribution

Textbook content © OpenStax, licensed CC BY 4.0. The server code is MIT-licensed and not affiliated with Rice University.