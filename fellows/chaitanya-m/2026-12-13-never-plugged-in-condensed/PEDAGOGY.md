# GATE P — Built, Finished, Never Plugged In (condensed cut)

**Reel:** `claude-hai-never-plugged-in-condensed` · ai-explainer (finding video)
**Channel:** claude-hai · @HumanitariansAI · Bella (`af_bella`) · Pragmatist
**Beats:** 13 (B00–B12) · estimated ~2:22
**Reviewer:** Chaitanya (author) · **Date:** 2026-12-13

---

## 1. What this is

The author's **condensed 3-scene, ~220-word script**, built with the mandatory
ai-explainer spine around it. A longer cut of the same finding already exists at
`../claude-hai-built-never-plugged-in/` (3:27, 4 scenes). **Both now exist** — this one
follows the shorter script and reuses the longer one's components unchanged, so the two
are visually identical and only the pacing differs.

Body runs ~1:30 as scripted; the spine's cold open, verdict, handoff and outro bring the
total to ~2:22. Bookends were written tight to honour the condensed intent.

## 2. One finding — the memory half dropped again

The condensed script restores *"I searched for that header. One result… Nothing sends
it."* **Re-verified at build time: false.** `physics-vol-1/lib/memory-client.ts` @
`380f402` calls `/api/memory/stm` and `/api/memory/profile`; cancer and quantum clients
exist; all recorded on `main` since 2026-11-09. The hub-side grep returns 1 only because
the senders live in the textbook repos, which that search cannot see.

Author's decision, made twice on 2026-12-13: drop it. Applied here:

| Script said | This cut |
|---|---|
| "Two boxes had nobody" | **one** box |
| Scene 2 split screen | single pane — the right half is gone |
| "Both finished. Neither connected." | "Finished. Not connected." |
| **Hero shot: door with no corridor** | **cut** — it exists only to carry the memory half |

Verified mechanically: "memory", "two boxes", "both finished", "neither connected",
"door" and "corridor" each appear **0 times** in narration and **0 times** in on-screen
props. (They appear only in `metadata.note`, which is build documentation and never
renders.)

## 3. Deliberately not reinstated

The author's instruction for this cut: *"do not pull either back in from the appendix."*
Both confirmed absent from narration and on-screen copy:

- the textbook's own cookie-keyed local memory (10 turns) — **0**
- the longer diagram-versus-reality framing — Scene 1 stays at the script's condensed
  three sentences in a single beat (B01), rather than the 3:27 cut's two-beat treatment

## 4. Tone — enforced structurally

> *"Report it as a measurement, not a gotcha, or it won't get shared."*

- **B02 comes before B04.** The build quality is established — the gate refusing a bad
  export, "well made" — and the beat's last image is the system *working*.
- **B03 is a success beat.** The file lands exactly where it should. B04's turn lands
  against something that just went right.
- Every absence is predicated of the **result**, never a person.
- **B07 puts the accent on the good news** — "changing it breaks nobody" — not on the
  empty pile.
- **B08 strikes out "delete it" on screen.** The ask is a decision.
- **B09 is the de-escalation** and is not trimmable (§5).

Mechanical check: blame-coded vocabulary appears **twice in the whole script, both inside
B09** — the beat that asks "so was the work wasted?" and answers "No." Person-blaming
constructions: **zero**.

## 5. The closing beat — required, not optional

The author: *"Keep the closing beat intact… Do not cut this for time."* B09 carries it:
the question, the unqualified **"No."**, *"closer to useful than anything unwritten"*, the
review gate as a reusable pattern, the real waste named as a planning error, and the
script's closer — *"check who calls it. Twenty minutes, and it occasionally changes the
plan."*

Not a trim candidate at any runtime, and not a drop candidate for the short.

## 6. The surviving hero shot

**B04, the missing arrow.** The author: *both hero shots land in silence; let each sit a
beat.* With the door cut, this is the one that remains, and it gets the full treatment:

- B03's completed lane carried over whole.
- The gap where the next arrow would be, drawn and never filled.
- After `holdFrom` **every animated value is frozen**; only a cursor blinks.
- **The silence is authored into the audio** — the mp3 is padded ~1.8s and
  `actual_duration_s` updated, so `compile.py`'s conform cannot trim the hold back to the
  two spoken words.

