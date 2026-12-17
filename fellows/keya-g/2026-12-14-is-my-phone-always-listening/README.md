# Is My Phone Always Listening?

**Creator:** Keya G. · **Project:** Humanitarians AI / Brutalist Videos · **Project manager:** Tanmay S.
**Reporting period:** Week 10

The folder is named for Week 10, the week this work counts toward.

[Script](SCRIPT.md) · [Beat sheet](beat_sheet.json) · [Portrait beat sheet](vertical/beat_sheet.json) · [Manim scenes](scenes.py) · [Portrait scenes](vertical/scenes.py) · [Fact check](FACTCHECK.md) · [Shot list](SHOTLIST.md) · [Prompts](PROMPTS.md) · [Frictional log](FRICTIONAL.md)

## This week's contribution

- **Question:** is my phone always listening, and what is its voice assistant really doing?
- **Starting assumption the video corrects:** my phone is always listening.
- **What I built:** a 12-beat, 2:19 Brutalist explainer. It covers the tiny recognizer that listens for "Hey Siri", the confidence score and the second chance, what Google and Amazon say isn't sent before the wake word, how an assistant can wake by mistake, and Alexa's Follow Up Mode, which skips the wake word on purpose.
- **Result:** yes, but only for its name. It's always checking, and it doesn't send what I say until I call it.
- **Next:** the [Week 10 progress video](../2026-12-14-week-10-progress/README.md).

## Human and AI work

**My decisions:**
- The topic, from my own experience of talking about a trip or something I want to buy and then seeing it in my feed.
- Story plan, research, the overview correction, the verdict, the Your Turn prompt and pronunciations.
- Reading Amazon's help page in my browser when it blocked automated fetching, and quoting it in the script's notes.
- Keeping the video to what my sources cover: voice assistants, and no explanation of why I see those ads.
- No skipped checks except the outro, including asking for an exemption on the vertical Beat 3 to be removed.
- I listened to the audio, reviewed the previews and both review cuts, and asked for visual fixes in both versions.

**AI tools and voices:**
- Claude drafted an example script from my story plan and reading notes, which I approved and edited.
- Claude Code wrote the beat sheets, Manim scenes, fact check, shot list and prompts, drafted this README and the frictional log, and ran the builds and gate fixes with my approval.
- Narration is AI-generated (Kokoro `af_bella`) and says so in its first beat.

**What I rejected or corrected:**
- The wording says "doesn't send", which is what the sources say, rather than "not recording", and "voice assistant" rather than "microphone".
- A line about watching for a light on the phone was taken out of the Your Turn beat.
- Beat 2 says "This video won't explain every ad." None of my sources covers ads.
- Pronunciation: "Insta" is set to "IN-stuh".
- Previews: the opening's thinking line now says "voice assistants", the sound strip in Beat 4 was moved clear of the phone's edge as it enters, "high enough" in Beat 5 got a gap from the meter, and "Alexa ?" in Beat 9 became "Alexa?".
- Vertical Beat 3: it had been marked "sparse by design" to get past the frame-fill check. I asked for that to be removed, and it was laid out again to pass the check.
- Vertical Beat 2: the speech bubbles, phone and sound wave were crowded together. It was laid out again for the tall frame, with the same words and the same three ads.

**What remains unverified or open:**
- See [FACTCHECK.md](FACTCHECK.md): of 34 rows, 9 are supported, 13 simplified, 3 confirmed by me on Amazon's help page, 5 my own experience or advice, and 4 about how the video was made.
- Amazon's help page was read by me and not by Claude Code. The "sent to the cloud" part of the Amazon line and both Follow Up Mode lines rest on my quotes from it.
- "It only listens for its name" is a simplification. Google also allows a manual activation, Amazon a button press, and Beats 8 and 9 give the other exceptions.
- The statements about Alexa are about Echo devices. No listed source says how Alexa works on a phone.
- The ads are my own experience. The video does not claim why I see them, either way.
- Claude's answer to the Your Turn prompt is not checked.
- The outro logo card is marked "sparse by design" in both beat sheets, with a written reason.

## Watch

| Format | File | Link |
|---|---|---|
| 16:9 landscape, 3840×2160, 2:19 | `PhoneListening_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1ez0qu_R_QipXLgiCQHXsE3Z5Vuw1Em-o/view?usp=drive_link) |
| 9:16 vertical, 2160×3840, 2:19 | `PhoneListening_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1Webo_4OWPsfg3zGvWSDbxPVVN-hD3Qwh/view?usp=drive_link) |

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
