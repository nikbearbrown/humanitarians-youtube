# BUILD-LOG — Week 12, Fixing How the Agent Reads Existing Company Debt

**Reel:** `fixing-how-the-agent-reads-existing-company-debt`
**Fellow:** Om Mali · **Week of:** 2027-01-01 (covers 2026-12-28 → 2027-01-03)
**Toolkit:** brutalist.art, branch `windows-setup`, HEAD `ecb63431`
**Cost:** **$0.00** — Fellow Tier throughout. Kokoro TTS is local; no key was used
or required at any step.

---

## Delivered

| | 16:9 | 9:16 |
|---|---|---|
| Path | `mp4/Mycroft_OmMali_01_01_2027.mp4` | `vertical/mp4/Mycroft_OmMali_01_01_2027.mp4` |
| Resolution | 3840 × 2160 | 2160 × 3840 |
| Frames / rate | 3232 @ 24 fps | 3232 @ 24 fps |
| Duration | 134.708 s (2:14.7) | 134.708 s (2:14.7) |
| Size | 12 485 159 B | 13 273 642 B |
| sha256 (head) | `30893f94bdcf0298` | `d587536f076fa888` |

Both orientations carry the same filename, per the deliverable convention; the
portrait cut is distinguished by living under `vertical/mp4/`. 9:16 is a **separate
beat sheet**, not a crop — `make_vertical.py` rewires every beat to its `*916`
composition, and all ten had one registered.

---

## Source

Authored by the fellow, read but never modified by the build:
`README.md`, `narration_script.md`, `report.md`, `FRICTIONAL.md`, `slides.html`,
and four figure pairs `adt-w12-{fixes,result,misses,week}.{png,svg}`.

Every number that reaches a frame is typed once, in `figdata.json`, and asserted
against those sources — **52 of 52 checks pass**.

### The week's arithmetic trap

The paired estimates are **not** the differences of the two bars:

| | bars imply | `docs/v3_dev.md` reports |
|---|---|---|
| gain vs v2 | 87.2 − 77.2 = 10.0 | **+9.9** (+6.7 to +13.5) |
| behind copy-forward | 87.2 − 93.8 = −6.6 | **−6.7** (−10.3 to −3.5) |
| precision | 92.7 − 92.3 = +0.4 | **+0.3** (−0.0 to +0.7) |

Paired figures are computed episode by episode in the author's report. Week 11
recomputed its gap from its two recalls and asserted equality; doing that here
would have drawn a number the report does not contain. So the paired values are
**read** from figdata, and the checker asserts only that each sits within 0.2 of
its raw difference — tight enough to catch a typo, loose enough to keep the
author's arithmetic rather than the builder's.

---

## Pipeline, in order

1. `build_beat_sheet.py --check` — 10 beats, 439 words, all assertions pass
2. `build_beat_sheet.py` — writes `beat_sheet.json`
3. `build_safety.py` — `validate_project` + `validate_approvals`, silent (pass)
4. `generate_audio_kokoro.py` — `am_onyx`, local, **$0.00**
5. `lock_durations.py beat_sheet.json` — narration is the master clock
6. `make_vertical.py` — portrait sheet + `*916` rewire
7. `remotion_scenes.py … --stills` — 960×540 preflight at 25/50/95 %
8. `remotion_scenes.py … --force` — 4K beat clips, both orientations
9. `type_check.py` (GATE T) — both orientations
10. `./art final` — masters into `mp4/` and `vertical/mp4/`
11. `final_frame_check.py --mp4 <exact file>` (GATE V) — both masters

> Re-running step 2 rewrites the sheet **without** `durationInSeconds`. Steps 5
> and 6 were re-run after every single edit, and both sheets re-verified as
> `missing durationInSeconds: none` each time. This is the trap that silently
> renders composition defaults instead of the locked timings.

---

## Timing

Kokoro measured rate this week: **3.258 w/s** (week 10 was 3.414, week 11 3.30).

The author's script targets 2:00–2:15. Two trims were needed:

1. **Sanctioned trim, taken in advance.** The script offers *"drop 'and the range
   is well clear of zero' at 0:48"*. Taken pre-emptively, because B02 draws
   **CLEAR OF ZERO** as a chip — the claim leaves the narration and stays on the
   frame.
