# QC-VERIFY — agentic-pipeline-week-1

**This is NOT a `staged.json`.** No staging machinery exists in this repo
(`./art post`, `youtube/TOPOST/` and the `staged.json` writer live in the private
`brutalist.yt` sibling — see `docs/PUBLISHING.md`). Re-confirmed this session:
`./art` has no `post` subcommand (`art:37-105` has `todo`, `run`, `shorts`,
`vertical`, `approvals`, `final`, `doctor`, `smoke`, `keys` — no `post`), there is
no `youtube/` directory in the toolkit, and `TOPOST` / `staged.json` appear only
as prose in `RENDER-4K-AND-UPLOAD.md`, `RENDER-TARGETS.md` and
`docs/PUBLISHING.md` — never as code. `RENDER-4K-AND-UPLOAD.md`'s own banner says
so. The values below are direct measurements taken by Claude with ffprobe, PIL
and the toolkit's own Gate V, recorded here because the real QC record could not
be produced. **A publisher must NOT treat this file as the handoff contract.**

Verified: 2026-09-21 (third cut, current) · master md5 `aceafa57188217e1abb677991c104b14`
· sha256 `d2865d981e58464b31f118b5f997cf7772f93064d24ef8c8872c565b4d1e4f5e`

**Cut history** — each superseded file was overwritten in this folder and in
`<toolkit>/renders/`; only the third cut exists on disk:

| Cut | Date | md5 | Duration | Why replaced |
|---|---|---|---|---|
| 1 | 2026-09-20 | `aeaef143…` | 173.58s | Author requested the B03 "source URL" wording fix |
| 2 | 2026-09-21 | `6f565795…` | 173.88s | Author requested the matching B01 provenance fix |
| **3** | **2026-09-21** | **`aceafa57…`** | **174.63s** | **current** |

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master: `width=3840 height=2160`, h264, yuv420p, 24/1 fps |
| `all_beats_4k` | **true** | all 18 beat files (9 `media/` + 9 `clips/`) probed individually = `3840,2160`; **0 exceptions** |
| `markers_clean` | **true** | Gate V 0 BLOCKER / 0 MAJOR on the master, **plus** full-res corner crops at t=10.6s / 74.6s / 169.8s (re-measured on each cut; beat starts shift as narration lengths change). Timecode region (top-right, 1100×280 at x=2740) measures **0.00% dark pixels, min luminance 248** in all three. The identical crop against the slate measures **9.0% dark, min 93–100** at the same three timestamps — which proves the crop coordinates actually catch markers when present. Bottom-left beat-label region is 0.00% at t=10.6/169.8; the 0.76% at t=74.6 was inspected visually and is B03's own `sparkLine` ("The code speaks."), reel content, not a label |
| `gate_t` | **n/a — gate absent** | `TYPECHECK.md` appears only in SKILL.md prose; not wired into `run.sh` or `compile.py`. Never ran, so cannot be "pass" |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/agentic-pipeline-week-1.mp4`
- Copy: `<this folder>/agentic-pipeline-week-1.mp4` (md5 identical, verified after copy)
- 174.63s (2:55) · h264 · yuv420p · 24fps · 9,865,848 bytes
- Audio: AAC stereo 48kHz · per-beat timeline, source audio preserved
- 9/9 beats filled, 0 slates, all REMOTION
- `renders/agentic-pipeline-week-1.verified.json` records `status: ready`, the
  master sha256 (matches the hash above), and `input_sha256` for all 18 inputs
  (9 `media/` beats + 9 `mp3/` narration files)
- **Filename note:** `RENDER-4K-AND-UPLOAD.md` §Part 1 Step 2 says `./art final`
  produces `<slug>-cut.mp4`. It does not — `compile.py` writes `<slug>.mp4`. The
  doc is stale on this point; weeks 2–5 carry the same `<slug>.mp4` name.

## Caveats carried into this build

1. **Gate V on the draft reported 18/18 `edge-bleed` BLOCKERs** — all one
   signature ("crosses the title-safe right/top edge"). False positive: it was
   measuring the review cut's own burned-in corner markers. Verified by cropping
   the flagged region, which contained the timecode `00:01:13.708`. The clean
   master returns **0 BLOCKER / 0 MAJOR**. Same behaviour as weeks 2–5.
2. **`./art final` logs `drawtext: yes` on the master anyway.** Markers were
   verified by cropping the corners at full resolution with a slate control, not
   by trusting that line. See the `markers_clean` row.
3. **Two real Gate V MAJORs were found and fixed before the master** — and they
   were only visible because the draft's `edge-bleed` BLOCKERs were stripped
   first. Gate V keeps one defect per frame, so a draft's `MAJOR=0` proves
   nothing. Pre-testing with
   `python runtime/qc/final_frame_check.py --frames-dir <marker-free PNGs>`
   (frames extracted straight from the `media/` renders) caught
   `B05 low-contrast 0.29 < 0.30` and `BVDT underfill 45% < 55%` **without
   spending a 4K final pass.** Both were reel content, not toolkit bugs; see
   `FACTCHECK.md` §Copy changes. Sequence measured: 4 MAJOR → 2 → 0.
4. **Toolkit bug, same as weeks 3–5.** `./art final` dies with
   `'charmap' codec can't decode byte 0x8f` because `require_paperwork()` in
   `runtime/scripts/build_safety.py:211` calls `p.read_text()` with no
   `encoding=`, so a cp1252 locale cannot read a `FACTCHECK.md` containing the
   ⚠️ glyph its own format prescribes. Run with `PYTHONUTF8=1`; the toolkit was
   not modified, because this repo is the public shippable one.
