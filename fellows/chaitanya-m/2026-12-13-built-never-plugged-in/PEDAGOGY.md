# GATE P — Built, Finished, Never Plugged In

**Reel:** `claude-hai-built-never-plugged-in` · ai-explainer (finding video)
**Channel:** claude-hai · @HumanitariansAI · Bella (`af_bella`) · Pragmatist
**Beats:** 14 (B00–B13) · estimated ~3:20 after the trim pass
**Reviewer:** Chaitanya (author) · **Date:** 2026-12-13

---

## 1. The one idea

**The concept-map review tool is well built, works end to end, writes a verified file —
and nothing reads it. That makes it the cheapest thing in the codebase to change, which
is good news as long as the rewrite plan doesn't treat it as load-bearing.**

## 2. One finding, not two — and why

The script traced two subsystems. **The memory finding did not survive re-tracing** and
has been dropped on the author's instruction (2026-12-13). Cancer and quantum have Hub
memory clients, physics development integrates one, and the "textbook built its own
cookie-keyed store" detail is explicitly retracted by the hub's own 2.0 docs — all on
`main` since 2026-11-09. Full evidence in `SOURCES.md`.

Consequences carried through the whole sheet: Scene 1 and Scene 4 say **one** box, not
two; Scene 3 and its door-with-no-corridor hero shot are cut; the title still works
unchanged. Verified mechanically: the word "memory" appears **zero** times in narration,
and no beat says "two subsystems".

**The surviving finding was re-traced at build time**, not taken from the script —
`origin/main` @ `8774ac7`, 2026-12-10. All four of its checks pass, including the
appendix's exact line reference (`export/route.ts:81`).

## 3. Tone — the author's most emphatic note, enforced structurally

> *"The script should sound like someone reporting a useful measurement, not someone
> catching people out. If it sounds like a gotcha, it won't get shared."*

This is not left to word choice. It is built into the running order:

- **B03 comes before B05.** The build quality is established — the review gate, the
  refusal to export while anything is pending, "built with care" — and the beat's last
  image is the system *working well*. Only then does an absence get mentioned.
- **B04 is a success beat.** The file lands exactly where it should. The turn in B05
  lands against something that just went right.
- **Every absence is predicated of the result**, never of a person: "the reviewed result
  has no audience yet", not "nobody wired it up".
- **B08 puts the terracotta accent on the good news**, not on the absence.
- **B09 strikes out "delete it" on screen.** The recommendation is a decision, and the
  frame says so.
- **B10 is the de-escalation** and is not trimmable (see §5).

Mechanical check: blame-coded vocabulary (wasted, pointless, failed to, should have,
nobody bothered, mistake, oversight, careless, blame, fault) appears **twice in the whole
script, both inside B10** — the beat that asks "was the work wasted?" and answers "No."
Person-blaming constructions ("whoever", "they forgot", "the team didn't"): **zero**.

## 4. The two surviving hero shots

**B05 — the missing arrow.** The author: *"The whole video in one image… Let the silence
sit for a full second."* The beat carries five words of narration and then stops. B04's
completed lane is carried over whole, the gap where the next arrow would be is marked
and never filled, and nothing moves.

> **The silence is authored into the master clock, not left to the edit.** After audio
> generation, B05's mp3 is padded with ~1.6s of trailing room and its
> `actual_duration_s` updated to match, so the hold survives `compile.py`'s conform
> instead of being trimmed to the narration. This is the one place in the series where a
> beat is deliberately longer than its words.

**B08 — the two piles.** *"Make the size difference obvious at a glance."* 18 items with
dense inbound arrows against 1 with none. With the memory finding dropped the right pile
holds a single item, which makes the imbalance starker than the script's version, not
weaker.

## 5. The closing Q&A — required, not optional

The author flagged the likely question and asked for the answer ready. B10 carries it
verbatim in substance: *"so was the work wasted? No. It's closer to useful than anything
not yet written, and that review gate is a pattern worth reusing whatever happens to the
rest."* Then the script's own closer: *"check who calls it. It takes twenty minutes, and
it occasionally changes the plan."*

This beat is what stops the video reading as a gotcha. It is not a trim candidate at any
runtime, and it is not a drop candidate for the short.

## 6. The literal search

The author: *"The search results are worth showing literally… more persuasive than any
diagram, because the viewer can see the method rather than trust the conclusion."*

B06 renders a real terminal, not a stylised graphic: two **code-scoped** commands and
their verbatim output, file and line numbers intact, plus the commit the trace ran
against. Code-scoped matters — an unscoped search for the other subsystem's header
returns 4 hits, not 1, and stating an unscoped count as "one result" is precisely the
error that produced the stale finding. See `SOURCES.md`.

## 7. Flagged for the reviewer

1. **Brand.** The script's production notes ask for "brutalist, black on off-white, one
   red accent, thick borders, monospace for quoted code". You asked for the default
   fidelity brand, which is cream `#FAF9F5`, warm ink `#3D3929`, one terracotta accent,
   mono for terminal lines. These agree in substance; the fidelity palette is used.