> Known trap, hit on the 3:27 cut: re-running `generate_audio_kokoro.py` flattens the
> padding, and running it on `short/` flattens the **parent** too, because `short/mp3/`
> are symlinks. Re-pad after any audio generation and re-check both sheets.

## 7. The literal search

B05 renders a real terminal: two **code-scoped** commands, verbatim output with file and
line numbers, both counts reading **1**, and a header pinning the claim to
`origin/main @ 8774ac7 · 2026-12-10`. Not stylised into a graphic.

The script asks for "the result count: `1`" on both searches — satisfied here by the two
concept-map searches (one hit for the path, one caller for the writer), without the
dropped memory search.

## 8. Flagged for the reviewer

1. **Runtime ~2:22**, not 1:30 — the script's 1:30 is the *body*; the mandatory spine adds
   the cold open, verdict, handoff and outro. Say if you want the bookends cut further.
2. **The short needs no trimming.** At ~2:22 the source is already under the 180s cap, so
   `shorts.py` should drop nothing. If it tries anyway, that will be flagged in the report
   rather than accepted silently.
3. **Only one hero shot survives**, by consequence of dropping the memory half. B04 keeps
   its authored silence.
4. **No new components.** Every beat reuses `ClaudeHaiPluggedIllu.tsx` from the 3:27 cut
   with new props and durations.

## 9. Full narration, in order

**B00 · ASK** (36) — Hej — this is Bella, for Chaitanya. Before a rewrite, a dull question about our architecture diagram: for each box, who actually calls it today? One box had nobody. That turns out to be good news.

**B01 · THE QUESTION** (29) — Architecture diagrams show what a system is for. I asked a duller question. For each box: who actually calls it — today, in the code? One box had nobody.

**B02 · THE REVIEWER WORKS** (36) **[tone anchor]** — It's our concept map reviewer, and it works. A human checks every proposed idea — accept, rename, or throw out — and it refuses to finish while anything is still pending. That's a real quality gate.

**B03 · IT WRITES** (18) — Then it writes a verified file to storage. That works too. The file lands exactly where it should.

**B04 · THE MISSING ARROW** (2) **[HERO — holds in silence]** — And stops.

**B05 · THE SEARCH** (31) **[literal terminal]** — I searched for anything that reads that folder. The path appears once — inside the function that writes it. And that function has one caller: the export route. Finished. Not connected.

**B06 · THE PROMISE** (31) — We're planning a rewrite, and plans like that always promise to preserve what works. That promise means something specific when things depend on you. It means almost nothing when nothing does.

**B07 · TWO PILES** (33) — Which makes this the cheapest thing in the codebase to change, because changing it breaks nobody. The real risk runs the other way — tiptoeing around a system no one has ever called.

**B08 · THE ASK** (27) — So the ask isn't delete it. It's decide, in writing, whether the rewrite connects it or retires it. Either answer is fine. Drifting into neither is not.

**B09 · WAS THE WORK WASTED** (58) **[closing beat — not trimmable]** — One question always comes up: so was the work wasted? No. It's closer to useful than anything unwritten, and that review gate is a pattern worth reusing. The waste would be planning as if it were already in production. So before you plan around a system, check who calls it. Twenty minutes, and it occasionally changes the plan.

**B10 · VERDICT** (46) — Let's recap with Claude. The concept map reviewer works, gate and all. It writes a verified file, and nothing reads it back. That isn't a failure — it's the cheapest subsystem we have to change. Decide in writing whether the rewrite connects it or retires it.

**B11 · HANDOFF** (62) — Your turn. Take this into Claude: Go through my codebase and tell me, for each subsystem, which other code actually calls it today — not what the architecture diagram says it's for. Show me the search you ran for each one, and flag anything whose only reference is the code that writes it. That last clause is the one that finds things.

**B12 · OUTRO** (10) — Built, Finished, Never Plugged In. For Chaitanya and Humanitarians AI.

**Total:** 419 words · estimated ~141s plus the ~1.8s authored hold ≈ **2:22**.

---

## VERDICT

Reviewed by the author on 2026-12-13 against §9 and the flags in §8. Signed as written —
the ~2:22 runtime stands; the body is the scripted ~1:30 and the mandatory spine accounts
for the rest.

The author also confirmed that the longer 3:27 cut at
`../claude-hai-built-never-plugged-in/` **stays**. Two lengths of the same verified
finding, visually identical because they share components; neither supersedes the other.

VERDICT: PASS
