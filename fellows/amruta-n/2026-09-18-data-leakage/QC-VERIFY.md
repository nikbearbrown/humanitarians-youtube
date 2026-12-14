# QC-VERIFY — data-leakage

**This is NOT a `staged.json`.** No staging machinery exists in this toolkit
(`./art post`, `youtube/TOPOST/` and the `staged.json` writer live in the private
`brutalist.yt` sibling — see `docs/PUBLISHING.md`). `./art` has no `post`
subcommand and there is no `youtube/` directory here; `TOPOST` / `staged.json`
appear only as prose in `RENDER-4K-AND-UPLOAD.md`, `RENDER-TARGETS.md` and
`docs/PUBLISHING.md` — never as code. The values below are direct measurements
taken by Claude with ffprobe and the toolkit's own Gate V, recorded here because
the real QC record could not be produced. A publisher must NOT treat this file
as the handoff contract.

Verified: 2026-09-23 · master md5 `8f80624202f311ede40d903585533233`
· sha256 `ff80ca936839270e9ef7d345c1e65ade51cdfe0e21b971ec2137c5253498a62b`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master |
| `all_beats_4k` | **true** | all 16 beat files (8 `media/` + 8 `clips/`) probed = 3840x2160; 0 exceptions |
| `markers_clean` | **true** | Gate V 0 BLOCKER / 0 MAJOR on the master, plus full-res corner crops at t=9s / 60s / 120s. Top-right timecode band: empty in all three. Bottom-left beat-label band: empty at t=9s and t=120s; at t=60s it carries ink, inspected and confirmed to be B03's own sparkLine "The code speaks." — design content, not a marker. The same crops against the slate show `00:00:0X` top-right and `B03 REMOTION VIDEO 54.4s +19.6s` bottom-left, confirming the crop coordinates do catch markers when present |
| `gate_t` | **n/a — gate absent** | `scripts/type_check.py` and `TYPECHECK.md` appear only in SKILL.md prose (`skills/make/ai-explainer/SKILL.md:781`); the script does not exist in `runtime/scripts/` and is not wired into `run.sh` or the `art final` pre-flight. Never ran, so cannot be "pass" |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/data-leakage.mp4`
- Copy: `<this folder>/data-leakage.mp4` (md5 identical, verified after copy)
- 134.42s (2:14) · h264 · yuv420p · 24fps · 6,559,495 bytes
- Audio: AAC stereo 48kHz · per-beat timeline, source audio preserved
- 8/8 beats filled, 0 slates, all REMOTION
- `renders/data-leakage.verified.json` records `status: ready` plus input
  sha256s for all 8 `media/` beats and all 8 `mp3/` narration files

## Notes on this build

1. **GATE F blocked the first `./art run`.** This reel had no paperwork set.
   `FACTCHECK.md`, `SHOTLIST.md` and `PROMPTS.md` were written this session to
   satisfy it honestly. No bypass was used; `require_paperwork()` is called
   unconditionally on the final path anyway.

2. **The outro needed a new component — this is the significant change.**
   The beat sheet asked for `ClaudeTitleOutro` with `handle: "@HumanitariansAI"`
   and a `subline`. That component **cannot** honour either: it hardcodes
   `const HANDLE = '@NikBearBrown'` (`ClaudeTitleOutro.tsx:19`) per
   `OUTRO-LOCK.md`, renders no subline, and adds a mascot. Its zod schema accepts
   only `title`, `slug`, `mascotAnimation`, so both props were silently dropped.
   The first BOUT render did produce the wrong `@NikBearBrown` card and was
   discarded.
   The four already-shipped siblings (`bias-in-the-data`, `embeddings-lie`,
   `rag-silent-failure`, `temperature-trap`) all render `@HumanitariansAI` **with**
   a subline and a hairline divider, from a **pre-lock build** of the same
   component — found intact at
   `Downloads/brutalist.art-main/brutalist.art-main/runtime/remotion/src/scenes/ClaudeTitleOutro.tsx`.
   **Resolution (author-approved):** that older layout was added to the current
   toolkit as a new, separate composition `HaiTitleOutro`
   (`runtime/remotion/src/scenes/HaiTitleOutro.tsx`, registered in `Root.tsx`,
   indexed via `./art scene-index`). `ClaudeTitleOutro` and `OUTRO-LOCK.md` were
   left untouched. This follows `OUTRO-LOCK.md` §Scope, which states that other
   channels "have their OWN outros and NEVER get this card, handle, or mascot."
   BOUT now renders `@HumanitariansAI` + subline, matching the series.

3. **`SKIN LINT` warns about this on every compile** — `BOUT: palette=claude but
   the outro is 'HaiTitleOutro' — OUTRO LAW wants ClaudeTitleOutro`. It is a
   **non-blocking lint**, and it is expected: the lint hardcodes the claude-liam
   assumption and does not know about the HAI channel card. Do not "fix" it by
   reverting to `ClaudeTitleOutro` — that reintroduces the wrong handle.

4. **A draft's `MAJOR=0` is not evidence of anything.** Gate V keeps only the
   worst defect per frame, so the review cut's `edge-bleed` BLOCKERs mask any
   MAJOR underneath. This reel proved the point the hard way: the draft reported
   16/16 `edge-bleed` BLOCKER / 0 MAJOR, and the clean master then surfaced
   **2 `underfill` MAJORs on BVDT that the draft had hidden**. Judge low-contrast
   and underfill on marker-free frames or on the master, never on the draft.

5. **Gate V on the draft reported 16/16 `edge-bleed` BLOCKERs** — all one
   signature, the review cut's own burned-in corner markers. The clean master
   returns 0/0, same as `temperature-trap`.

6. **BVDT underfill took two passes to clear, and props are the only lever.**
   `ClaudeVerdictArtifact` caps its card at `min(width*0.84, 1560)`, so card
   *width* is fixed and only content *height* moves the fill number. Measured:

   | BVDT content | fill | result |
   |---|---|---|
   | 1-line heading + 4 lines | 45–46% | FAIL (min 55%) |
   | 1-line heading (58 ch, still 1 line) + 4 lines | 45% | FAIL — a longer heading only widens, it does not wrap below ~62 ch |
   | 1-line heading + 5 lines | 51% | FAIL |
   | 2-line heading (72 ch) + 6 lines | **clean** | PASS |

   Rate of change is roughly **+6 points per artifact line** and **+5 points for
   a heading that wraps to two lines**. The heading must exceed ~62 characters to
   wrap at `fontSize: 46` inside the 1560px card. `temperature-trap` passes only
   because its 46-char heading wrapped under an older, narrower card.
   The added copy was drawn from the reel's own narration and B03; the BVDT
   **narration and mp3 were not touched**, so the audio clock is unchanged.

7. **`./art final` logs `drawtext: yes` on the master anyway.** Markers were
   verified by cropping the corners at full resolution, not by trusting that line.

8. **`./art final` was run with `PYTHONUTF8=1`**, required on this Windows machine
   because `require_paperwork()` in `runtime/scripts/build_safety.py:213` reads
   `FACTCHECK.md` without an explicit encoding and cp1252 cannot decode the ⚠️
   glyph the format prescribes.

9. **Kokoro model files are not in this toolkit copy.** `runtime/models/kokoro/`
   does not exist here; narration was generated by pointing `KOKORO_MODEL` /
   `KOKORO_VOICES` at the copies in
   `Downloads/brutalist.art-main/brutalist.art-main/runtime/models/kokoro/`.
   8 beats, voice `am_onyx`, **cost $0.00**. Run `./setup --install` to fetch them
   into this tree if that second copy is ever removed.

10. **Motion histogram advisory** (non-blocking): `remotion` carries 8/8 beats
    (100%), over the ~40% single-language cap in `MOTION.md`. Same as all four
    siblings.

## Open items for the author

11. **`FACTCHECK.md` is pending sign-off.** 23 rows: 17 ✅ / 2 ⚠️ / 4 📝. The
    mechanism (rows 5–14) is correct in every particular, including the weak form
    of the preprocessing-leakage claim and the temporal-split rule.

12. **Row 4 was reviewed and consciously shipped as-is.** B00's "Almost always,
    one silent bug: data leakage" overstates leakage as the dominant cause of a
    99%→collapse gap (distribution shift, small/unrepresentative test sets, label
    noise and validation-set overfitting also produce it). The author elected to
    keep it as a cold-open hook, noting BVDT carries the hedged version. Logged
    here so the decision is on the record, not lost.

13. **Row 21 (wrong outro handle) is RESOLVED** by note 2 above.

14. **`HaiTitleOutro` is new public-toolkit surface.** It now ships to outside
    users of `brutalist.art`. It has a doc header and is in `scenes.json`. If the
    project would rather this lived only in the private tree, move it before the
    next toolkit release.
