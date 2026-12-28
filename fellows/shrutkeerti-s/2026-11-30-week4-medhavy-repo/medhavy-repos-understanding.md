# Medhavy repositories — what I understood

*Access to the Medhavy GitHub organization received.

## 1. Big picture

- **Medhavy (live)** is a central **Hub** plus separate **textbook apps**.
- The **Hub (`medhavi-hub`)** handles sign-in, access control and classes for every book.
- Each textbook runs as its own site: **cancer, quantum, electron microscopy and physics**. The cancer, quantum and physics books include an **AI tutor**.
- **Medhavy 2.0 and 2.5** are planning documents for now. 2.5 is the full 2.0 platform plus an **MCP interface**, so AI agents can find and retrieve book content and teaching materials.

## 2. medhavi-hub

| Item | What I found |
| --- | --- |
| Purpose | Single sign-on and access control for a fleet of protected textbooks: a student signs in once, sees the books they're entitled to, and opens them |
| Tech stack | Next.js 16 (App Router, TypeScript), Clerk for identity and roles, Supabase (Postgres) for all domain data, AWS S3 for concept maps, PostHog for analytics, Resend for email, Vitest for tests |
| Roles | admin, instructor, student; instructors are approved by an admin |
| Main folders | `app/` (pages and `api/` routes), `components/`, `lib/` (auth helper, textbook and access logic, analytics, concept-map helpers), `types/`, `db-migrations/` + `migrations/` (SQL), `docs/`, `medhavy-2.0/` |
| Running locally | `npm install`, create `.env.local` from `.env.example`, `npm run dev` (port 3000); run the SQL migration files in order in the Supabase SQL editor (there is no migration runner); make the first user admin through Clerk metadata |

### How a student gets into a book (token flow)

```
Hub (:3000)                                   Textbook site (:3001+)
1. Student clicks "Open Textbook"
2. Hub checks the book's status and the
   student's access, then signs a 24-hour JWT ──►  3. Book receives the token
                                              ◄──  4. Book calls the Hub's verify endpoint
5. Hub checks signature, expiry, user still
   active, logout time, book URL, access rules ──►  6. Book stores a session cookie and
                                                       serves the content
```

Logging out at the Hub records a timestamp, so every token issued before it is rejected. Only registered textbook origins may call the verify endpoint (CORS list built from the textbook registry).

### What the Hub manages

| Feature | How it works |
| --- | --- |
| Textbook registry | Each book has a URL and a status: **public** (any Hub account), **private** (explicit grant or class enrollment), **hidden** (admins only) |
| Classes and invites | Instructors create classes, assign books, invite students with codes; enrolling gives access to the class's books |
| Access requests | Students request private books; admins approve or deny |
| Concept map editor | A Python pipeline (not in this repo) writes concept nodes to S3 → admin imports them → a reviewer accepts, edits or removes each node → the verified map is exported back to S3 for the learning engine |
| Memory API | Service-to-service endpoints giving the tutors short-term chat memory and learner profiles |
| Articles / glossary API | Public, cached keyword definitions for in-book popups |
| Analytics | Sessions and events stored in Supabase, with a PostHog-backed admin dashboard |

## 3. medhavi-cancer

| Item | What I found |
| --- | --- |
| Purpose | The cancer textbook site, with an AI tutor; one of the books the Hub protects |
| Tech stack | Fumadocs (Next.js) site; chapters written as MDX |
| How it relies on the Hub | Middleware injected into the book takes the access token, verifies it with the Hub, and sets a session cookie; tutor memory and glossary popups come from Hub APIs |
| How the AI tutor works | Retrieval, not training: a local Orama search index of the book, embeddings, then an OpenAI model generates the answer; the model is set per book by an environment variable (from `docs/ai-models.md`) |
| How content is updated | Scientists edit the MDX directly, and releases are handled manually today (from the 2.0 README) |
| [Folder structure] | [where chapters live, where the tutor and search code live — fill in from the repo] |

## 4. Where the documentation lives

| Branch | Documents | What they cover |
| --- | --- | --- |
| `main` | README.md, DEVELOPER.md | Overview; DEVELOPER.md is the full reference (architecture, auth flows, schema, API, env vars, known issues) and wins where older docs disagree |
| `main` | docs/creating-a-new-textbook.md | Building, registering and protecting a new book site |
| `main` | docs/ai-models.md | Tutor models and retrieval setup; troubleshooting when the chatbot doesn't respond |
| `main` | docs/concept-map-editor.md, docs/tutor-persona-proposal.md | Concept map pipeline contract; proposed tutor personas |
| `main` | medhavy-2.0/README.md | The 2.0 plan (below) |
| `docs/medhavy-2.5-teaching-mcp-2026-11-11` | medhavy-2.5/, incl. 02-mcp-architecture.md | The full 2.5 MCP plan (the copy on main is a placeholder) |
| `development` | docs/development-workflow.md, docs/configuration-reference.md | How to branch and open PRs; env vars, scripts and migrations |

## 5. Medhavy 2.0 (from medhavy-2.0/README.md)

- **What it is:** a planning package, not code or a deployment. It covers a full refactor of Medhavy plus the "1.5" learning features.
- **First priority:** browser authoring, review and publishing, so fellows and scientists can edit text and images, preview, submit for scientific review and see what's published without needing Git. Git stays the versioned backend.
- **Approach:** a shared textbooks monorepo for rendering, components, validation and publishing, while each book keeps its own content, reviewers, release and rollback. Pilot with **quantum** alongside the live cancer book; move cancer only after publishing, review and rollback are proven.
- **1.5 features in scope:** page-aware grounding, student-by-concept mastery, Quiz Me, Case Study, Glimmer, Blueprint (formerly Tic TOC) and seven learning-signal traces, several still undefined.
- **Status labels:** each claim is marked verified source, documented, user requirement, proposed or open.
