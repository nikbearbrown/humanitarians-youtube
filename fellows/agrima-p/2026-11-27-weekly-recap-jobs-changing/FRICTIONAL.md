# FRICTIONAL - This Week: Written, Made, Discussed, Saved (weekly recap)

**Built and delivered 2026-11-27.** Written from the build record in this folder (CHECKS-REPORT.md, FACTCHECK.md, beat_sheet.json) and the build session. Append your own entries below; do not rewrite earlier ones.

## What was tried and expected

- Asked for a "CLI Explainer" weekly recap (about 3 minutes, no longer), opening with "Hi, I'm Agrima", in four parts of about 30-40 seconds each: the Substack article "Jobs Aren't Disappearing, They're Changing" with the user's summary, video production with Brutalist (two videos in two formats, four files), the weekly team meeting with a Homes of Hope progress discussion (no detail beyond saying the progress was reviewed), and pushing all files to GitHub. Then a short closing line summing up the week. Professional, polite and simple, a real update and not overhyped. Visuals: a mock article header with a person guiding an AI helper, a two-videos-by-two-formats graphic, a calendar icon, an abstract "Homes of Hope documentary progress" checklist, a generic code-folder icon. No logos, no photos of children or real people. Built on a real script (v1) revised into v2, both actually run so the on-screen output is real.

## Where it resisted, and what was done next

- **The part lengths:** the brief asked for about 30-40 s per part. Measured: writing 40.3 s, video production 21.6 s, weekly meeting and Homes of Hope 24.4 s, organization 9.5 s. Only the writing part has enough material to fill its slot; the GitHub part is two sentences. I did not pad them; padding is what the revision prompt warns against. Disclosed in CHECKS-REPORT.md.
- **Staying under 3 minutes:** the earlier recaps' PROBLEM beat was dropped, and the total came to 153.1 s (2:33), inside the limit with room to spare.
- **The honest revision:** v2 adds a status to each part (published, produced, attended, pushed) and prints "4 of 4 parts done", so the count says what is finished.
- **Homes of Hope without detail:** the brief says not to go beyond saying the progress was reviewed. The "progress" graphic is a checklist with blank rows and open boxes, no milestone, no percentage and no task, so nothing on screen can be read as a fact about the project. The user's own line about what Homes of Hope supports (a safe home, education, and support) and the meeting's purposes are the only content.
- **The GitHub claim:** the video says the files were pushed to GitHub, as the user stated. When this was built, this week's new files had not been pushed from this toolkit, so I flagged it in FACTCHECK.md as the user's own account.
- **Build mistakes caught by the gates:** the shared helper block was missing the `reveal` function (the first gate run on the meeting scene errored); a chip overlapped the checklist title; the part-three heading touched the calendar and the checklist card; the part-one takeaway chip touched the article card; and (in the 9:16) the GitHub part's tags ran past the bottom safe edge. Most were fixed from the gate output and preview frames before rendering; after the first 9:16 render, the part-one article card also touched the "published" chip, so I moved the card and re-rendered that scene.
- **Slow audio:** one of the Kokoro runs took far longer than usual (a roughly ten-minute pause in the middle of the batch) but finished normally; I let it complete rather than restart it.

## What Claude contributed, and what Agrima decided

- Claude: the two scripts and their real output, the beat sheet, six scenes in 16:9 and in 9:16, timing to the narration, the paperwork and the fixes above.
- Agrima: the four parts and their summaries, the "no detail beyond reviewing the progress" limit for Homes of Hope, the generic-icon visuals and the no-logos / no-photos rule. Accepted as written.

## What is understood, and what is still open

- Every item is Agrima's own account; none was verified. No outside statistics are used.
- Optional: a screenshot of the GitHub repository page for the folder (file list only, anything personal blurred, no logos needed) could replace the generic folder icon, and a screenshot of the Substack post could replace the mock article header.
- The frame check still lists "content fills too little of the screen" notes (5 on the 16:9, 9 on the 9:16); accepted since there are no blocking defects (BLOCKER=0).
- Pushed to GitHub with this log (code and paperwork only, no video).

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