5. **B00 failed on the first pass** with a transient Chrome connect timeout
   (`TimeoutError: Timed out after 25000 ms while trying to connect to the
   browser`) on the session's first render. Because `remotion_scenes.py` returns
   exit 2 on any beat failure and `run.sh` runs under `set -e`, this **killed the
   whole run before `compile.py` executed** — no draft was produced on that pass.
   A targeted `--only B00` re-render succeeded first try. Worth knowing: one
   flaked beat costs the entire review compile.
6. **The Kokoro model is not in this toolkit copy.** `runtime/models/kokoro/` is
   empty in `brutalist.art-main1`; the files live in `Downloads/brutalist.art-main/`.
   Audio was generated by pointing `KOKORO_MODEL` / `KOKORO_VOICES` at that copy
   rather than re-downloading 330MB.
7. **Motion histogram advisory** (non-blocking): `remotion` carries 9/9 beats
   (100%), over the ~40% single-language cap in `MOTION.md`. Weeks 2–5 shipped
   the same profile.
8. **⚠️ The outro handle is wrong for this channel, and ships that way by author
   decision.** BOUT renders `@NikBearBrown`; the sheet specifies
   `handle: "@HumanitariansAI"` and a subline, and **both props are silently
   ignored** — `ClaudeTitleOutro` hardcodes `const HANDLE = '@NikBearBrown'` and
   renders no subline, per `OUTRO-LOCK.md`. That doc's §Scope says the card is for
   claude-liam / @NikBearBrown reels **only** and that other channels (it names
   **hai**) "NEVER get this card, handle, or mascot". Weeks 2–5 shipped
   `@HumanitariansAI` **with** a subline, because the older toolkit copy's
   component took `handle`/`subline` as real props — so this is a regression
   against the beat sheet's contract, not an authoring error. The author was
   shown both renders on 2026-09-20 and chose to ship as-is.
   **A publisher should know the outro contradicts `metadata.channel`.**
   `RENDER-4K-AND-UPLOAD.md` §Part 3 lists "wrong channel in the outro" as a
   needs-work reason. See `FACTCHECK.md` row 26.
9. **FACTCHECK.md is pending author sign-off**, but is stronger than weeks 2–5:
   the underlying repo (`githubbss/runway-risk-scorer-Agentic-Pipeline`) was on
   disk, so B03's and B04's claims were verified **by running the code** rather
   than attested. 7/7 malformed signals rejected (including the exact
   `funding-rnd` typo the narration names) with a valid control accepted; the
   validator's real stdout matches B04's on-screen numbers exactly. Two
   overstatements were found, logged as rows 6 and 17. **Both are now FIXED**
   in this master — see caveats 10 and 11.
10. **B03 narration was corrected after the first master, on author request.**
    "The source URL must be **real**" → "must be **well-formed**" (FACTCHECK row 6
    — `HttpUrl` enforces syntax, not existence; a `.invalid` domain was accepted
    under test). Audio regenerated first, so the clock moved honestly: B03
    **20.78s → 21.06s**, reel total **173.42s → 173.70s** (master 173.88s with
    per-beat padding). B03 re-rendered to conform, Gate V re-tested 0/0 on
    marker-free frames, master re-cut, markers re-verified. **The on-screen code
    comment `# must be a real URL (provenance, P3)` was left verbatim** — it is
    the author's real line in `signal.py`.

11. **B01 was corrected the same way on 2026-09-21, closing the last provenance
    gap.** Narration "sources that don't exist" → "source links that aren't even
    valid URLs", and the on-screen `command` prop `# real data: missing fields,
    bad dates, fake sources` → `# … malformed URLs`. The prop *was* changed here
    (unlike B03's code pane) because `command` is the reel's own editorial line,
    not a quotation from the repo. B01 **20.93s → 21.70s**, reel total
    **173.70s → 174.47s**. **Every capability the reel now claims is one that was
    verified by executing the code.** Remaining honest limit, which the reel no
    longer claims: free-text fields are length-checked, not sanitised (FACTCHECK
    row 17, §Still open item 2).

12. **Not uploaded.** Nothing was sent anywhere. No git repository exists at or
    above `githubbss/youtube/`, so no media file can reach version control from
    this folder.
