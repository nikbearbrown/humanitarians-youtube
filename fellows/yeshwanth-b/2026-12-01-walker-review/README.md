# Walker, Reviewed: What It Does, What's Broken, How to Fix It

**Author:** Yeshwanth B. · **Channel:** @HumanitariansAI · **Built:** 2026-12-01
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth B. It is not a recording of me.
**Subject:** Walker, github.com/nikbearbrown/walker, at `origin/main` `a596b23`.

Videos (Google Drive): https://drive.google.com/drive/folders/1_4iAxs4oyW4CPnsfL5uYRmBuaT2fDVj8?usp=drive_link

---

## Subject

A 4:12 ai-explainer, claude-hai channel. It is built on the repo's ai-explainer spine (`skills/make/ai-explainer/SKILL.md`) with the same bookends as my LLM-trust film.

It is a contribution review of Walker, Humanitarians AI's framework for building games with AI agents. It covers what Walker does, three problems I found and reproduced, three proposed fixes, and the next steps.

**Nothing in it has been merged.** Every evidence beat carries a status tag:

- **OBSERVED:** read from the repo or reproduced.
- **PROPOSED:** a fix not yet approved.
- **PENDING:** a maintainer decision.

| Beat | What it shows |
|---|---|
| B00 | Cold open: Claude composer, "Hej, Yeshwanth". The review question is answered in three lines |
| B01 | Hesitant writer: "Walker is a game engine" is corrected to "a publisher" |
| B02–B03 | What Walker is (the loop, `publish.sh`, 3 engines × 2 agents) and the four pieces it publishes |
| B04–B05 | Walker's contribution rule (`CONTRIBUTING.md:13`) as a quote card, then how the review was done |
| B06 | Issue 1: a Bevy repo's design text says Godot and typed GDScript; the Godot guide says C# |
| B07 | Issue 2: two NVIDIA-only packages fail `pip install` on an arm64 Mac; the CPU package installs |
| B08 | Issue 3: no tests, no CI; unfilled placeholders checked and ruled out (0 across all 6) |
| B09–B11 | Three fix cards (proposed); Fix 1's C# vs GDScript default is PENDING |
| B12 | Next steps: issues drafted · fixes proposed · nothing merged yet |
| B13 | Recap page |
| B14 | Your Turn: a reproduce-then-propose prompt, read aloud and discussed |
| B15 | Title outro with the Humanitarians AI wordmark and @HumanitariansAI |

## Evidence

`evidence/run_evidence.sh` reproduces every OBSERVED claim against `origin/main`, read-only, exported with `git archive`.

- It publishes all 6 engine × agent combinations, greps them, and runs the pip dry-runs on Python 3.14.4 and 3.9.6.
- Outputs: `evidence/repo.txt`, `evidence/pip.txt`.
- `FACTCHECK.md` maps each claim to its line.

**Also found:**

- `setup.md:77` says "Requires Python 3.10+". The 3.9 run gives the same result, but 3.9 is below the stated minimum.
- Fix 2 limits the GPU packages to `sys_platform == "linux"`. PyPI also has Windows wheels for both, so Windows users would move to the CPU build. That is worth raising in the issue.

## Human and AI work

**My decisions:** the review, the three issues and fixes, the content brief, and the format: the repo's ai-explainer, consistent with my earlier HAI films.

**Claude (Claude Code):**

- Checked each claim against the repo, and wrote the evidence script.
- Built the `WalkerBoard` scene (Claude skin).
- Wrote the narration timing and both cuts, and these records.

**Corrected during the build:**

- The first cut used the brief's own black-and-white style, and a second followed another reel's shorter structure. This version follows the repo's format.
- A reused quote component carried another reel's hardcoded source line. The quote is drawn with the board's own quote card.
- On the portrait cut, the logo faces and arrow glyphs read as sub-floor text in GATE T.
  - The arrows were resized or reworded.
  - B02's logo column is declared through `qc.typography_regions`, with a reason.

**Not done:** no issue or PR opened; no maintainer has seen this; YouTube 4K processing not checked.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `3a6d397`, with local uncommitted changes: `WalkerReview.tsx` (+ registration, `src/`); logos `icons/logos/bevy`, `icons/logos/babylonjs`. Remotion 4.0.535 (4.0.548 reported as latest; not upgraded) |
| Build | `BUILD-PROMPT.md`: `make_sheet.py` (content from `content.py`) → Kokoro at speed 0.9 → `remotion_scenes.py` → `./art final`; vertical via `./art vertical` + `make_vertical.py` |
| Checks | beat-lint clean; GATE T PASS on both masters (`TYPECHECK.md`, `TYPECHECK-vertical.md`); Gate V 0 BLOCKER / 0 MAJOR on both (`qc/`); `CHECKS-REPORT.md`; frames reviewed by eye and compared with the LLM-trust film |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`walker-review_yeshwanth_16x9.mp4`) | [video](https://drive.google.com/file/d/1G6VWtII2FzrleumNR78HyUE-grZjHliu/view) | 3840×2160, 15 MB | 251.8 s | `a48f2c53934ef1fd9e167940afd461b5543c45675cdd374e4470d480a11153db` |
| Vertical (`walker-review_yeshwanth_9x16.mp4`) | [video](https://drive.google.com/file/d/1feaN8YiLlZUQm4OwL3Y7euv0GijMDdmQ/view) | 2160×3840, 17 MB | 251.8 s | `f8f7b88d52cd1d0d6a8f05a6f8fa0e2c134dd87c5928a9b2bbba253fc3beb633` |

The vertical is a native 9:16 cut, not a crop: same narration and timing, its own page breaks, and the toolkit's 916 compositions for the composer, writer, recap and outro.

| Review step | Status |
|---|---|
| Professor review | pending |
| Maintainer review of the three issues | pending; issues not yet opened |
