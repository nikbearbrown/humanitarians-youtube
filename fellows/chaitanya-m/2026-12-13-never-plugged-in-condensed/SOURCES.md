# SOURCES — Built, Finished, Never Plugged In (condensed cut)

**Reel:** `claude-hai-never-plugged-in-condensed` · ai-explainer (finding video)
**Channel:** claude-hai (@HumanitariansAI) · Bella (`af_bella`) · Pragmatist
**Traced:** 2026-12-13 against `origin/main` @ **`8774ac7`** (committed 2026-12-10)

This is the **condensed cut** of the author's 3-scene, ~220-word script. A longer
4-scene cut of the same finding exists at
`../claude-hai-built-never-plugged-in/` (3:27). Both carry the same single finding and
reuse the same components; this one is tighter.

## The finding — re-verified at build time

Re-run against a clean export of `origin/main`, not taken from the script's appendix.

### Nothing reads the verified concept maps · **VERIFIED**

```
$ rg -t ts "concept-maps/verified"
lib/concept-map/s3.ts:166:  const key = `concept-maps/verified/${textbookId}/verified_${timestamp}.json`
```

One hit, and it is the **write**. Corroborated by the module's whole export surface —
`listPipelineRuns`, `fetchPipelineRun`, `writeVerifiedMap`. There is no `readVerifiedMap`,
and the two readers that do exist read *pipeline inputs*, not the verified output.

### `writeVerifiedMap` has exactly one caller · **VERIFIED**

```
$ rg -t ts "writeVerifiedMap"
lib/concept-map/s3.ts:163:export async function writeVerifiedMap(...)
app/api/concept-map/sessions/[id]/export/route.ts:4:import { writeVerifiedMap } from '@/lib/concept-map/s3'
app/api/concept-map/sessions/[id]/export/route.ts:81:    const s3Key = await writeVerifiedMap(session.textbook_id, verifiedMap)
```

`route.ts:81` — the exact line the appendix cites, still correct.

### Export is blocked while any node is pending · **VERIFIED**

`export/route.ts` lines 31–42 return `{ error: 'Export blocked', pending_count }` with a
400, forty lines before the write at line 81. The gate is real and it is first.

## The memory half — dropped, for the second time today

The condensed script restores the claim *"I searched for that header. One result: the
function that checks it. Nothing sends it."* **It is false**, and `main`'s own 2.0 docs
record the senders:

| Source on `main` | What it says |
|---|---|
| `07-…roadmap.md` F05 | "Hub APIs and **cancer/quantum clients exist**. Current physics development **also integrates Hub memory**." |
| `07-…roadmap.md` §7.3 | `physics-vol-1/lib/memory-client.ts` @ `380f402` "implements calls to Hub `/api/memory/stm` and `/api/memory/profile`"; its chat orchestrator "calls fetchStm/fetchProfile and appendStm/upsertProfile"; its chat route reaches that orchestrator |
| `01-current-state.md` §1.1, Tutor row | "…and **Hub memory integration in cancer/quantum**" |

**Why the hub-side grep still returns 1:** the senders live in the *textbook* repositories,
which a search of the hub cannot see. The method was sound for the concept-map finding —
writer and any would-be reader are in the same repo — and could never settle the memory
one.

Author's decision, 2026-12-13, made twice: **drop the memory half.** Consequences for
this cut, all applied:

- Scene 1's *"Two boxes had nobody"* → **one** box.
- Scene 2's split screen → single pane; the right half is gone.
- Scene 3's *"Both finished. Neither connected"* → singular.
- **The door-with-no-corridor hero shot is cut** — it exists only to carry the memory
  half, and there is nothing true left for it to show. The missing-arrow hero survives
  with its authored silence.

## Deliberately not reinstated

The author's instruction for this cut: *"do not pull either back in from the appendix."*
Verified absent from narration and all on-screen copy:

- **the textbook's own cookie-keyed local memory (10 turns)** — 0 references. (It is also
  independently retracted on `main`: §7.3, *"Do not conclude 'SQLite versus Hub' from an
  old file or stale checkout."*)
- **the longer diagram-versus-reality framing** — Scene 1 stays at the script's condensed
  three sentences; the 3:27 cut's two-beat treatment is not carried over.

## On-screen command discipline

The author: show the searches literally, with the result count, *"because the viewer sees
the method instead of trusting the conclusion."*

Both commands rendered are **code-scoped** (`rg -t ts`) with verbatim output, file and
line numbers, and the commit the trace ran against:

> `origin/main @ 8774ac7 · 2026-12-10`

Both return **1** — one hit for the path, one caller for the writer — so the script's
"the result count: `1`" holds for both searches shown, without the memory search.

Code-scoping matters: an unscoped search of the dropped subsystem's header returns 4, not
1 (three of them documentation). Stating an unscoped count as "one result" is precisely
the error that produced the stale finding.

## Tone

> *"Report it as a measurement, not a gotcha, or it won't get shared."*

Enforced structurally — the build quality is established before any absence, every
absence is predicated of the *result* rather than a person, the accent lands on the good
news, and the closing beat answers "was the work wasted?" with "No."

Verified mechanically before delivery: blame-coded vocabulary appears only inside the
closing beat that refutes it; person-blaming constructions are zero.
