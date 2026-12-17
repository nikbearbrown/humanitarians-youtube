# FACTCHECK — runway-risk-scorer-week-5

Status: **GATE F OPEN — pending author sign-off (2026-09-15).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration), not
against the underlying repository. Read the verdict key before trusting a row.

**This reel asserts no external-world facts, and is the first in the series to say
so on screen.** B04's "Did NOT test" section explicitly disclaims real-company
data and predictive validity — which retroactively closes two notes raised
against week 4 (its synthetic fixtures reading as real companies, and its
unsourced "quiet is often the first warning sign" line). Every claim here is
either (a) a first-person attestation about the author's own repository, or (b) an
on-screen consistency claim checkable mechanically — including against the four
sibling reels in this library.

Because this is the finale, the cross-reel arithmetic is checkable end to end.
**It holds** — see rows 9–14. The gaps are about what the reel *shows*, not what
it counts.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked mechanically against the beat sheet, or against a sibling reel's sheet in the same library. Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own code/process/repo. **Outside Claude's verification** — only the author can confirm. Not independently checked. |
| 📝 NOTE | Holds, but with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | "This is week five — the honest handoff" | ✅ VERIFIED | `metadata.slug` = `runway-risk-scorer-week-5`; `series` = "Weekly Progress"; B00 `topic` "WEEK 5 · ATTESTATION & PR"; `metadata.title` = B00 `segment` = "The Honest Handoff" |
| 2 | B00 | Greeting "Hello Amruta" | ✅ VERIFIED | `metadata.hello` = "Hello Amruta"; B00 prop `greeting` matches; BOUT closes "Hello Amruta, signing off" — the sign-off variant is appropriate for a finale |
| 3 | B00 | "For five weeks I built a runway-risk scorer…" | 📝 NOTE | The arc is accurate but the count is the author's own. This library holds **four** numbered episodes (weeks 2–5) plus the unnumbered `runway-risk-scorer` reel (2026-08-22) — **there is no week-1 reel.** Week 2's own B00 refers back to "last week I had a rough script", so week 1 exists as work, not as an artifact here. Nothing is false; just unverifiable from the library |
| 4 | B00 | "I wrote down exactly what I did NOT test" | ✅ VERIFIED | B04 is that section, on screen, with four items. The reel delivers what the cold open promises |
| 5 | B00 / BVDT | **"Then: open a pull request to hand it off" / "Delivered via pull request"** | 📝 NOTE | **The load-bearing row.** The PR is asserted three times — B00 output line 3, BVDT line 4, and `metadata.description` — and the episode's own `topic` is "ATTESTATION & PR". **No beat shows it.** All nine beats are the three composer beats, the three `ATTESTATION.md` sections, the verdict, the handoff and the outro. So half the title has no beat, and the delivery the finale rests on is the one thing not evidenced — in the series whose recurring doctrine is that a claim needs evidence. A single `ClaudeCodeBeat` showing the PR (title, diff stat, "Merged") would close it |
| 6 | B01 | "A handoff that only lists successes isn't honest. It's a sales pitch" | ✅ VERIFIED | Editorial claim, asserts no external fact. B01 props output line 4 matches in substance |
| 7 | B02 | The attestation has three sections: Tested / Did NOT test / Broke and fixed | ✅ VERIFIED | B02 `command` = `# ATTESTATION.md — Tested / Did-not-test / Broke-and-fixed`; B03, B04, B05 titles deliver exactly those three, in that order. Ask and artifact match |
| 8 | B03 | "the pipeline runs end to end on the sample set" — 4 companies, clean exit | ✅ VERIFIED | B03 code verbatim `end-to-end sample run: 4 companies, clean exit`. **Cross-reel:** week 4's B03 pre-registration table lists exactly four companies (`harbor-ai`, `lumen-labs`, `vela-systems`, `orphan-co`). The count matches the sample set the series actually used |
| 9 | B03 | "all **seven** metrics compute with their sources cited" | ✅ VERIFIED | **The series arithmetic closes.** Week 3's spec header (B04) read `# 5 metrics defined · human gate · provenance rule`; the unnumbered `runway-risk-scorer` reel describes "five funding-risk metrics"; week 4 added exactly two (trailing-window activity + signal-velocity delta). 5 + 2 = **7**. Three episodes apart, the count is consistent |
| 10 | B03 | Each metric cites its source — tagged `(P3)` | ✅ VERIFIED | B03 code `(P3)`. Matches week 3's spec header "provenance rule". The principle tags are used consistently across the series |
| 11 | B03 | "unvalidated signals get dropped" — tagged `(P2)` | ✅ VERIFIED | **Cross-reel, three episodes:** week 2's B03 code (`elif not is_validated(s): unvalidated.append(s)  # dropped, not flagged`), week 4's B04 (`unvalidated signal -> dropped (P2)`), and here. Same behaviour, same tag |
| 12 | B03 | "the tool halts at the human gate" — tagged `(P1)` | ✅ VERIFIED | **Cross-reel:** week 2's B04 shows `--- HUMAN GATE (P1) ---` and `"gate": "HALT-AWAITING-HUMAN"`; the unnumbered reel is titled on this behaviour ("The Scorer That Won't Score You"). Consistent tag and behaviour |
| 13 | B03 | "break tests pass seven out of seven" | ✅ VERIFIED | B03 code `break tests: 7/7 pass`. **Cross-reel exact:** week 4's B04 board footers `PASSED 7   FAILED 0` over exactly seven listed tests |
| 14 | B03 | "freshness audit runs: flags 5 stale, 0 hard problems" | ✅ VERIFIED | B03 code verbatim. **Cross-reel exact:** week 4's B05 audit output `Stale (older than 365d): 5 signals flagged` and `Hard problems: 0`. (Week 4 also reported `Unvalidated (excluded): 1`, not carried into this summary — an omission, not a discrepancy) |
| 15 | B03 | "If it's listed here, I ran it and watched it work" | ⚠️ AUTHOR-ATTESTED | Inherent to the artifact: an attestation is a sworn first-person record. Every line of B03 is internally consistent with weeks 2–4, which is the strongest check available from here, but only the author can confirm the runs happened |
| 16 | B04 | "I have not run this on real companies, only sample data" | ✅ VERIFIED | B04 code `live / real company data — sample only`. **This is the row that retroactively vindicates the series' fixture data.** Week 4's factcheck flagged that `harbor-ai` / `lumen-labs` / `vela-systems` / `orphan-co` read as plausible real startups; this beat states on screen that they were never real. Good practice, and it belongs in the description too |
| 17 | B04 | "I did not prove the metrics actually predict runway in the real world" | ✅ VERIFIED | B04 code: `whether the metrics truly predict runway (it's a first-pass filter, not a validated model)`. **Also closes week 4's row 11** — the one unsourced empirical claim in that episode ("quiet is often the first warning sign") is now explicitly scoped as unvalidated |
| 18 | B04 | "no second person independently reviewed it — I cleared my own gate, solo" | ✅ VERIFIED | B04 code: `independent review — cleared solo, as acting reviewer`. Spoken and shown match. 📝 Worth noting what this admits: the series' P1 human gate (weeks 2–5) was satisfied by the tool's own author. The control functioned exactly as designed — and the reel is candid that its independence was nil. That candour is the episode's thesis working, but a reader should not take "halts at a human gate" as third-party review |
| 19 | B04 | The section's items | 📝 NOTE | The pane lists **four** items; narration names three (real data, predictive validity, independent review) and omits `behavior at scale`. Not contradictory — the same excerpt-vs-count pattern noted in week 3 (row 14) and week 4 (row 19) — but a four-item pane read as three leaves the least-obvious limit unspoken |
| 20 | B05 | "a malformed date crashed the scorer. My own break tests caught it. I fixed it with a safe date parser" | ✅ VERIFIED | **Cross-reel exact:** week 4's B04 board carries `PASS  malformed date -> scoring does not crash  # <- was FAIL` and the comment `fix: safe_date() returns None instead of throwing`; week 4's B05 shows the `safe_date()` body. This week's B05 restates it faithfully. The one bug in the series' Broke-and-fixed record is the one the series actually showed |
| 21 | B05 | "**Early on**, a malformed date crashed the scorer" | 📝 NOTE | Imprecise. The crash was found in **week 4 of 5** — the second-to-last episode, not early. Reads fine as "early in the testing", but this series' brand is precision about its own history. "During the break tests" would be exact |
| 22 | B05 | The Broke-and-fixed section "has a real entry, not a made-up one" | 📝 NOTE | True and verifiable (row 20). But it is the **only** entry across five weeks of work, in a section the reel introduces by contrasting it with a highlight reel. Nothing is overstated — the narration says "a real entry", singular — yet a reader may reasonably expect more from five weeks. If other failures were fixed and went unrecorded, the attestation is incomplete by its own standard |
| 23 | BVDT | The first three artifact lines restate claims made earlier in the reel | ✅ VERIFIED | Line 1 ↔ B02/B03/B04/B05; line 2 ↔ B04; line 3 ↔ B05. No new claim in those three (line 4 is row 5) |
| 24 | BVDT / BOUT | The project is "delivered" / "done" | 📝 NOTE | **The status thread ends without a label.** Weeks 2–4 tracked a machine-readable status on screen: `SPECIFIED` (week 2 B05), `DRAFT` / `todos_open: 5` (week 3 B04), then `RUNNABLE-SAMPLE` asserted in week 4's BVDT with no header shown. Week 5 shows **no status header at all** and closes on the words "delivered" and "done". So the series that taught "the status label is a claim, and a claim needs evidence" (week 3 B05) finishes without stating its final claim — and week 4's unevidenced `RUNNABLE-SAMPLE` is left unresolved. With row 5, the finale asserts completion twice over without either artifact the series trained the viewer to demand |
| 25 | BHTF | Handoff asks the viewer to add one "did not test" sentence to their next handoff | ✅ VERIFIED | Generic, actionable, mirrors B04 exactly. Asserts no fact. Consistent with B01's framing |
| 26 | BOUT | "That's the runway-risk scorer, delivered… signing off" — no next-week promise | ✅ VERIFIED | Appropriate for a finale, and consistent with the library: there is no `runway-risk-scorer-week-6`. Weeks 3 and 4 both promised a next episode and both kept it (week 4 and week 5 respectively); this one correctly promises nothing |
| 27 | BOUT | Title / handle / subline | ✅ VERIFIED | `title` "The Honest Handoff" = `metadata.title` = B00 `segment`; `handle` `@HumanitariansAI` = `metadata.channel`; `subline` "week 5: attestation & delivery" tracks B00's `topic` "ATTESTATION & PR" ("delivery" for "PR" is a faithful gloss) |
| 28 | meta | `metadata.date` = 2026-09-11 | 📝 NOTE | **A week is missing from a weekly series.** Weeks 2→3→4 are each exactly +7 days (2026-08-14, 08-21, 08-28); week 5 is **+14** from week 4, with no episode covering the week of 2026-09-04. The filing offset also changes: weeks 2–4 each carry a source report dated one week after the week covered (e.g. week 4's `Mycroft_Amruta_Naik_09-04-2026.mp4`), while this folder's report is `Mycroft_Amruta_Naik_09-12-2026.mp4` — one *day* after. Neither is a claim the reel makes, but `series: Weekly Progress` invites the question |

## Author sign-off required

Row **15** is the only pure attestation row — the Tested section is a sworn
first-person record. It is internally consistent with weeks 2–4 on every
checkable number (rows 8–14), which is the strongest verification available from
here.

**Rows 5 and 24 are the load-bearing pair, and they are the same gap twice.** The
finale asserts delivery ("via pull request", "delivered", "done") without showing
the PR, and ends the series' status-label thread without stating a final label —
in the series that spent week 3 teaching that a status is a claim requiring
evidence and week 4 claiming `RUNNABLE-SAMPLE` without showing a header. One beat
displaying the merged PR, with the updated spec header in frame, would close both
rows and retire week 4's row 25 at the same time.

Row **18** is not an error and needs no fix — but a reader should understand that
the P1 human gate, across all five weeks, was cleared by the tool's own author.
The reel says so plainly, which is the episode working as intended.

Rows **3, 19, 21, 22 and 28** are precision notes, not errors.

**Credit where it is due:** rows 9–14 show the series' numbers closing exactly
across three separate episodes (5 + 2 = 7 metrics, 7/7 break tests, 5 stale
signals, 4 sample companies, consistent P1/P2/P3 tags), and rows 16–17 retire two
notes raised against week 4. This is the most internally consistent reel of the
five.

To close this gate, replace the Status line above with
`**GATE F CLOSED — <date>.**` once those rows are confirmed.
