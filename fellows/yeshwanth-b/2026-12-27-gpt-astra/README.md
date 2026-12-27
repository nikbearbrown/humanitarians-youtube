# GPT Astra: Can It Replace Us?

**Author:** Yeshwanth Balaji · **Channel:** @HumanitariansAI · **Built:** 2026-12-27
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth Balaji. It is not a recording of me.
**Subject:** OpenAI's GPT-6.3 Astra, released 11 December 2026: what people make with it, where it falls short, and whether AI can replace people.

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/15rCxwWgcjhdpZEao_KSTuYuSIw1uyuw-?usp=drive_link

---

## Subject

This is a 4:19 ai-explainer for general viewers and students who have seen the viral Astra demos. Its answer: AI can already take on some tasks, and that share is growing, but today's evidence does not show it replacing people. The advice is to learn to direct it.

| Beat | What it shows |
|---|---|
| B00 | Cold open: the question typed into the Claude composer |
| B01 | "Replace the creator" is corrected to "be the crew"; a person still directs |
| B02 | What is new: Astra watches and listens, and keeps working for hours |
| B03 | It has no video generator; it writes code, runs it, watches the result and fixes it |
| B04 | Games: a zombie shooter built in 50 minutes (its author's figure) and Aftershock, with 1,309,783 plays |
| B05 | Video: editing to a melody, a goal breakdown with some wrong lines, and the lost Sutro Baths rebuilt |
| B06 | Behind "one prompt": 561 later updates to Aftershock, and a person directing OpenAI's launch film |
| B07 | Limits: a 3D parrot with no legs, and 29.3% on a safety test where it should have stopped (17.4% for the version before) |
| B08 | Remote Labor Index, 240 real freelance projects: 2.5% in October 2025, 52.92% now |
| B09 | Real jobs: no widespread loss, but employment for ages 22 to 25 in the most exposed jobs is 19% below where it would be |
| B10 | What comes next: work that is easy to check goes first (Jakob Nielsen) |
| B11 | Recap: "Be the director." |
| B12 | Your Turn: a prompt to sort ten of your own weekly tasks |
| B13 | Title outro |

## Sources and evidence

`SOURCES.md` lists all 16 sources with links. They include OpenAI's launch post and system card, the Remote Labor Index, and Stanford's "Canaries in the Coal Mine?" study. `make_sheet.py` checks 43 passages against the text saved in `evidence/pages/` and stops the build if one is missing. `FACTCHECK.md` lists each check.

**Honest limits:**

- The 50-minute build time and Aftershock's one-prompt start are the makers' own claims. Nobody has verified them, and the narration credits them to their makers.
- The 52.92% score belongs to Claude Opus 5.6, not Astra. GPT-6 Astra scored 20.83%, and GPT-6.3 Astra was not listed on 27 December 2026. The film was made with Claude and says so on screen.
- The Remote Labor Index leaves out physical work and direct client work.
- The Stanford authors describe their results as descriptive, not causal.
- Play counts, update counts and leaderboard scores were read on 27 December 2026 and will change.
- The demos are drawn illustrations. The film has no real footage or screenshots.

## Human and AI work

**My decisions:**

- The topic and the questions: what GPT Astra is, how people are using it now (games, editing and other trends), how far it can go, and whether it or future AI can replace people.

**Claude (Claude Code):**

- Researched and saved the sources, and checked each claim against them.
- Wrote the narration, including the film's conclusion.
- Drew the nine concept scenes in code (`src/AstraTopic.tsx`), each with its own 9:16 layout.
- Built both cuts and these records.

**Corrected during the build:** `CHECKS-REPORT.md` lists the layout fixes. The checkers were not changed.

**Not done:** Claude did not listen to the narration, and YouTube 4K processing has not been checked. The audio measures -24.7 LUFS, which is quieter than YouTube's usual level of about -14.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, upgraded to Remotion 4.0.551, with local uncommitted changes (copies in `src/`): `AstraTopic.tsx` and its registration, the `ChannelTitleOutro` options, and `textScale` on the 9:16 recap |
| Build | `BUILD-PROMPT.md` |
| Checks | beat-lint clean, GATE T passed and Gate V found 0 BLOCKER / 0 MAJOR on both cuts (`TYPECHECK.md`, `TYPECHECK-vertical.md`, `qc/`); three frames of every beat viewed in both cuts |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`gpt-astra_yeshwanth_16x9.mp4`) | [Drive folder](https://drive.google.com/drive/folders/15rCxwWgcjhdpZEao_KSTuYuSIw1uyuw-?usp=drive_link) | 3840×2160, 27 MB | 258.9 s | `04450d01c0f83203e8366aa99a1554fe7ecd3763668c3afe117e36a09a88deba` |
| Vertical (`gpt-astra_yeshwanth_9x16.mp4`) | [Drive folder](https://drive.google.com/drive/folders/15rCxwWgcjhdpZEao_KSTuYuSIw1uyuw-?usp=drive_link) | 2160×3840, 27 MB | 258.9 s | `c0fb1acdbd3a00de22e48995c960020daedc9b3ff6c5bb4922086488c6256f37` |

The vertical is a native 9:16 cut, not a crop, with the same narration and timing.

| Review step | Status |
|---|---|
| Professor review | pending |