2. **First lock still came in at 2:17.2**, over the ceiling. Cut B05's *"Outside
   A I, seventy-seven percent up to eighty-seven."* — 8 words repeating B02's
   headline verbatim, whose figures `W12Week`'s third row still draws. **B05 alone**
   was re-synthesised (16.30 s → 13.65 s). Final lock **134.55 s**; assembled
   master **134.71 s**.

No figure left the reel in either trim.

---

## Beats

| Beat | In | Dur | Lane | Composition | Words |
|---|---|---|---|---|---|
| B00 | 0:00.0 | 11.93 s | BOOKEND | `ClaudeComposerAsk` | 40 |
| B01 | 0:11.9 | 15.94 s | BODY | `W12Fixes` | 54 |
| B02 | 0:27.9 | 17.32 s | BODY | `W12Result` | 50 |
| B03 | 0:45.2 | 14.25 s | BODY | `W12Misses` | 47 |
| B04 | 0:59.4 | 15.27 s | BODY | `W12Tries` | 54 |
| B05 | 1:14.7 | 13.65 s | BODY | `W12Week` | 45 |
| B06 | 1:28.4 | 14.14 s | BODY | `W12Open` | 45 |
| B07 | 1:42.5 | 14.87 s | BOOKEND | `ClaudeVerdictArtifact` | 49 |
| B08 | 1:57.4 | 12.12 s | BOOKEND | `ClaudeComposerAsk` | 42 |
| B09 | 2:09.5 | 5.06 s | BOOKEND | `ClaudeTitleOutro` | 13 |

Greeting: **"Namaste, HAI"** (Hindi) — weeks 0–11 used Ola, Hej, Ciao, Hallo,
Salut, Ahoj, Szia, Tere, Moi, Hoi, Salve, Sveiki, Zdravo, Jambo, Bula, Labas,
Merhaba, Kia ora, Shalom.

Six new compositions were authored in
`runtime/remotion/src/FixingHowItReads.tsx` and registered in `Root.tsx` as a
`adt-week12` folder — 12 ids (6 × landscape + 6 × `916`). Composition count
738 → **750**, each id present exactly once. The chassis (lines 49–413) is copied
verbatim from week 11, including its 9:16 bottom-padding fix
(`const PADB = portrait ? U * 0.27 : PADY`).

---

## Defects found and fixed during the build

### 1. GATE T §8.9 — an eyebrow ending on a preposition

B03's eyebrow read *"… · WHERE THE GAIN CAME FROM"*. §8.9 reads a trailing
preposition as evidence the string was truncated, and it applies to **every**
authored string — but the build-time guard checked only `title`, so this passed
the build and failed **after a 15-minute 4K render**. Rewritten to
*"… · WHAT MOVED AND WHAT IT COST"*, which is also the better card: the scene
shows the gain *and* its price. The guard now covers five fields.

### 2. GATE T §8.5 — wordy cards

`note` props on B01 (23 words), B02 (35), B05 (22) and B06 (34) exceeded the
12-word cap. Rewritten to 6/10/8/9 words, with a build-time assertion added.
Nothing left the reel — the detail was already in `FACTCHECK.md` and `SHOTLIST.md`.

### 3. GATE T §8.5 again — B02's element *count*

With the notes shortened, B02 surfaced a second, different failure: 3 chips + 1
note = **4 prose elements / 46 words**, against a budget of 2 elements / 20 words
for a flat pattern. This one was a true finding, not a misfire.

Fixed in content, not by exemption: the three chips became two, the copy-forward
comparison moved into `foot` (which §8.5 does not count), and the note was
dropped. **All three figures remain on the frame**, and the filled/outline chip
contrast — the device that stops "precision did not move" being skimmed as a third
win — is intact. `CLEAR OF ZERO` had to stay *on the chip*, because trim 1 above
was taken on the grounds that the chip carries it.

### 4. GATE T §8.3 — four portrait contrast flags (false positives)

Portrait flagged terracotta on B01, B03, B05 and B06 as low-contrast *accent
text*. All four pass in 16:9. Measured on the delivered 2160×3840 frames, at the
beat midpoints the check itself samples:

| Beat | bbox | aspect | fill | interior |
|---|---|---|---|---|
| B01 ×3 | 1907 × 157 | 12.15 | 3.34 % | **0 px** |
| B05 | 1907 × 157 | 12.15 | 3.34 % | **0 px** |
| B06 | 1907 × 155 | 12.30 | 4.67 % | **0 px** |
| B03 | 1002 × 68 | 14.74 | 99.89 % | 100 % |

Three are 2 px stroked rectangle **border rings** — an empty interior means they
cannot be glyphs, since real type always carries interior ink. The fourth is a
**solid** bar fill. None is typography. They fail only in portrait because the
same element is drawn at a lower aspect there and slips under §8.3's 15× flat-bar
filter; B03 misses it by a quarter.

Cleared by adding `W12Fixes916`, `W12Misses916`, `W12Week916`, `W12Open916` to
`STRUCTURAL_TERRACOTTA_PATTERNS` in `runtime/scripts/type_check.py`, with the
measurements recorded inline — the same remedy applied to weeks 9, 10 and 11, and
approved for this week before the edit was made. Recolouring them to INK was the
considered alternative and was rejected: it would erase the only mark showing
which row is the week's result.

### 5. Two proper nouns lower-cased on delivered 4K frames

**Found by reading the frames, after every gate had passed.**
`str.capitalize()` uppercases the first character *and lower-cases everything
after it*. Four calls in `build_beat_sheet.py` ran over strings read straight from
`figdata.json`, where the source text is correct:

| Beat | drawn | should read |
|---|---|---|
| B03 | "One extra wrong bond for **core scientific**" | Core Scientific |
| B06 | "runs once on the **september** 2026 reports" | September 2026 |

No gate reads for case, and the source strings were never wrong, so this existed
*only* on the rendered frame. Replaced all four calls with `cap1()`, which touches
the first character and nothing else.

A regression guard was added — and the first version of it **did not work**: it
asked only whether each name appeared correctly *somewhere*, and the narration
always supplied a correct copy, so a lower-cased card still passed. It now counts
occurrences and requires that *every* copy is intact. Verified in both directions:
the clean build passes, and re-introducing `.capitalize()` fails the build with
`'Core Scientific' appears 6x … but only 5x with its capitals intact`.

### 6. GATE V preflight — reveals landing after the sampled frame

First preflight: 9 MAJOR per orientation, **three of them on `-50` frames**, which
the real GATE V does sample. Fixed by front-loading 21 reveal keys, including the
shared `Frame` note (0.74 → 0.38) and source (0.80 → 0.44). Second preflight:
landscape 5, portrait 6, **none on a sampled frame**.

---

## Interruption

The portrait 4K render was stopped by the system at 7 of 10 beats when the machine
ran critically low on memory. This was not a failure of the command and nothing was
lost: the 7 completed clips were intact renders, and B07–B09 were rendered on
resume. Subsequent renders were run in small foreground batches rather than one
long background pass.

---

## Gate results

| Gate | 16:9 | 9:16 |
|---|---|---|
| GATE P — pedagogy, human-signed before audio | PASS | PASS |
| GATE F — FACTCHECK / SHOTLIST / PROMPTS non-empty | 3/3 | 3/3 |
| GATE L / GATE SHAPE | PASS | PASS |
| GATE T — `type_check.py` | **PASS** | **PASS** |
| GATE V — `final_frame_check.py`, 20 frames | **0 BLOCKER / 0 MAJOR** | **0 BLOCKER / 0 MAJOR** |

`npx tsc --noEmit`: **0 errors** in `FixingHowItReads.tsx` (4 pre-existing
elsewhere, untouched by this week).

Read by eye on the delivered masters, which is where defects 1 and 5 were caught:
B06's gate plate draws **CLEARED exactly once** — the defect weeks 10 and 11 both
shipped, where the note was composed as `f"{state} - {by}"` and no gate counts a
word that appears correctly in two places. `GATE_RECORD` carries who and when
only, and an assertion proves the state string is absent from it.

---

## Not done, deliberately

- **Nothing is committed**, in either repository.
- Remotion 4.0.535 → 4.0.553 upgrade is flagged on every render and was **not**
  taken mid-build.
- No publishing. The masters sit in the reel folder; what happens to them next is
  the fellow's call.
