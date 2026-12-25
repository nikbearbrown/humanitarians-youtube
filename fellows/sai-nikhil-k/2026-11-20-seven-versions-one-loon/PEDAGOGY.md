# PEDAGOGY — Seven Versions, One Loon

**Reel** `weekly_updates/2026-11-20-seven-versions-one-loon/` · **slug** `claude-sai-seven-versions-one-loon`
**Subject** Gavia's whole release history, 0.1.0 (Sep 15) to 0.6.0 (Nov 24) · **week of** 2026-11-20 (built 2026-12-01, backlog)
**Host** Sai, in his own name · **Voice** Kokoro `am_onyx`, free and local
**Chassis** Remotion + seven image plates of Gavia's own screens, no Manim, nothing paid

---

## The ONE idea

> In ten weeks Gavia went from a Mac app with a Python server inside to a Rust
> app on three systems that sees loons and plants, hears calls and updates
> itself, one change per release, each fixing something the last could not do.
> The loon model never changed: one file, byte for byte, in all seven.

Sai's brief (2026-12-01): "a whole rundown of the evolution of Gavia app as one
video ... a lot of visual changes in the app throughout, rather than
mathematical equations or large chunks of text ... what's changed over the app
from the first release to its recent release ... why." His repo is the content
(CHANGELOG.md is the "why"). He approved the title, filed it under Nov 20, and
chose headless capture (his screen untouched).

## Act structure

| Beat | Act | Pattern | Why |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | Seven versions in ten weeks: what changed on screen, why, and what never changed. |
| B01 | SEVEN FRONT PAGES | plate · flip (7) | The front page of every release, cross-fading one into the next. The overview. |
| B02 | 0.1.0 | plate · pair | First Mac build: the 89% result, the About page; a Python server inside. |
| B03 | 0.2.0 | plate · hero+2 | Python server out, Rust in; Windows + Linux (Swara Joshi's Windows changes and loon count); Settings with dark theme; Help. |
| B04 | ABOUT HALF | `TypesetMath` (2 rows) | 47.2 / 87.9 ≈ 0.54, then 105.3 / 47.2 ≈ 2.2: each new skill is a model file. |
| B05 | 0.3.0 + 0.3.1 | plate · flip (2) | Updates (one switch); 25 photos at once with progress + Stop. Real app frames. |
| B06 | 0.4.0 | plate · frame+tile | Check an audio: red three-second bars; a second tab. |
| B07 | 0.5.0 | plate · pair | Vegnet names the plant (97%); the Model menu. |
| B08 | ONE LOON | `ExecutedData` (3 rows) | Same photo through 0.1.0 Python, 0.2.0 Rust, 0.6.0 Rust: 89.05 / 89.06 / 89.06. |
| B09 | 0.6.0 | plate · hero+2 | The new look vs 0.5.0's Times fallback; the three icons. |
| B10 | VERDICT | `ClaudeVerdictArtifact` | One page. |
| B11 | HANDOFF | `ClaudeComposerAsk` | Walk an everyday app's release notes; check two of the linked notes. |
| B12 | OUTRO | `LogoOutro` | `@HumanitariansAI`. |

## ILLUSTRATE LAW check

Claude UI at B00, B11 and the verdict only. Body beats:
`flip → pair → hero+2 → TypesetMath → flip → frame+tile → pair → ExecutedData → hero+2`.
**Departure, for Sai to see:** plates run back to back (B01–B03, B05–B07)
because he asked for a reel made of the app's own screens. No two adjacent
plates share a layout, and `build_beats.py --check` enforces that. Every beat
has an ordered `show` block.

Math kept to the minimum the series rule needs, as he asked: one two-row
division beat. No other equations, no text cards.

## 9:16

Every Remotion pattern has a `*916` sibling. The seven plates have
re-composed portrait plates in `pantry/` (the flip stays one slot).
Portrait-only edits: none planned.

## Evidence and honesty

- **Every interface shot is that release's own code.** 0.1.0 = commit
  `152e81d` (`frontend/` + `backend/`, last commit of Sep 15, package.json
  0.1.0; there is no v0.1.0 tag). 0.2.0–0.6.0 = `desktop/` at each tag. Each
  was installed from its own lockfile and served by its own vite; captured in
  headless Chromium at the app's window size (1280×880 @2x) by
  `evidence/capture.mjs`. Sai's screen and install were never touched.
- **Every box on those shots is real.** 0.1.0 ran its own FastAPI + ONNX
  backend. 0.2.0–0.6.0's browser preview normally invents detections, so
  `evidence/patch_preview.py` (scratch copies only) makes it show the output of
  Gavia's own Rust `Detector` at that release (`evidence/detect_one.rs`,
  built at v0.2.0 and v0.6.0; the detector code is identical within 0.2.0–0.4.0
  and within 0.5.0–0.6.0, checked with `git diff`).
