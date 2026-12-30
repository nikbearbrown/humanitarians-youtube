# FACTCHECK — Week 11 Progress

Narration is `SCRIPT.md` verbatim. This check changed nothing in the script and added no claim or source. Process claims
were checked against the notes at the bottom of your script and the Week 11 explainer folder
(`2026-12-21-how-my-phone-authenticator-makes-a-new-code`: `SCRIPT.md`, `FACTCHECK.md`, `beat_sheet.json`,
`vertical/beat_sheet.json`). No web page was fetched. Those files were drafted with Claude, so they are a record of the
work and not an independent source. The authenticator claims themselves are checked in the explainer's `FACTCHECK.md` and
were not checked again against the web.

**Verdicts:** SUPPORTED (a file says it) · SIMPLIFIED (true in outline; the row says what is looser) ·
FLAG (the line says more than the files; your decision) · EXEMPT (your own experience or view) ·
PROCESS (a statement about this video).

**Tally (27 claims):** 8 SUPPORTED · 4 SIMPLIFIED · 0 FLAG · 10 EXEMPT · 5 PROCESS.

## Open items for you

None. The two wording changes you made after the first check ("the standard behind these codes" and "all the time") are rechecked in rows 7, 10 and 23.

## Claims by beat

| # | Beat (script section) | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | B00 (1) | "this is my week eleven progress update for the Brutalist project" | SUPPORTED | Explainer `SCRIPT.md` header says Week 11. |
| 2 | B00 (1) | "where I'm learning film as code" | EXEMPT | Your own account, as in Week 10. |
| 3 | B00 (1) | "The voice you're hearing is an AI voice reading my script." | PROCESS | True: Kokoro `af_bella`. |
| 4 | B01 (2) | "choosing a topic took several rounds" | EXEMPT | Your experience, as your notes say. |
| 5 | B01 (2) | "Some ideas were already done by other fellows, and some didn't feel right." | EXEMPT | Your check of the other fellows' folders while choosing, as your notes say. I did not search the folders. |
| 6 | B01 (2) | "I set a clear rule for myself: tech or AI topics only." | EXEMPT | Your own rule, as your notes say. |
| 7 | B01 (2) | "That led me to something I use all the time: the authenticator app on my phone." | EXEMPT | Your experience. Explainer beat 2 says GitHub only sometimes asks for a code; "all the time" is about the app in general and no file contradicts it. The topic itself is the explainer's title. |
| 8 | B02 (3) | "I read Google's and Microsoft's help pages for their authenticator apps" | SUPPORTED | Explainer `SCRIPT.md` sources: Google Authenticator help and Time sync help, and Microsoft Authenticator FAQs. |
| 9 | B02 (3) | "GitHub's docs" | SUPPORTED | Explainer sources: GitHub Docs, "Configuring two-factor authentication". |
| 10 | B02 (3) | "and TOTP, the standard behind these codes." | SUPPORTED | Explainer sources: IETF RFC 6238, "TOTP: Time-Based One-Time Password Algorithm"; its row 18 says the codes follow a standard called TOTP. |
| 11 | B02 (3) | "The standard was the hardest to read, so I focused on the parts about the 30-second steps and the shared secret." | EXEMPT | Your experience. The parts match the explainer: RFC 6238 section 4.1 (30 seconds by default) and requirement R2 (the shared secret), explainer rows 16, 19 and 24. |
| 12 | B03 (4) | "I also tested it myself. I turned on airplane mode, and my authenticator kept making new codes." | EXEMPT | Your own test. Explainer `SCRIPT.md` (beat 2 and its note) and `FACTCHECK.md` row 6 record it. It is consistent with explainer rows 26 and 27 (Google and Microsoft say codes work without internet). |
| 13 | B03 (4) | "I never knew it could work offline." | EXEMPT | Your experience. |
| 14 | B04 (5) | "Then I checked every line against my sources" | SIMPLIFIED | Explainer `FACTCHECK.md` has a row for every beat (44 rows). Some rows are your experience or framing with no source. |
| 15 | B04 (5) | "and changed the words that said more than they did." | SUPPORTED | Explainer `FACTCHECK.md`, "Fixed in your script": the text-message scope, "the website", "at most" and "may", "the clock matters" and "an Android phone", network delay, "Microsoft's app", "ahead of time". |
| 16 | B04 (5) | "'GitHub keeps the secret' became 'the website keeps the secret'." | SIMPLIFIED | The final wording is explainer row 16 and beat 4. `FACTCHECK.md` lists "the website" for the server side as a fix (rows 10, 16, 23) and why: GitHub Docs describes the app side only. The earlier sentence "GitHub keeps the secret" is not preserved in the folder; the earlier wording is your account. |
| 17 | B04 (5) | "The one step of slack is for network delay, not slow typing." | SUPPORTED | Explainer beat 8 and row 28: RFC 6238 section 5.2 gives network delay as the reason; the note says "not slow typing". |
| 18 | B04 (5) | "And Google says codes 'depend on' the correct time" | SUPPORTED | Explainer row 32: Google Time sync page, "depend on the correct time on your Android device". Narration of beat 9 and the vertical B09 card both say "depend on". |
| 19 | B04 (5) | "…not 'need' it." | SIMPLIFIED | The earlier "need" wording was on the vertical B09 card, as your note says; that card was changed to "depend on" after your review. The folder does not keep the old wording, so this part is your account. |
| 20 | B05 (6) | "This week, I joined our Monday fellow meeting." | EXEMPT | Your statement, as your notes say. |
| 21 | B05 (6) | "And I made two videos: my explainer and this progress update" | PROCESS | The explainer exists. This progress video is not built yet; the line is true once it is. |
| 22 | B05 (6) | "…each in landscape and vertical." | PROCESS | The explainer has both: `AuthenticatorCode_KeyaG.mp4` in the week 11 `landscape/` and `vertical/` folders. This video's two cuts are not built yet; the line is true once they are. |
| 23 | B06 (7) | "I use these codes all the time, but I never knew how they worked." | EXEMPT | Your experience. Same note as row 7. |
| 24 | B06 (7) | "Now I know: my phone makes them itself" | SUPPORTED | Explainer beat 3 and rows 9 to 11; verdict row 38 ("It isn't sent to my phone. It's calculated."). Scoped to an authenticator app there. |
| 25 | B06 (7) | "…from a shared secret and the time." | SIMPLIFIED | Explainer rows 21 to 24 and 40: the secret from the setup scan plus the current 30-second time step. "The time" is shorthand for the time step. |
| 26 | BOUT (8) | "Week 11 Progress. Built with Claude, for Humanitarians AI." | PROCESS | Describes this video. |
| 27 | B00 to B06 | The sections follow the notes: 2, 4 and 7 are your experience and view; 3, 5 and 6 are checked against the explainer, as rows 8 to 22 show. | PROCESS | Your notes for the fact check, followed (see below). |

