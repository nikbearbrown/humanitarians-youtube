# Walker Weekly Update: The Mac Fix and the Asset Ledger

**Project:** Walker (github.com/nikbearbrown/walker) · **Project manager:** Nik Bear Brown
**Week:** December 7–13, 2026 · **Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)

**Author:** Yeshwanth Balaji · **Channel:** @HumanitariansAI · **Built:** 2026-12-07
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth Balaji. It is not a recording of me.
**Subject:** Walker, github.com/nikbearbrown/walker: main `a596b23`; Issue #1 and PR #2 (`fix/macos-requirements`, head `687356c`); Issue #3 (ledger proposal).

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/138kAwhOLhUc0BtKCrIvhff46KC8HyHep?usp=drive_link

---

**This week's report:** [REPORT.md](REPORT.md): what I did, links to Issue #1, PR #2 and Issue #3, and the test results.

---

## Subject

A 4:35 ai-explainer for the claude-hai channel. It is built on the repo's ai-explainer spine
(`skills/make/ai-explainer/SKILL.md`), with the same opening and closing as my Walker review and LLM-trust films.

This is the weekly update on my Walker work. It has two parts:

- **This week:** the macOS install fix, shipped for review as PR #2 and not merged.
- **Next:** a proposal for one ledger record per generated asset, so the GDD's sources table and the spend come
  from a record, not from the agent's memory.

Every evidence beat carries a status tag:

- **OBSERVED:** read from the repo or reproduced.
- **PROPOSED:** not merged or not built.
- **PENDING:** a maintainer decision.

| Beat | What it shows |
|---|---|
| B00 | Cold open: Claude composer, "Ciao, Yeshwanth"; the update is answered in three lines |
| B01 | Hesitant writer: "The Mac fix: merged" is corrected to "in review" |
| B02 | The problem: `requirements.txt` on main and the recorded failing install (exit 1) |
| B03 | The fix: platform markers, so NVIDIA packages install on Linux and Windows and a Mac gets CPU `onnxruntime`; 2 files |
| B04 | Tested on a Mac: install exit 0, imports OK, CoreML available, then the real test image and its RGBA cut-out |
| B05 | Status: branch, Issue #1, PR #2, all open; nothing merged yet |
| B06 | The GDD rule: one row per asset (`w4.md:27-31`); an unknown license does not ship |
| B07 | What `asset_gen.py` knows (model, prompt, reference, cost) and what it keeps (a path and a cost) |
| B08 | Spend: confirmed before generating (`SKILL.md:92`), never totalled; the search finds 0 hits |
| B09–B11 | The proposal: the ledger flow, why it matters, how small it is (proposed) |
| B12 | One question for the maintainers: record only, or record plus a spend cap? (pending) |
| B13 | Recap page |
| B14 | Your Turn: a provenance prompt, read aloud and discussed |
| B15 | Title outro with @HumanitariansAI in the Claude serif |

## Evidence

`evidence/run_evidence.sh <scratch-dir>` reproduces every OBSERVED claim. It clones Walker main and the PR branch
into a scratch folder. It pushes nothing and calls no paid API: `asset_gen.py` is read, never run.

| Output | What it records |
|---|---|
| `fix.txt` | main's requirements, the PR diff (2 files, +5 −2) and a platform-marker check (Linux / Windows → GPU packages, Darwin → `onnxruntime`) |
| `main-install.txt` | main's requirements in a fresh venv: exit 1 with the `onnxruntime-gpu` errors |
| `mac-test.txt` | the PR's requirements in a fresh venv on an arm64 Mac, Python 3.14.4: exit 0, `onnxruntime 1.32.0` only, imports OK, providers including CoreML, and `rembg_matting.py` exit 0 with an RGBA output (corner alpha 0, centre 254) |
| `test-in.png`, `test-out.png` | the generated test image and the real cut-out, shown in B04 as they are |
| `ledger.txt` | the GDD rules, what `asset_gen.py` knows and prints, `SKILL.md:92/96/116-124`, the 0-hit searches, and the issue/PR listing |

`FACTCHECK.md` maps each claim to its line. It also lists three places where I tightened the brief's wording:

