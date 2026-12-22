# Frictional log — Week 1 onboarding

## 2026-11-11 to 2026-11-13 — Onboarding and getting started with OpenStax MCP   (written 2026-12-15, backfill)

- **Working on:** Humanitarians AI onboarding, account links, and the OpenStax MCP server repo Prof. Brown shared on Nov 11.
- **Tried / expected:** Expected to finish onboarding in week 1 and start project work right away; sign-off came on Mon Nov 16, so week 1 was onboarding plus reading the OpenStax repo.
- **Where it resisted:** It wasn't clear at first why the repo needs a separate bridge CLI (`packages/cli`) when the server is already deployed; it made sense once I saw that desktop clients talk over stdio and the server is a remote HTTPS endpoint.
- **AI / people help:** Used Claude to explain MCP and the repo layout; checked the explanations against the README and the repo's file structure.
- **Understand now / still don't:** Understand how a client reaches the server through the bridge and why semantic search needs embeddings. Still don't know how the textbook XML is chunked before embedding, or how Medhavy will use this pattern.
- **Evidence:** [onboarding-checklist.md](onboarding-checklist.md) · [links.md](links.md) · [openstax-mcp-understanding.md](openstax-mcp-understanding.md)
