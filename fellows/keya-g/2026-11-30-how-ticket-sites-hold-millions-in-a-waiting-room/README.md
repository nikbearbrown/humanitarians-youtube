# How Concert Ticket Sites Hold a Million Fans in a Waiting Room

**Creator:** Keya G. · **Project:** Humanitarians AI / Brutalist Videos · **Project manager:** Sanjana R.
**Reporting period:** Week 8

The folder is named for Week 8, the week this work counts toward.

[Script](SCRIPT.md) · [Beat sheet](beat_sheet.json) · [Portrait beat sheet](vertical/beat_sheet.json) · [Manim scenes](scenes.py) · [Portrait scenes](vertical/scenes.py) · [Fact check](FACTCHECK.md) · [Shot list](SHOTLIST.md) · [Prompts](PROMPTS.md) · [Frictional log](FRICTIONAL.md)

## This week's contribution

- **Question:** how does a concert ticket site cope when a huge crowd arrives at once, and who gets to go first?
- **Starting assumption the video corrects:** the fastest click wins.
- **What I built:** a 12-beat, 2:34 Brutalist explainer. It covers a reported 1.1 million users in one virtual waiting room, how a waiting room lets people through a few at a time, the cookie that remembers a place in the queue, first-in-first-out against random queueing, the checks on the BTS presale queue, and what still happens after you get through.
- **Result:** it's not just the fastest click that wins; a queue decides who goes first. The waiting room isn't just slowing you down, it's keeping the site alive.
- **Next:** the Week 8 progress video.

## Human and AI work

**My decisions:**
- Topic: a system design topic on ticket queues, planned together with my Week 7 topic on like counts.
- My friends' experience of queueing for concert tickets as the hook and as the seat-picking point; I have not queued myself, and the narration says so.
- Story plan and research, the overview correction, the verdict, the Your Turn prompt and pronunciations by ear.
- Adding the IBTimes line about bots and duplicate purchases, and moving it so it ties only to the email match.
- I reviewed the audio, the previews and both review cuts, confirmed the allkpop article in my browser, and asked for layout fixes in two vertical beats.

**AI tools and voices:**
- Claude drafted an example script from my story plan and research notes, which I approved and edited.
- Claude Code wrote the beat sheets, Manim scenes, fact check, shot list and prompts, and ran the builds and gate fixes with my approval.
- Narration is AI-generated (Kokoro `af_bella`) and says so in its first beat.

**What I rejected or corrected:**
- The Ticketmaster UK help page was unavailable when checked, so it is not used; the presale rules rest on the SoFi Stadium announcement and Time Out's guide.
- Beat 4: the tour name and show count were removed, because the allkpop article gives neither.
- Beat 5: "the next person is let in" became "As spots open up, more people are let in."
- Beat 6: "a small piece of data" and "if you leave the page" were removed, and the Cloudflare blog was added to the source tag.
- Beat 8: the IBTimes reason now sits directly on the email match, not on the queue as a whole.
- Beat 10: "isn't just slowing you down".
- Title: "Millions" became "a Million".
- Vertical version: some on-screen text is shorter ("Ticketmaster via allkpop", a shorter verdict card header, a two-line verdict heading and four short verdict lines), "helps stop bots" shows only while that line is spoken, and "tickets unlocked" takes the queue row's place.

**What remains unverified or open:**
- See [FACTCHECK.md](FACTCHECK.md): of 31 rows, one is partly supported. "A million fans" in the title rests on one sale. The others are supported, simplified, my own experience or view, or about how the video was made.
- The allkpop article refused Claude Code's fetch; its figure and wording rest on my reading of it in a browser.
- The IBTimes article was read through a fetch tool that returns short quotes and summaries. It credits the reason to BigHit, which the narration leaves out.
- Presale rules differed by region.
- The waiting room, cookie and queue-type beats describe Cloudflare's product as a general idea. No listed source says the BTS sale used Cloudflare.
- The outro logo card is marked "sparse by design" in both beat sheets, with a written reason.

## Watch

| Format | File | Link |
|---|---|---|
| 16:9 landscape, 3840×2160, 2:34 | `TicketQueue_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1O6xV2_QBLFAlAWgGSd_IWDf_-r7vtynR/view?usp=drive_link) |
| 9:16 vertical, 2160×3840, 2:34 | `TicketQueue_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1LQ6E0sT1rfHKo4wY4_a4zdpcAk0LwKPO/view?usp=drive_link) |

## Reproduce

Same toolkit and commands as the [Week 1 explainer](../2026-10-13-how-ai-draws-anime-frames/README.md#reproduce), on this folder.

## Sources

See the Sources list in [SCRIPT.md](SCRIPT.md#sources) and the claim-by-claim evidence in [FACTCHECK.md](FACTCHECK.md).