## Pronunciation (not a fact)

`metadata.pronounce` has Keya, TOTP (letter by letter, as in the explainer) and "I read" (past tense, "red"). "I read"
is keyed on those two words because "the hardest to read" in the same beat is present tense and keeps the default
"reed". See `PROMPTS.md`.

## Visuals

Planned as drawn shapes only: no logos for Google, Microsoft, GitHub or Claude, no screenshots of real apps or
websites, no real codes, secrets or QR codes, no photos or person icons. Those names appear as plain text. The outro
carries the Humanitarians AI mark, as in Week 10. See `SHOTLIST.md`.

## Your notes for the fact check, followed

- Process claims only, checked against the explainer's `SCRIPT.md`, `FACTCHECK.md` and `beat_sheet.json`.
- Beats 2, 4 and 7 are your experience and view (rows 4 to 7, 12, 13, 23). "Some ideas were already done by other fellows" and the tech-or-AI rule are yours.
- Beat 3: the sources are the explainer's list (rows 8 to 10).
- Beat 4: the airplane test is yours and is recorded in the explainer (row 12).
- Beat 5: the wording changes are in the explainer's `SCRIPT.md` and `FACTCHECK.md`: beats 4 and 6 ("the website"), beat 8 (network delay, "at most one time step"), and the vertical B09 card ("depend on") (rows 15 to 19).
- Beat 6: attending the Monday meeting is your statement. Both videos exist in landscape and vertical once this video's cuts are built (rows 20 to 22).
- Beat 7 is your takeaway, consistent with the explainer's verdict (rows 23 to 25).