- **The 3D resume sidecar:** "nothing is written down" now says that 3D jobs write a resume sidecar.
- **"4 lines":** the PR is 3 requirement lines plus a 1-line setup note.
- **"Confirmed once":** `SKILL.md:92` says to confirm before generating.

**Also worth knowing:**

- `CONTRIBUTING.md:13` says not to open a PR without an approved issue. Issue #1 has no approval comment on GitHub,
  but PR #2 is open. If the approval happened elsewhere, it is worth noting on the issue.
- Linux and Windows were not tested. The marker check shows that they still resolve the same GPU packages.

## Human and AI work

**My decisions:**

- The Mac fix: Issue #1 and PR #2.
- The ledger proposal and its open question.
- The 17-slide content brief.
- The format: the repo's ai-explainer, consistent with my earlier HAI films.

**Claude (Claude Code):**

- Checked each claim against the repo and GitHub, and wrote and ran the evidence script, which re-ran my Mac test.
- Extended the `WalkerBoard` scene: an image block, a vertical flow, per-line code reveals, a 1 px card inset, and `bugText` (the channel handle as a serif wordmark in place of the logo image).
- Added `handleStyle` to `ChannelTitleOutro` (`src/ChannelTitleOutro.excerpt.tsx`), so the outro shows the handle in the serif with no logo.
- Wrote the narration timing and both cuts, and these records.
- Built `slides.html` from my 17-slide brief, with the same wording corrections as the film.

**Corrected during the build:**

- GATE T flagged three items, and each was fixed:
  - The B06 eyebrow ended on "for".
  - A serif "W" sat 1 px outside title-safe on B10.
  - A sub-floor "→" was on portrait B04.
- At my request, the Humanitarians AI wordmark image was removed from every page and the outro. The handle "@HumanitariansAI" now appears in the Claude serif throughout, matching the writer and recap bylines.
  - On portrait, the handle takes the top row at 86 px, the GATE T floor.
  - The status tag moves to the eyebrow row, and the portrait eyebrows are the section names (This week / Next / Proposal).
- The portrait pages that overflowed in preview were split.

**Not done:**

- The ledger is not built. Its issue (#3) was filed after the video was built, so `FACTCHECK.md` still says "no issue filed yet".
- No maintainer has seen this.
- YouTube 4K processing has not been checked.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, Remotion 4.0.549, with local uncommitted changes: `WalkerReview.tsx` (+ registration, `src/`), `ChannelTitleOutro` `handleStyle` in `BackgroundAgents.tsx` |
| Build | `BUILD-PROMPT.md`: `make_sheet.py` → Kokoro at speed 0.9 → `remotion_scenes.py` → `./art final`; vertical via `./art vertical` + `make_vertical.py` |
| Checks | beat-lint clean on both; GATE T PASS on both masters (`TYPECHECK.md`, `TYPECHECK-vertical.md`); Gate V 0 BLOCKER / 0 MAJOR on both (`qc/`); `CHECKS-REPORT.md`; frames reviewed by eye |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`walker-weekly_yeshwanth_16x9.mp4`) | [Drive folder](https://drive.google.com/drive/folders/138kAwhOLhUc0BtKCrIvhff46KC8HyHep?usp=drive_link) | 3840×2160, 15 MB | 275.4 s | `6ee3f1a05907b66d423f3c3d7bb031970fc67009e031fc6546cd292fde66d820` |
| Vertical (`walker-weekly_yeshwanth_9x16.mp4`) | [Drive folder](https://drive.google.com/drive/folders/138kAwhOLhUc0BtKCrIvhff46KC8HyHep?usp=drive_link) | 2160×3840, 18 MB | 275.4 s | `15132a150bfc9e92a9f93f9c39da5493b158d66dac518be59384dc160133ae1e` |

The vertical is a native 9:16 cut, not a crop. It keeps the same narration and timing, has its own page breaks,
and uses the toolkit's 916 compositions for the composer, writer, recap and outro.

| Review step | Status |
|---|---|
| Professor review | pending |
| Maintainer review of PR #2 | pending |
| Maintainer approval of Issue #3 (ledger) | pending |
| Maintainer decision: record only vs record + spend cap | pending |