- **From 0.2.0 on, the page gets the app's own CSP** (tauri.conf.json), so
  Google Fonts are blocked and headings fall back to the system serif, as in
  the shipped app (CHANGELOG 0.6.0: "Headings had been showing in Times").
  0.1.0's tauri.conf.json has no CSP.
- **Reused real-app shots** (sidecars travel): 0.3.1 frames from the 2026-10-02
  screen recordings (the Settings frame cropped so the scratch path, which
  holds the Mac user name, is off screen); audio and Vegnet screenshots from
  the 2026-11-09 backlog session. **Those audio shots were taken in 0.5.0**,
  not 0.4.0, and their credit line says so.
- **Sizes measured, not quoted** (`evidence/versions.out`, `gh api`): 0.1.0
  87,879,427 B (the DMG Sai supplied for 09-18-1), 0.2.0 47,183,690, 0.6.0
  105,264,839. Shown in decimal MB (Finder's unit): 87.9 / 47.2 / 105.3.
- **Same loon** (`evidence/same_loon.out`): photo loon-14 (Jens Freitag, CC
  BY-SA 4.0). 0.1.0 Python 0.890463; 0.2.0 and 0.6.0 Rust 0.890645 (identical);
  gap 0.0182 percentage points; box edges within 0.011% of the image.
  `loon_v1.onnx` is one git blob (`7d1dee4`, 37,927,878 B) in all seven.

### Corrections the reel makes to repo prose

- CHANGELOG 0.2.0 says the macOS download "shrank from 84 MB to 43 MB". Measured:
  87.9 → 47.2 MB (83.8 → 45.0 MiB). The ratio, ≈ 0.54, is what the reel says.
- Release dates: the reel uses CHANGELOG's dates. GitHub's published times for
  0.3.0/0.3.1 (Sep 29 03:50 UTC) and 0.5.0 (Nov 2 01:51 UTC) are the evening
  before in US time; the tags carry Sep 28 and Nov 1.

### Attribution

- **Swara Joshi** — commits `f7a9928` ("Adding changes for windows and adding
  features") and `663feeb` ("Adding count feature for loons"), both in 0.2.0.
  Narrated in B03 by name. **Sai: confirm the wording.**
- Dependabot's three commits are dependency bumps, not narrated.
- Photo: "Eistaucher (Gavia immer)", Jens Freitag, CC BY-SA 4.0. 0.3.1 batch
  photos and the Vegnet photo: credited in DESCRIPTION.md.

## Review checklist

- [ ] Captions name the right release on every screen (audio shots say 0.5.0)
- [ ] No personal path or name visible on any frame
- [ ] Swara Joshi credited as Sai wants
- [ ] B04 and B08 reviewed in both aspects (FACTCHECK.md)

## Narration (spoken, with measured timings)

<!-- NARRATION:BEGIN (generated by fill_narration.py) -->

### B00 · ASK — `ClaudeComposerAsk` · 13.0s measured (43 words)

> Gavia has shipped seven versions in ten weeks. This is Sai. No new feature
> today. Instead, the whole story: what changed on screen, from the first build
> to last week's, and why each change was made. And the one thing that never
> changed.

### B01 · SEVEN FRONT PAGES — `image plate · flip` · 17.2s measured (54 words)

> Here's Gavia's front page in every version. Zero point one, in September. Zero
> point two. Zero point three. Three point one. Zero point four. Zero point
> five. And zero point six, last week. The question at the top never moved: is
> this a loon? Almost everything around it did. One version at a time.

### B02 · 0.1.0 · THE FIRST BUILD — `image plate · pair` · 16.8s measured (60 words)

> Version zero point one, September fifteenth: the first Mac build. Upload a
> photo, and Gavia boxes the loon and says how sure it is: eighty-nine percent.
> Under the hood, a small Python server ran inside the app to do the detecting.
> Besides the check, there was an About page and a list of past checks. That was
> the whole app.

### B03 · 0.2.0 · REWRITTEN IN RUST — `image plate · hero+2` · 17.7s measured (59 words)

> Eight days later, zero point two threw the Python server out. It brought a
> Settings page, with a dark theme, and a Help page. Underneath, the detector
> was rewritten in Rust and runs inside the app itself, so Gavia runs on Windows
> and Linux too, with Windows fixes and a loon count from Swara Joshi. And the
> download shrank.

### B04 · ABOUT HALF — `TypesetMath` · 15.4s measured (49 words)

> By how much? The Mac download went from eighty-seven point nine megabytes to
> forty-seven point two: about half. It didn't stay there. By zero point six it
> was a hundred and five megabytes, more than double, for a good reason: each
> new skill arrived as its own model file.

### B05 · 0.3 · UPDATES AND BATCHES — `image plate · pair` · 17.6s measured (58 words)

> Zero point three, on September twenty-ninth, taught Gavia to update itself. It
> asks GitHub for a newer version, downloads it, and asks you before it
> restarts. One switch in Settings turns it off. The same day, zero point three
> point one let you check up to twenty-five photos at once, with a progress bar
> and a Stop button.

### B06 · 0.4.0 · IT LEARNED TO LISTEN — `image plate · frame+tile` · 14.6s measured (50 words)

> A month later, zero point four learned to listen. Check an audio opens a
> recording and marks each three-second stretch where a loon calls, in red.
> Click one to hear it. The listening model is Bird Net with a loon classifier
> on top, and the menu got its second tab.

### B07 · 0.5.0 · A SECOND SUBJECT — `image plate · pair` · 16.4s measured (51 words)

> Two days after that, zero point five gave Gavia a second subject. Veg Net
> looks for four invasive lake plants, and names the species on every box:
> purple loosestrife, ninety-seven percent. You pick it from a new Model menu,
> Loon Net or Veg Net, and the page's question changes with it.

### B08 · ONE LOON — `ExecutedData` · 17.5s measured (59 words)

> Through all of it, one thing never changed: the loon model. It is the same
> file, byte for byte, in all seven versions. We ran this photo through zero
> point one's Python server, then through the Rust core of zero point two, and
> of zero point six. Eighty-nine percent every time, less than two hundredths of
> a point apart.

### B09 · 0.6.0 · A NEW LOOK — `image plate · hero+2` · 18.3s measured (60 words)

> And last week, zero point six: a new look, in the Humanitarians AI style. One
> typeface, warm white, near-black, and one deep red. Before, headings showed in
> Times, because the old fonts came from Google, and the app's security rules
> block that. Now the font ships inside the app. Even the icon changed: the same
> loon, inside a detection box.

### B10 · VERDICT — `ClaudeVerdictArtifact` · 14.9s measured (48 words)

> So: seven versions in ten weeks. Gavia went from a Mac app with a Python
> server inside to a Rust app on three systems that sees loons and plants, hears
> calls, and updates itself. Each version added one thing the last couldn't do.
> The loon model never changed.

### B11 · HANDOFF — `ClaudeComposerAsk` · 11.1s measured (41 words)

> Your turn. Pick an app you use every day, and ask an assistant to walk its
> release notes from version one: what changed on screen, and why? Then open two
> of the notes it links, and check its answer against them.

### B12 · OUTRO — `LogoOutro` · 2.9s measured (5 words)

> Seven versions, one loon. Sai.

**Total: 637 words** → 193.3s measured (3:13). Audio remains the master clock.

<!-- NARRATION:END -->

---

VERDICT: __________ — reviewer: ___ date: ___
