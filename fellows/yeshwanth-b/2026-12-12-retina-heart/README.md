# What Your Eyes Say About Your Heart: AI That Reads the Retina

**Author:** Yeshwanth Balaji · **Channel:** @HumanitariansAI · **Built:** 2026-12-12
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth Balaji. It is not a recording of me.
**Subject:** AI that estimates heart risk from a photo of the retina ("oculomics"). The film centres on Mediwhale's Dr. Noon CVD, FDA 510(k) K262958, decision date 23 November 2026.

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/1ZzAXtA8plVpEL3ZGO1x0IEhy6jTjSk7_?usp=drive_link

---

## Subject

This is a 4:11 ai-explainer for the claude-hai channel. It is for general viewers and students who want to understand a new tech-and-health tool and how to use it sensibly. It is built on the repo's ai-explainer spine (`skills/make/ai-explainer/SKILL.md`), with the same opening and closing as my LLM-trust and TrojanPony films.

Why this topic: retinal cameras are already in many clinics, the FDA cleared Mediwhale's heart-risk software on 23 November 2026, and the FDA's own summary is a primary source that states both the results and the limits. It could be widely used soon, and the limits are easy to check.

| Beat | What it shows |
|---|---|
| B00 | Cold open: Claude composer, "Ola, Yeshwanth"; the question answered in three lines |
| B01 | Hesitant writer: "diagnose heart disease" is corrected to "estimate heart risk"; "AI reads the vessels. Your doctor decides." |
| B02 | Why the eye: a drawn eye, a camera flash, through the pupil to a drawn retina whose vessels draw on; "No needle", "No blood test"; "Oculomics" |
| B03 | The 2018 Google study: 284,335 patients; age within 3.26 years, sex 0.97 AUC, smoking 0.71, systolic blood pressure within 11.23 mmHg, major heart events 0.70 (SCORE calculator 0.72) |
| B04 | The FDA record (K262958, Mediwhale logo) and the device flow: photo + age + sex, then AI model, then statistical model, then low / moderate / high 10-year risk |
| B05 | Who it is for: adults 45 to 79, no prior ASCVD, two named cameras, prescription only; the FDA "not intended to replace" quote |
| B06 | The MESA test: 4,624 adults, 9.1 years, 406 first events; bars grow to 2.8%, 9.7%, 20.1% |
| B07 | Limits: c-index 0.695 (95% CI 0.671–0.718); it overestimates (1.12–1.14) where AHA PREVENT underestimated (0.58–0.71); not established in atrial fibrillation or heart failure |
| B08 | Why it could bloom: the Mediwhale CEO quote; FDA-cleared (10-year heart risk) vs research stage (heart attack, stroke, kidney failure, WashU OCTCube-M) |
| B09 | How to use it: three steps, and the FDA "further evaluation" quote |
| B10 | Recap: "A clue from your eye, not a verdict." |
| B11 | Your Turn: a prompt to explain a result and draft questions for a doctor, read aloud and discussed |
| B12 | Title outro with @HumanitariansAI in the Claude serif |

## Sources and evidence

- **Primary:**
  - U.S. FDA 510(k) record and summary for K262958.
  - Poplin et al., *Nature Biomedical Engineering* 2018 (arXiv 1708.09843).
- **Secondary:**
  - Mediwhale's November 2026 press release.
  - Washington University's June 2026 release on OCTCube-M.
  - Ghenciu et al., *Biomedicines* 2024, for the definition of "oculomics".
- `SOURCES.md` lists every URL. `evidence/` holds the files as downloaded, plus the extracted text.
- **Check:** `make_sheet.py` checks all 44 on-screen values against those saved files and stops the build if any is missing. `FACTCHECK.md` maps each value to its source.
- **Where the wording differs from the sources (`FACTCHECK.md`):**
  - Plain-language glosses, such as "a first heart attack or stroke" for "ASCVD event". The source term stays on screen.
  - The film does not call the device the first of its kind. The FDA record names an earlier predicate device, CaRi-Heart (DEN250042).
  - The WashU work uses 3D OCT scans, not colour photos. It is labelled "research stage", and no numbers are shown for it because the release gives none.
  - It uses the FDA decision date, not the press-release date.

This film is not medical advice, and it says so: the device gives clinicians an estimate, and decisions stay with a doctor.

## Human and AI work

**My decisions:**

- The brief: an AI topic in tech and health that is fascinating and could be the next big thing in use.
- The choice of this device and story from the options researched.
- The format: the repo's ai-explainer, consistent with my earlier HAI films.

**Claude (Claude Code):**

- Researched candidate topics and found the FDA clearance.
- Downloaded and extracted the primary sources and checked each claim against them.
- Wrote `src/RetinaHeart.tsx`: seven concept scenes, each with a native 9:16 layout, in the Claude palette with the handle as serif text. The retina and eye are drawn illustrations, labelled "Illustration".
- Added the Mediwhale logo to the toolkit (`src/logos/mediwhale/`), from the company's own header wordmark.
- Wrote the narration timing, both cuts, and these records.

**Corrected during the build (`CHECKS-REPORT.md`):**

- GATE T read the first, orange retina drawing as low-contrast terracotta accent text. The retina is now pink-red, outside the accent colour.
- Gate V then flagged the lighter pink as low contrast, so it is now a mid-tone.
- One vein shade sat inside the checker's ink tolerance and read as small text, so it was shifted.
- Gate V flagged underfilled frames:
  - On 16:9, the outro now shows the full title on three lines.
  - On 9:16, two pages gained their source line, and the recap gained one line from the FDA summary.
- Five 9:16 pages were re-laid out after reading frames.
- The checkers were not changed.

**Not done:**

- YouTube 4K processing has not been checked.
- The film has not been reviewed by a clinician.

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, Remotion 4.0.549, with local uncommitted changes: `RetinaHeart.tsx` (+ registration, `src/`), `icons/logos/mediwhale`. The outro uses the `ChannelTitleOutro` `handleStyle` / `gap` options added for TrojanPony |
| Build | `BUILD-PROMPT.md`: `make_sheet.py` → Kokoro at speed 0.9 → `remotion_scenes.py` → `./art final`; vertical via `./art vertical` + `make_vertical.py` |
| Checks | beat-lint clean on both; GATE T PASS on both masters (`TYPECHECK.md`, `TYPECHECK-vertical.md`); Gate V 0 BLOCKER / 0 MAJOR on both (`qc/`); frames of every beat reviewed by eye |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`retina-heart_yeshwanth_16x9.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1ZzAXtA8plVpEL3ZGO1x0IEhy6jTjSk7_?usp=drive_link) | 3840×2160, 20 MB | 251.4 s | `fe494d3560fa51582af63fdb1a9f462ab35162144eeb4517d5b38304ea73337b` |
| Vertical (`retina-heart_yeshwanth_9x16.mp4`) | [Drive folder](https://drive.google.com/drive/folders/1ZzAXtA8plVpEL3ZGO1x0IEhy6jTjSk7_?usp=drive_link) | 2160×3840, 20 MB | 251.4 s | `ff2cbaff922f9f657415f380e7eed22629d118385a8d9a2217112e60a27a395c` |

The vertical is a native 9:16 cut, not a crop. It keeps the same narration and timing, has its own layouts, and uses the toolkit's 916 compositions for the composer, writer, recap and outro.

| Review step | Status |
|---|---|
| Professor review | pending |
