# Can a Tool Really Tell If AI Wrote Something?

**Creator:** Keya G. · **Project:** Humanitarians AI / Brutalist Videos · **Project manager:** Tanmay S.
**Reporting period:** Week 12

The folder is named for Week 12, the week this work counts toward.

[Script](SCRIPT.md) · [Beat sheet](beat_sheet.json) · [Portrait beat sheet](vertical/beat_sheet.json) · [Manim scenes](scenes.py) · [Portrait scenes](vertical/scenes.py) · [Fact check](FACTCHECK.md) · [Shot list](SHOTLIST.md) · [Prompts](PROMPTS.md) · [Frictional log](FRICTIONAL.md)

## This week's contribution

- **Question:** can a tool really tell if AI wrote something?
- **Starting assumption the video corrects:** a detector can tell who wrote a text.
- **What I built:** a 12-beat, 2:50 Brutalist explainer. It covers my own test on a free online detector, how many detectors use perplexity (how surprising the word choices are), the detector OpenAI built and then took down, why short text is harder, and a Stanford study of seven detectors, including what happened when only the words were changed.
- **Result:** not reliably. A detector can't see who wrote the words. Many only measure how predictable they are.
- **Next:** the [Week 12 progress video](../2026-12-28-week-12-progress/README.md).

## Human and AI work

**My decisions:**
- The story plan, topic, research and verdict.
- My own test: one sentence about spring that I wrote showed 85% AI on a free online detector, and a paragraph written entirely by AI showed 85.6%. The video does not name the website or use its claims.
- Cutting the Turnitin beat from my story plan, to keep the video focused.
- Adding a sentence to B03 instead of silence, adding the spring "season" example to B04, and adding the check line to Your Turn.
- The portrait title "Can a Tool Tell If AI Wrote It?".
- Keeping the outro handle at about 93% of the height in vertical, as in earlier weeks.
- I listened to the audio, reviewed the stills and both review cuts, and asked for visual fixes in both versions.

**AI tools and voices:**
- Claude drafted an example script from my story plan and reading notes, which I approved and edited.
- Claude Code wrote the beat sheets, Manim scenes, fact check, shot list and prompts, drafted this README and the frictional log, and ran the builds and gate fixes with my approval.
- Narration is AI-generated (Kokoro `af_bella`) and says so in its first beat.

**What I rejected or corrected:**
- The verdict says "Many only measure how predictable they are", not "It only measures", so it no longer covers every detector.
- "That's why" became "That may be why", because no source covers the website I used.
- B08 says "91 essays", not "the essays", which states the size of the set.
- B09 says "The essays started the same", not "The writers stayed the same", to match what was rewritten.
- B06 in the landscape cut: the note card was empty before its quote arrived. The card and quote now appear together.
- B07 in the landscape cut: the bar for my sentence is now to scale against the 1,000-character bar, about 7%.
- Vertical: text overlapped or touched in B02, B04, B05, B07, B08 and B09, which the gates did not catch. All six were re-laid out. The B09 heading now reads "only the words changed" throughout.

**What remains unverified or open:**
- See [FACTCHECK.md](FACTCHECK.md): of 25 rows, 14 are supported (one of them as my verdict), 6 simplified, and 5 are my own test, inference, advice or an illustration.
- My 85% and 85.6% results are my own test and are not backed by a source.
- "That may be why my own sentence and an AI paragraph got almost the same score" is my inference.
- "After 'Spring is a beautiful', the word 'season' is easy to guess" is an illustration. No model or detector was run to measure it.
- "Only the words changed" is a simplification: the sources do not show that nothing else shifted.
- The published paper was read through a fetch tool that returns quotes and summaries, and the body of the arXiv preprint did not load.
- Claude's answer to the Your Turn prompt is not checked.
- The outro logo card is marked "sparse by design", with a written reason.

## Watch

| Format | File | Link |
|---|---|---|
| 16:9 landscape, 3840×2160, 2:50 | `AIDetector_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1wcgLtZV9p6bhMc-tcINmfX3DxZetT5pS/view?usp=drive_link) |
| 9:16 vertical, 2160×3840, 2:50 | `AIDetector_KeyaG.mp4` | [Watch on Drive](https://drive.google.com/file/d/1oAzBFS3iNr9rKXN9T6E9y45UKt3-Eqb2/view?usp=drive_link) |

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
