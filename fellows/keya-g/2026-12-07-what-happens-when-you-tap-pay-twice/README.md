# What Happens When You Tap Pay Twice?

**Creator:** Keya G. · **Project:** Humanitarians AI / Brutalist Videos · **Project manager:** Sanjana R.
**Reporting period:** Week 9

The folder is named for Week 9, the week this work counts toward.

[Script](SCRIPT.md) · [Beat sheet](beat_sheet.json) · [Portrait beat sheet](vertical/beat_sheet.json) · [Manim scenes](scenes.py) · [Portrait scenes](vertical/scenes.py) · [Fact check](FACTCHECK.md) · [Shot list](SHOTLIST.md) · [Prompts](PROMPTS.md) · [Frictional log](FRICTIONAL.md)

## This week's contribution

- **Question:** what happens when you tap Pay twice, and what stops you being charged twice?
- **Starting assumption the video corrects:** the app just ignores your second tap.
- **What I built:** a 12-beat, 2:16 Brutalist explainer. It covers why a payment gets retried, the unique key attached to a payment request, how the server saves its answer for that key, what happens when the same key arrives with a different amount, how long Stripe, Adyen and PayPal keep a key, and why a new key means a new payment.
- **Result:** usually, you pay once. It's not the button that protects you, it's the key behind it.
- **Next:** the Week 9 progress video.

## Human and AI work

**My decisions:**
- Topic: I set aside my first picks (feed ranking, then an RPA vs agentic AI idea that overlapped my Week 2 video), chose this one, and checked that no other fellow had covered it and that official docs were available.
- My own tap on the Green Line as the hook, saying that I don't know how the T's system caught it.
- Story plan and research, the overview correction, the verdict, the Your Turn prompt and pronunciations by ear.
- Changing Beat 8 to compare how long each company keeps a key, and Beat 9 to say that a new key means a new payment.
- I reviewed the audio, the previews and both review cuts, approved the shorter on-screen text in Beat 3, and asked for visual fixes in Beats 6 and 8.

**AI tools and voices:**
- Claude drafted an example script from my story plan and reading notes, which I approved and edited.
- Claude Code wrote the beat sheets, Manim scenes, fact check, shot list and prompts, and ran the builds and gate fixes with my approval.
- Narration is AI-generated (Kokoro `af_bella`) and says so in its first beat.

**What I rejected or corrected:**
- Beat 8: the comparison between Stripe's saved answer and PayPal's latest status was dropped, because PayPal's two pages word the reply differently. The beat is now about key lifetimes.
- Beat 8: the Stripe line says "after at least 24 hours". The Stripe docs state this for API v1.
- Beat 9: the line that a server "can't" remember every key became "Servers don't keep every key forever."
- Beat 9: added that if a second tap creates a new key, the server sees a brand new payment.
- Pronunciation: "Adyen" is set to "AD-yen".
- Beat 3: the on-screen text is shorter than the script ("The app ignores your second tap." corrected to "A unique key says it's the same payment."). The voice reads the full lines.
- Beat 6: removed an extra "saved answer" box, so only the one being sent back remains.
- Beat 8: Square's card says "not listed", because no key lifetime was found on its two listed pages.
- Vertical version: same words and narration, with a different layout. Diagrams stack top to bottom, the companies in Beat 8 are rows, and "internet standard" and "draft" take the heading's place at the end.

**What remains unverified or open:**
- See [FACTCHECK.md](FACTCHECK.md): of 35 rows, one is not stated by any listed source ("The app doesn't just ignore your second tap"). The others are supported, simplified, my own experience or advice, or about how the video was made.
- The Green Line tap is my own experience. The video does not explain the MBTA's fare system.
- The "client" that creates a key is whatever calls the payment API, often a shop's server, not necessarily your phone.
- PayPal's 45 days comes from its API requests page. Its idempotency page says each API's reference gives how long the ID is stored, and those references were not read.
- A new key means a new payment as far as the key check goes. The Square blog notes that another safeguard can still stop a double charge.
- The outro logo card is marked "sparse by design" in both beat sheets, with a written reason.

## Watch

| Format | File | Link |
|---|---|---|
| 16:9 landscape, 3840×2160, 2:16 | `TapPayTwice_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1tIGk8ZpEJWuFrVBmW9tF-Q15_JeaiOvk/view?usp=drive_link) |
| 9:16 vertical, 2160×3840, 2:16 | `TapPayTwice_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1tgwiuLu7Tx6UAmkvpjpBEAMnCrKUUNb1/view?usp=drive_link) |

## Reproduce

From the `brutalist.art` toolkit, with `REEL` set to this folder:

```bash
./art run "$REEL"
./art final "$REEL" --height 2160
./art run "$REEL/vertical" --height 3840
./art final "$REEL/vertical" --height 3840
```

## Sources

See the Sources list in [SCRIPT.md](SCRIPT.md#sources) and the claim-by-claim evidence in [FACTCHECK.md](FACTCHECK.md).
