# THREE LISTS, ONE QUESTION
### The same person, two doors, two different answers

Single-topic explainer. Source: `medhavi-hub/lib/lti-auth-bridge.ts`,
`lib/lti-v1-oauth.ts`, `lib/lti-user-sync.ts`.

---

## ART DIRECTION

**Script-native brutalism.** Same system as the other reels in this series.

| Role | Value |
|---|---|
| ground | `#0A0A0A` |
| paper | `#F2F0EB` |
| signal | `#E8452C` |
| mute | `#6B6B6B` |

Four colours. Never a fifth.

**Type** — two families only. Display: one grotesk, weight 700+, tracking -2%.
Data/labels: one mono, 400/700.

**Layout** — single column, stacked. Every beat must read at 16:9 and at 9:16
without a second layout.

**Hard rules**

- Hard cuts only. No easing, no fades between states.
- `border-radius: 0`. Boxes drawn as four filled rectangles.
- No screenshots, no logos, no photography. Drawn frames only.
- Role identifiers appear in mono, spelled exactly as the code spells them.
- No student name or identifier ever appears.

---

## SCENES

### B00 — INTRO · title card

> Hi, I am Surya. Our system answers one question: is this person a teacher. It
> answers it in three different places, and they do not agree.

**Shot** — TITLE. "THREE LISTS, ONE QUESTION" flush left; signal rule above;
mono subtitle `THE SAME PERSON, TWO ANSWERS`.

---

### B01 — THE QUESTION

> A launch arrives carrying a list of roles. Somewhere in the code, that list
> becomes one decision about what this person can see. There is an allow list of
> role identifiers that count as running the course, and anything not on it is a
> student.

**Shot** — One mono row in paper: `ROLES IN` . Hard cut. Below, in signal:
`ONE DECISION OUT`.

---

### B02 — THE SECOND COPY

> We support two versions of the launch protocol. When the second one was added,
> it needed the same decision. So the allow list was written again, in the file
> for that path. Two copies, both correct on the day they were written.

**Shot** — Two mute rows: `PATH ONE - A LIST` and `PATH TWO - A LIST`. Hard cut
to one paper row: `BOTH CORRECT. ON DAY ONE.`

---

### B03 — THE THIRD COPY

> Then the user synchronisation code needed it too, and it was written a third
> time. No copy is wrong. Nobody was careless. Each one was written by someone
> solving the problem in front of them.

**Shot** — Three mute rows stacked: `ONE`, `TWO`, `THREE`. Hard cut, all three
turn signal at once.

---

### B04 — WHERE THEY DIVERGED

> Then they drifted, as copies do. Two of them treat an account administrator as
> a teacher. The third promotes that same identifier to a higher tier entirely.
> Two of them accept the plain word teacher as an identifier. The third does
> not, so that person comes out as a student.

**Shot** — One mono row in paper: `administrator`. Below, two rows on hard cuts:
`-> INSTRUCTOR` in mute, `-> ADMIN` in signal. Hard cut, repeat the pattern with
`teacher` resolving to `INSTRUCTOR` and then to `STUDENT`.

---

### B05 — WHAT THAT MEANS FOR A REAL PERSON

> So the answer to what can this person see depends on which door they walked
> through. Same human, same university account, same role in the course. One
> protocol gives them a teacher's view. The other gives them a student's, or
> more.

**Shot** — Two rows, both held: `DOOR ONE -> INSTRUCTOR` in paper,
`DOOR TWO -> SOMETHING ELSE` in signal.

---

### B06 — WHY THIS IS WORSE THAN A BUG

> A bug is wrong in one place and you fix it there. This is three places that
> are each individually defensible, which means a review of any one of them
> passes. Nothing is broken until you read all three side by side, and nothing
> in any file tells you the other two exist.

**Shot** — Three mute rows: `REVIEW ONE - PASSES`, `REVIEW TWO - PASSES`,
`REVIEW THREE - PASSES`. Hard cut to one signal row: `READ ALL THREE`.

---

### B07 — THE FIX

> One of them wins. The other two import it. Not because any copy is better,
> but because a question with one answer should have one implementation. And the
> test for it should state the full table of identifier in, tier out, so the
> next person to add a path has something to call instead of something to copy.

**Shot** — Three rows on hard cuts: `ONE IMPLEMENTATION` in paper,
`TWO IMPORTS` in paper, `ONE TABLE OF TESTS` in signal.

---

### B08 — OUTRO

> Search your own codebase for the same list of strings written twice. If a rule
> about who gets access exists in more than one file, you do not have a rule.
> You have versions of one, and they are already drifting.

**Shot** — Two rows: `ONE QUESTION` in mute, `ONE ANSWER` in signal. Hard cut
to the title restated.

---

## APPENDIX — CLAIMS AND SOURCES

| # | Beat | Claim | Source |
|---|---|---|---|
| 1 | B01 | The launch carries a roles claim resolved against an allow list | `lib/lti-auth-bridge.ts`, `determineUserRole` |
| 2 | B02 | A second allow list exists for the other protocol path | `lib/lti-v1-oauth.ts`, `parseLTIRole` |
| 3 | B03 | A third exists in the user synchronisation path | `lib/lti-user-sync.ts`, `determineRole` |
| 4 | B04 | `administrator` resolves to instructor in two of them and to admin in the third | The sets in each of the three functions |
| 5 | B04 | `teacher` is accepted in two of them and absent from the third | Same |
| 6 | B06 | No file references the others | None of the three imports from the others; each defines its own set literal |

**Scope, stated precisely.** All three lists match on the exact final segment of
a role URN, so none of them is vulnerable to the substring problem covered in an
earlier reel. This is about duplication and drift, not about matching technique.
No privilege escalation was observed; the inconsistency is between two paths,
and the higher-privilege outcome occurs on the path with stronger authentication.

**Invented values: none.** Both identifiers shown are copied from the code.
