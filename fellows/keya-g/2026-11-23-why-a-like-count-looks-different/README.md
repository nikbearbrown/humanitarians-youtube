# Why a "Like" Count Looks Different on Two Phones

**Creator:** Keya G. · **Project:** Humanitarians AI / Brutalist Videos
**Reporting period:** Week 7

The folder is named for Week 7, the week this work counts toward.

[Script](SCRIPT.md) · [Beat sheet](beat_sheet.json) · [Portrait beat sheet](vertical/beat_sheet.json) · [Manim scenes](scenes.py) · [Portrait scenes](vertical/scenes.py) · [Fact check](FACTCHECK.md) · [Shot list](SHOTLIST.md) · [Prompts](PROMPTS.md) · [Frictional log](FRICTIONAL.md)

## This week's contribution

- **Question:** why does a like count sometimes show a different number on another screen until it is refreshed, and which phone is right?
- **Prediction:** I thought one of the phones was simply wrong.
- **What I built:** a 12-beat, 2:37 Brutalist explainer. It covers replication (many copies of data), eventual consistency, the CAP theorem's trade-off between consistency and availability, my cinema-seat example, Facebook's TAO system as described in its research paper, and read-after-write consistency.
- **Result:** neither phone is wrong; it's seeing a copy at a different moment. For a like, being fast matters more than being perfect; for a cinema seat, it's the other way round.
- **Next:** the Week 7 progress video.

## Human and AI work

**My decisions:**
- Topic: a system design topic I have been reading about, planned together with my Week 8 topic on ticket queues.
- My own observation (counts not updating until refresh) as the hook, and my own cinema-seat example for the trade-off.
- Research from IBM and Wikipedia on replication, eventual consistency and the CAP theorem, and the TAO research paper.
- Story order, overview correction, verdict (combined from three options), Your Turn (a two-device test plus a Claude prompt), and pronunciations by ear (TAO as "tau", CAP as "cap").
- I reviewed the audio, previews with audio, both review cuts and both masters, and asked for fixes to the beat 2 animation, the beat 3 typed text, and overlapping text in two vertical beats.

**AI tools and voices:**
- Claude (chat) guided my research questions, checked my notes against the sources, and drafted an example script from my story plan, which I edited and approved.
- Claude Code wrote the beat sheets, Manim scenes, fact check, shot list and prompts, and ran the builds and gate fixes with my approval.
- Narration is AI-generated (Kokoro `af_bella`) and says so in its first beat.

**What I rejected or corrected:**
- The YouTube "301 views" source was dropped: it is a personal blog about bot verification, not about copies catching up.
- Beat 4: "stops it being lost" became "helps keep it from being lost", as IBM says "helps minimize".
- Beat 6: the CAP choice now includes that the most recent answer can sometimes mean no answer at all, as in the theorem's definition.
- Beat 8: past tense, because the paper describes Facebook's system at the time it was written; beat 9 is credited to the paper.
- Verdict: the last line is marked as my view ("I think").
- Your Turn: a ticket site "might need every copy to agree", not "can't work that way".
- Beat 3's on-screen text was shortened to "One of the phones is wrong." → "That phone is just behind." so it reads as one clean correction.

**What remains unverified or open:**
- See [FACTCHECK.md](FACTCHECK.md): none of the 38 claims are left partly supported or unsupported; some are simplified, my own experience or my own example.
- The TAO paper describes Facebook's system when it was written; how it works today may differ.
- In beat 2, a second like is shown after the refresh to illustrate "two different numbers"; it's a drawing, not a claim.
- The outro logo card is marked "sparse by design" in both beat sheets, with a written reason.

## Watch

| Format | File | Link |
|---|---|---|
| 16:9 landscape, 3840×2160, 2:37 | `LikeCount_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1hwp1jJfZWSXG4jx2HQW5WsPJkZ-iit0T/view?usp=drive_link) |
| 9:16 vertical, 2160×3840, 2:37 | `LikeCount_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1__NRt1yQdFMMNVAAdGSJmUpEGHgH9i37/view?usp=drive_link) |

## Reproduce

Same toolkit and commands as the [Week 1 explainer](../2026-10-13-how-ai-draws-anime-frames/README.md#reproduce), on this folder.

## Sources

See the Sources list in [SCRIPT.md](SCRIPT.md#sources) and the claim-by-claim evidence in [FACTCHECK.md](FACTCHECK.md).
