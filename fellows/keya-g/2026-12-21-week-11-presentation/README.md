# Weekly report — Week 11

**Project:** Humanitarians AI / Brutalist Videos  
**Project manager:** Tanmay S.  
**Fellow:** Keya G. ([@keyagoswami017](https://github.com/keyagoswami017))  
**Reporting period:** Week 11, 21 – 25 Dec 2026

- **Deck:** [slides.html](slides.html) (arrow keys, space or click to move)
- **Presentation:** not yet presented to my PM or team. This deck is ready for my next check-in.
- **Standup report:** [STANDUP.md](STANDUP.md), for the Monday standup on 28 Dec 2026
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## What I did this week

- **Topic selection.** Choosing a topic took several rounds: some ideas were already covered by other fellows, and some didn't feel right. I set a clear rule for myself: tech or AI topics only. That led me to the authenticator app I use for GitHub, my university and other logins.
- **Tech video: *How Does My Phone Authenticator Make a New Code Every 30 Seconds?*** Folder: [2026-12-21-how-my-phone-authenticator-makes-a-new-code/](../2026-12-21-how-my-phone-authenticator-makes-a-new-code/README.md). 13 beats, 2:43, landscape 3840×2160 and vertical 2160×3840.
  - Script and sources: [SCRIPT.md](../2026-12-21-how-my-phone-authenticator-makes-a-new-code/SCRIPT.md): GitHub Docs on two-factor authentication, RFC 6238 (TOTP), Google's Authenticator help and Time sync pages, and Microsoft's Authenticator FAQs. Every narration line is checked in [FACTCHECK.md](../2026-12-21-how-my-phone-authenticator-makes-a-new-code/FACTCHECK.md).
  - My own test: with airplane mode on, my authenticator kept making new codes.
  - Fact-check changes I made: "GitHub keeps the same secret" became "the website keeps the same secret" (GitHub's docs don't describe its server; the standard does); the one step of slack is for network delay, not slow typing, and is "at most" one step; "the clocks must agree" became "the phone's clock matters", on "an Android phone"; "approve with a tap" became "respond to"; the verdict says the two sides "never send each other the code ahead of time".
  - Checks: both finals build-state `ready` and Gate T PASS ([TYPECHECK.md](../2026-12-21-how-my-phone-authenticator-makes-a-new-code/TYPECHECK.md), [vertical](../2026-12-21-how-my-phone-authenticator-makes-a-new-code/vertical/TYPECHECK.md)). Only the outro logo card is marked "sparse by design".
  - Watch: [landscape](https://drive.google.com/file/d/1GnkWEK_Z9706FXAzg3Ej1bwrLgp2QGUk/view?usp=drive_link) · [vertical](https://drive.google.com/file/d/1XN4rIR8FM5kVOgbmAfG8cXp7CU9mvvv_/view?usp=drive_link)
- **Progress video: *Week 11 Progress*.** Folder: [2026-12-21-week-11-progress/](../2026-12-21-week-11-progress/README.md). 8 beats, 1:33, landscape and vertical.
  - Script: [SCRIPT.md](../2026-12-21-week-11-progress/SCRIPT.md) · fact check: [FACTCHECK.md](../2026-12-21-week-11-progress/FACTCHECK.md)
  - Watch: [landscape](https://drive.google.com/file/d/1gE4gNSQN2ayQANMMJI5c58u0UHMOSfUE/view?usp=drive_link) · [vertical](https://drive.google.com/file/d/1rckuhPLAvnTKLmw8MSNXM-Jf2CbYyTnc/view?usp=drive_link)
- **Publishing workflow testing.** My PM shared the scope: test the Drive-to-YouTube pipeline built by Vikhyat R. and Likhith R. against real Fellows submissions. I replied with my questions and introduced myself to Vikhyat and Likhith.
- **Meetings:** I joined the Monday fellow meeting.
- **Hours:** 20 this week (10 explainer, 10 progress). Running total 223.5. See [HOURS.md](../HOURS.md).
- **Pull request for this work:** [my pull requests](https://github.com/nikbearbrown/humanitarians-youtube/pulls?q=is%3Apr+author%3Akeyagoswami017) (the Week 11 one is the newest)

## Open items

- I have not presented this deck yet; it is ready for my next check-in.
- In the vertical explainer, the title is shortened to fit the portrait screen ("How Does My Authenticator Make a New Code?"); the landscape version keeps the full title.
- "The website keeps the same secret" rests on the TOTP standard, which GitHub's docs name; GitHub doesn't describe its own server. It is marked simplified.
- Publishing workflow testing: repo access is pending; I will start once I have it.
- Week 7, 8 and 9 videos are waiting for review; I sent my PM their Drive links.
