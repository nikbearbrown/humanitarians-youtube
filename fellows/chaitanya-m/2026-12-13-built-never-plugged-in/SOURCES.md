# SOURCES — Built, Finished, Never Plugged In

**Reel:** `claude-hai-built-never-plugged-in` · ai-explainer (finding video)
**Channel:** claude-hai (@HumanitariansAI) · Bella (`af_bella`) · Pragmatist
**Traced:** 2026-12-13 against `origin/main` @ **`8774ac7`** (committed 2026-12-10)

Every check below was re-run at build time against a clean export of `origin/main`,
not taken from the script. The script's own trace predates this by roughly two months,
and one of its two findings did not survive that gap — see *The dropped finding*.

## The finding the video makes — all checks pass

### 1. Nothing reads the verified concept maps · **VERIFIED**

```
$ rg -t ts "concept-maps/verified"
lib/concept-map/s3.ts:166:  const key = `concept-maps/verified/${textbookId}/verified_${timestamp}.json`
```

One hit, and it is the **write** — the key being constructed inside `writeVerifiedMap`.
No read of that prefix exists anywhere in the TypeScript sources.

Corroborated by the module's full export surface:

```
$ rg -n "^export (async )?function" lib/concept-map/s3.ts
105:export async function listPipelineRuns(...)
139:export async function fetchPipelineRun(...)
163:export async function writeVerifiedMap(...)
```

Two readers and one writer — and both readers are for *pipeline* inputs, not for the
verified output. There is no `readVerifiedMap`.

### 2. `writeVerifiedMap` has exactly one caller · **VERIFIED**

```
$ rg -t ts "writeVerifiedMap"
lib/concept-map/s3.ts:163:export async function writeVerifiedMap(...)
app/api/concept-map/sessions/[id]/export/route.ts:4:import { writeVerifiedMap } from '@/lib/concept-map/s3'
app/api/concept-map/sessions/[id]/export/route.ts:81:    const s3Key = await writeVerifiedMap(session.textbook_id, verifiedMap)
```

Line 81 of the export route — the exact line the script's appendix cites, still correct.
`VerifiedConceptMap` is imported by exactly three files: `lib/concept-map/s3.ts`,
`types/concept-map.ts` (its own type file), and that route.

### 3. Export is blocked while any node is pending · **VERIFIED**

`app/api/concept-map/sessions/[id]/export/route.ts`, lines 31–42 — before anything is
written:

```ts
const { count: pendingCount, error: pendingError } = await getSupabase()
  .from('concept_map_nodes')
  .select('*', { count: 'exact', head: true })
  .eq('session_id', sessionId)
  .eq('review_status', 'pending')

if (pendingError) throw pendingError
if ((pendingCount ?? 0) > 0) {
  return NextResponse.json(
    { error: 'Export blocked', pending_count: pendingCount ?? 0 },
    { status: 400 }
  )
}
```

The write at line 81 is 40 lines further down. The gate is real and it is first.

### 4. The review tool is well built · **VERIFIED, and said on camera**

The 2.0 feature register (F07) records "import/review/export routes, nodes, review
states and book-scoped reviewer permissions", and lists integration with later learning
evidence as *future* work — consistent with "the reviewing is real, the reviewed result
has no audience yet". The narration credits the engineering explicitly; see the tone
note below.

## The dropped finding — why this is a one-subsystem video

The script's Scene 3 claimed the memory API has no callers: *"Nothing sends it. Not one
textbook calls either endpoint."* **That is no longer true**, and the hub's own 2.0
documentation on `main` records the change (landed 2026-11-09, commit `c7b8e66`):

| Source on `main` | What it says |
|---|---|
| `07-full-scope-and-feature-roadmap.md` F05 | "Hub APIs and **cancer/quantum clients exist**. Current physics development **also integrates Hub memory**." |
| `07-…` §7.3 *Physics memory correction* | links `physics-vol-1/lib/memory-client.ts` @ `380f402`, which "implements calls to Hub `/api/memory/stm` and `/api/memory/profile`" |
| `06-decisions-and-evidence.md` | "Old physics checkout did not demonstrate Hub memory \| Current remote development contains wired Hub-memory calls" |
| `01-current-state.md` §1.1 (Tutor row) | "…and **Hub memory integration in cancer/quantum**" |

The script's supporting detail — *"one of the textbooks built its own memory, keyed on a
browser cookie, capped at ten turns"* — is **explicitly retracted** by §7.3: *"Do not
conclude 'SQLite versus Hub' from an old file or stale checkout."*

**Why the original trace reached the wrong conclusion:** searching the hub for
`x-memory-api-secret` finds no sender because *senders live in the textbook repositories*,
which that search cannot see. The method was sound for the concept-map finding, where
both the writer and any would-be reader are in the same repo. It could not settle the
memory question.

Author's decision (2026-12-13): **drop the memory finding entirely** rather than reframe
it. Scenes 1 and 4 are rewritten from "two of the boxes" to one. Scene 3 and its
door-with-no-corridor hero shot are cut.

## Two corrections to the script's appendix

1. **`x-memory-api-secret` returns 4 hits, not 1**, on a plain search of `main` —
   `DEVELOPER.md:378`, `docs/creating-a-new-textbook.md:87`,
   `docs/handoff/05-troubleshooting-security.md:12`, and `lib/memory-api-auth.ts:7`.
   Only the last is code. Moot for this cut (the scene is dropped), but recorded because
   it is the same class of error: an unscoped count stated as "one result".
2. **`medhavy-2.0/01-current-state.md` §1.1.1 does not exist** and never has on `main`
   (`git log -S "1.1.1"` returns nothing for that file). The document runs §1.1–§1.8.
   The narration therefore does not cite a section number.

## On-screen command discipline

The script's production notes insist the search be shown literally, because the viewer
can then check the method rather than trust the conclusion. Both commands rendered on
screen are **code-scoped** (`rg -t ts`) and their output is the real output captured
above, verbatim, including file and line numbers. The frame also carries the commit the
trace was run against, so the claim is time-stamped rather than open-ended:

> `origin/main @ 8774ac7 · 2026-12-10`

## Tone (the author's most emphatic production note)

> *"Nothing here is a criticism of whoever wrote these systems… The script should sound
> like someone reporting a useful measurement, not someone catching people out."*

Enforced in the narration:

- B03 credits the build quality before any absence is mentioned, in the script's own
  terms — the review gate is better engineering than plenty of things that do have
  callers.
- The absence is always stated about the *result* ("has no audience yet"), never about
  a person. No sentence names, implies, or blames an author.
- B10 keeps the de-escalation the author asked for: *was the work wasted? No.*
- The recommendation is "decide, in writing" — never "delete".

Verified mechanically before delivery: no blame-coded vocabulary (wasted, pointless,
nobody bothered, failed to, should have, mistake, waste of time) appears in any
narration line except inside the Q&A beat that explicitly refutes it.