2. **Runtime ~3:48**, in line with the last two reels. If you want it tighter the order
   of sacrifice is B07, then B09's budget aside, then the handoff discussion. **B03, B05
   and B10 are not on that list** — they are the tone anchors and the hero shot.
3. **Ten new Remotion components** are specified and don't exist yet. Bookends reuse the
   existing `haiKit` wrappers with their preroll.
4. **B02's caller counts (4, 7, 2, 6)** for the non-finding boxes are illustrative of a
   trace having been done, not published figures. Only the **0** is a verified claim.
   The on-screen note says "counts are from the source trace, not from the diagram". Say
   if you'd rather show only the zero.

## 8. Full narration, in order

**B00 · ASK** (42) — Hola — this is Bella, for Chaitanya. Before a big rewrite, someone asked a dull question about our architecture diagram: for each of these boxes, who actually calls it? Not who's supposed to. One box had nobody. Here's what that's worth knowing.

**B01 · THE DIAGRAM** (33) — Every project has a diagram like this. Boxes for the parts, arrows for how they connect. Clean, confident, convincing. And diagrams are drawn from intention — they show what a system is for.

**B02 · THE DULLER QUESTION** (43) — I went through ours asking a duller question. For each of these boxes: who actually calls it? Not who's supposed to — who does, today, in the code on the main branch. Most of them answered straight away. One of them had nobody.

**B03 · THE TOOL WORKS** (62) **[tone anchor]** — It's our concept map review tool, and it works. Properly. A pipeline proposes the key ideas in a textbook, and a human reviews every single one — accept, rename, or throw out. You can't finish until every item has been looked at. It refuses to export while anything is still pending. That's a real quality gate, and it was built with care.

**B04 · IT WRITES** (30) — Every item gets looked at, the gate opens, and at the end it writes a verified file to storage. That part works too. The file lands exactly where it should.

**B05 · THE MISSING ARROW** (5) **[HERO 1 — hold the silence]** — And that's where it stops.

**B06 · THE SEARCH** (52) **[literal terminal]** — I searched the whole codebase for anything that reads that folder back. The path appears exactly once — inside the function that writes it. And the function that writes it has one caller: the export route, line eighty-one. Nothing reads it. The reviewing is real. The reviewed result has no audience yet.

**B07 · WHY IT MATTERS** (45) — We're planning a large rewrite, and plans like that always carry a line about preserving what works. Here's why this matters. Preserve existing behaviour means something very specific when things depend on you — you can't break them. It means almost nothing when nothing does.

**B08 · TWO PILES** (57) **[HERO 2 — imbalance at a glance]** — So here's the useful way to hold it. Most of the codebase is in use, and changing it means not breaking the things that depend on it. This one subsystem has no callers at all — which makes it the cheapest thing in the entire codebase to change, because changing it breaks nobody. That's genuinely good news.

**B09 · THE RECOMMENDATION** (69) — The risk runs the other way: treating it as load-bearing. Writing a plan that tiptoes around a system no one has ever called. Budgeting weeks to protect behaviour that has never run in anger. So the recommendation isn't delete it. It's decide — deliberately, and in writing — whether the rewrite connects it or retires it. Either answer is fine. Drifting into a third year of neither is not.

**B10 · WAS THE WORK WASTED** (81) **[de-escalation — not trimmable]** — One question always comes up here: so was the work wasted? No. It's closer to useful than anything not yet written, and that review gate is a pattern worth reusing whatever happens to the rest. Teams build ahead of demand all the time, and that's often exactly right. The waste would be planning as if it were already in production. So before you plan around a system, check who calls it. It takes twenty minutes, and it occasionally changes the plan.

**B11 · VERDICT** (62) — Let's recap with Claude. The concept map review tool works, and it was built well. It writes a verified file to storage, and nothing in the codebase reads that file back. That isn't a failure — it makes it the cheapest subsystem we have to change. The job now is to decide, in writing, whether the rewrite connects it or retires it.

**B12 · HANDOFF** (91) — Your turn. Take this into Claude: Go through my codebase box by box and tell me, for each subsystem, which other code actually calls it today — not what the docs or the architecture diagram say it's for. Show me the search you ran for each one so I can check the method, and flag anything whose only reference is the code that writes it. That last clause is the one that finds things. A system with exactly one mention, inside its own writer, is a system with no audience yet.

**B13 · OUTRO** (10) — Built, Finished, Never Plugged In. For Chaitanya and Humanitarians AI.

**Total:** 682 words · estimated ~229s (~3:48). Real durations replace this at audio lock,
plus B05's authored hold.

---

## VERDICT

Reviewed by the author on 2026-12-13 against §8 and the flags in §7. Signed with two
instructions, both applied:

> *"PASS, but trim to ~3:15"* — B07, B09's budget aside and the handoff discussion were
> cut first, in the stated order, then every other non-protected beat was re-cut lightly.
> **B03, B05 and B10 are untouched, word for word** — the tone anchor, the hero hold and
> the de-escalation. Lands at ~3:20.

> *B02: show only the zero* — boxes that do have callers now render a tick rather than an
> unverified number, so nothing on screen is a figure that was not counted. The one
> number in the frame is the one the trace established.

VERDICT: PASS
