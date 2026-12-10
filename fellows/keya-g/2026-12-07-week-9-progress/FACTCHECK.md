# FACTCHECK — Week 9 Progress

Narration is `SCRIPT.md` verbatim. This check changed nothing in the script and added no claim or source. Process claims
were checked against the sources in your notes only: the Week 9 explainer folder (`SCRIPT.md`, `FACTCHECK.md`,
`FRICTIONAL.md`, plus its `scenes.py` for the on-screen label) and the Week 8 presentation folder (`README.md`,
`FRICTIONAL.md`, `slides.html`), then the Week 9 presentation folder (same three files) once you had made it. No web page was fetched. Those files were drafted with Claude, so they are a record of
the work and not an independent source. The payment claims themselves are checked in the explainer's `FACTCHECK.md` and
were not checked again.

**Verdicts:** SUPPORTED (a file says it) · SIMPLIFIED (true in outline; the row says what is looser) ·
FLAG (the line says more than the files, or the files disagree; your decision) · EXEMPT (your own experience or view) ·
PROCESS (a statement about this video).

**Tally (27 claims):** 10 SUPPORTED · 2 SIMPLIFIED · 0 FLAG · 13 EXEMPT · 2 PROCESS.

## Open items for you

None.

## Resolved by your edits

- B05 no longer says "This week … I started our new weekly reports", so it no longer places the first report, which
  covers Week 8, in this week.
- "Each week now has its own presentation folder" (row 23) is no longer flagged: you made the Week 9 presentation folder
  and named the Week 8 one to match.
- B05 now says "Every week, I join" the meetings: a routine, so it no longer says this week's Thursday meeting has
  already happened.

## Claims by beat

| # | Beat (script section) | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | B00 (1) | "this is my week nine progress update for the Brutalist project" | SUPPORTED | Explainer `SCRIPT.md` header says Week 9; its `FRICTIONAL.md` says it counts toward Week 9. |
| 2 | B00 (1) | "where I'm learning film as code" | EXEMPT | Your own account. |
| 3 | B00 (1) | "The voice you're hearing is an AI voice reading my script." | PROCESS | True: Kokoro `af_bella`. Required disclosure. |
| 4 | B01 (2) | "a topic I couldn't settle on. I picked one, then another" | EXEMPT | Your experience. The explainer's `FRICTIONAL.md` records a first pick and a later change. |
| 5 | B01 (2) | "but none of them connected" | EXEMPT | Your view. |
| 6 | B01 (2) | "Some were already done by other fellows" | EXEMPT | Your experience. The log lists several taken ideas. |
| 7 | B01 (2) | "some felt too close to my own earlier videos" | EXEMPT | Your view. The log gives the RPA idea as an example. |
| 8 | B01 (2) | "I want to choose something that interests me, and that connects to AI or STEM." | EXEMPT | What you want from a topic. |
| 9 | B01 (2) | "So I kept re-choosing until one felt right." | EXEMPT | Your experience. |
| 10 | B02 (3) | "I landed on What Happens When You Tap Pay Twice?" | SUPPORTED | Explainer `SCRIPT.md` title and `FRICTIONAL.md`. |
| 11 | B02 (3) | It came from your life: the Green Line, two touches, paid once. | EXEMPT | Your experience. Nothing about the fare system is claimed or drawn. |
| 12 | B03 (4) | "I read the payment docs from Stripe, Square and PayPal" | SUPPORTED | Explainer `FRICTIONAL.md`, the entry on reading the payment docs; the pages are in `SCRIPT.md` sources. |
| 13 | B03 (4) | "and other websites" | EXEMPT | Your statement about your reading, as your notes say. |
| 14 | B03 (4) | "to see how they stop a payment from going through twice" | SUPPORTED | Same log entry: how a retried payment is handled. |
| 15 | B03 (4) | "They all use the same idea: a unique key that tells the server it's the same payment." | SIMPLIFIED | Explainer `FACTCHECK.md` rows 6 and 21: all three describe it. PayPal calls it a request ID and notes that not all its APIs support it. It works only when the retry carries the same key. |
| 16 | B04 (5) | "None of my sources explained how the T's system caught my second tap." | SUPPORTED | Explainer `SCRIPT.md` notes and `FACTCHECK.md` row 2: no listed source covers it. |
| 17 | B04 (5) | "So the video says I don't know" | SUPPORTED | Explainer beat 2: "I don't know exactly how the T's system caught it". |
| 18 | B04 (5) | "and shows 'how: unknown' on screen." | SUPPORTED | The label is in the explainer's `scenes.py` and listed in its `FACTCHECK.md`. |
| 19 | B04 (5) | The fact check caught "can't", and you changed it. | SUPPORTED | Explainer `FRICTIONAL.md` and `FACTCHECK.md` "Resolved by your edits": the line is now "Servers don't keep every key forever". |
| 20 | B04 (5) | The fact check caught "after 24 hours", and you changed it. | SIMPLIFIED | Both files record the change to "after at least 24 hours". Neither quotes the old wording; "after 24 hours" comes from your notes. |
| 21 | B05 (6) | "Every week, I join our Monday and Thursday fellow meetings." | EXEMPT | Your statement, as your notes say. |
| 22 | B05 (6) | "And I started our new weekly reports, with dated logs and links to the exact work." | SUPPORTED | The Week 8 presentation folder has the first report, a dated log and links to the work; its log calls it the first dated weekly report. |
| 23 | B05 (6) | "Each week now has its own presentation folder too, with a slide deck" | SUPPORTED | The Week 8 and Week 9 presentation folders each have a report and `slides.html`. |
| 24 | B05 (6) | "so my work is ready to present." | EXEMPT | Your purpose. The Week 8 report says that deck was not yet presented. |
| 25 | B06 (7) | "Choosing a topic was harder than making the video." | EXEMPT | Your view. |
| 26 | B06 (7) | "a topic is ready when it's new for me, nobody else has done it, and I can check every line." | EXEMPT | Your view. The explainer's `FRICTIONAL.md` records the same lesson. |
| 27 | BOUT (8) | "Week 9 Progress. Built with Claude, for Humanitarians AI." | PROCESS | Describes this video. |

## Pronunciation (not a fact)

`metadata.pronounce` has Keya, plus `read` so that "Then I read" is said in the past tense. The narration text is
unchanged. See `PROMPTS.md`.

## Visuals

Drawn shapes only. No company or MBTA logos, no real app screenshots, no photos or person icons. Stripe, Square and
PayPal are plain text. The opening composer is a drawn template, and the outro carries the Humanitarians AI mark, as in
Week 8. You decided the mark stays: "no company logos" means other companies. See `SHOTLIST.md`.

On-screen words are taken from the narration, shortened or reworded in places, and add no new claim or figure. Added
labels: the scene headers, "1st touch", "2nd touch", "the payment docs", "how do they stop a second payment?",
"payment", "payment, again", "server", "my sources", "my video", "how my second tap was caught: not explained",
"fellow meetings", "weekly report", "which was harder?". "don't keep every key forever" and "at least 24 hours"
are the corrected wordings from your notes (the second drops the word "after", as you asked). Dots, cards, lines and links are drawings, not counts.
