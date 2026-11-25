# QC-VERIFY — bias-in-the-data

**This is NOT a `staged.json`.** No staging machinery exists in this repo
(`./art post`, `youtube/TOPOST/` and the `staged.json` writer live in the private
`brutalist.yt` sibling — see `docs/PUBLISHING.md`). Re-confirmed this session:
`./art` has no `post` subcommand, there is no `youtube/` directory, and
`TOPOST` / `staged.json` appear in this toolkit only as prose in
`RENDER-4K-AND-UPLOAD.md`, `RENDER-TARGETS.md` and `docs/PUBLISHING.md` — never as
code. The values below are direct measurements taken by Claude with ffprobe and
the toolkit's own Gate V, recorded here because the real QC record could not be
produced. A publisher must NOT treat this file as the handoff contract.

Verified: 2026-09-17 · master md5 `58d564e8a6e8652365342b98f921431a`
· sha256 `d5797e9d0251153e2e00fb9542a8cc30f959526a5a56a442f753efe1bf43f9d4`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master |
| `all_beats_4k` | **true** | all 16 beat files (8 `media/` + 8 `clips/`) probed = 3840x2160; 0 exceptions |
| `markers_clean` | **true** | Gate V 0 BLOCKER / 0 MAJOR on the master, plus full-res corner crops at t=10s / 70s / 135s: timecode band (top-right) and beat-label band (bottom-left) empty in all six. The same crops against the slate show `00:00:10.000` and `B00 REMOTION VIDEO 0.0s +20.5s`, confirming the crop coordinates do catch markers when present |
| `gate_t` | **n/a — gate absent** | `TYPECHECK.md` appears only in SKILL.md prose; not wired into `run.sh` or `compile.py`. Never ran, so cannot be "pass" |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/bias-in-the-data.mp4`
- Copy: `<this folder>/bias-in-the-data.mp4` (md5 identical, verified after copy)
- 143.42s (2:23) · h264 · yuv420p · 24fps · 7,338,066 bytes
- Audio: AAC stereo 48kHz · per-beat timeline, source audio preserved
- 8/8 beats filled, 0 slates, all REMOTION
- `renders/bias-in-the-data.verified.json` records `status: ready` plus input
  sha256s for all 8 `media/` beats and all 8 `mp3/` narration files

## What happened in this build

1. **GATE F blocked the first `./art run`.** This reel had no paperwork set, and
   neither do the other three reels in `ai-stem-videos/youtube/` — this tree had
   never passed GATE F. `FACTCHECK.md`, `SHOTLIST.md` and `PROMPTS.md` were
   written this session to satisfy it honestly rather than bypass it. There is no
   `ART_FACTS` escape hatch on the final path: `final_preflight()` in
   `runtime/scripts/compile.py:458` calls `require_paperwork()` unconditionally.
2. **The first `./art final` was REFUSED by Gate V** — 0 BLOCKER but 2 MAJOR
   `low-contrast` on B03 (luminance separation 0.30 against a 0.30 threshold).
   `compile.py:825` invokes `final_frame_check.py` **without** `--lenient`, so a
   MAJOR always blocks a master; `ART_STRICT=0` only affects `run.sh`, not
   `final`. No master was produced and the gate was not bypassed.
3. **Root cause of the B03 failure was reel content, not the toolkit.**
   `scenes/ClaudeCodeBeat.tsx:114` colours any line starting with `#` as
   `COMMENT_CLR = '#8B8878'` and all others as `CLAUDE.INK`. B03's `code` prop was
   8/8 comment lines, so the whole block rendered in the faint comment colour.
   Rewritten to 1/8 comment lines; the body now renders in dark ink. Verified by
   full-res crop and by Gate V (`MAJOR=0` on the re-rendered draft).
4. **B03's on-screen wording was also softened** (author-approved) to address
   `FACTCHECK.md` row 10: the screen now reads "models tend toward overconfidence
   — and relentless consistency" instead of "rewarded for confident, consistent
   output". **`narration_text` was NOT changed**, so no audio was regenerated and
   B03's 20.03s duration is unchanged. **Consequence: screen and audio now
   diverge on this beat** — the narration still says "rewarded for being
   confident and consistent". Recorded here deliberately.
5. **B03 was deleted and recovered once.** To force the re-render, `media/B03.mp4`
   was deleted before the Remotion toolchain had been verified — and it turned out
   Remotion could not render at all (item 6). B03 was recovered by extracting its
   span (60.58s → 20.03s) from the Sep 14 master and re-encoding at 3840x2160,
   then re-rendered properly once the toolchain was fixed. **The shipped B03 is a
   true Remotion render, not the recovered re-encode**, so it carries no extra
   encode generation.

## Toolkit issues encountered

6. **Remotion could not render on this Windows machine — two causes, both fixed.**
   - `runtime/scripts/remotion_scenes.py:90` called `subprocess.run(["npx", ...])`.
     On Windows `npx` is `npx.CMD`, which `CreateProcess` cannot resolve from a
     bare name, so every render failed instantly with
     `[WinError 2] The system cannot find the file specified` — before
     `node_modules` was even consulted. **Patched (author-approved)** to
     `shutil.which("npx") or "npx"`; `shutil` was already imported. This is
     cross-platform: on POSIX `which` returns the same `/usr/bin/npx` the old code
     resolved to, so mac/Linux behaviour is unchanged. **This is an upstream bug —
     `remotion_scenes.py` is unusable on Windows as shipped.**
   - `runtime/remotion/node_modules` did not exist. Installed with `npm install`
     (131 packages), which is what `setup:67` does. npm reported 5 vulnerabilities
     (1 moderate, 4 high) in the Remotion dependency tree; `npm audit fix` was
     **not** run, to avoid moving dependency versions under a toolchain that has
     already shipped four reels.
   - Note this patch makes the toolkit's two known Windows bugs inconsistent: the
     `charmap` bug (item 7) is still unpatched and worked around per-invocation.
7. **`./art final` needs `PYTHONUTF8=1` on Windows.** It dies with
   `'charmap' codec can't decode byte 0x8f` because `require_paperwork()` in
   `runtime/scripts/build_safety.py:213` calls `p.read_text()` with no
   `encoding=`, so a cp1252 locale cannot read a `FACTCHECK.md` containing the
   ⚠️ glyph its own format prescribes. Worked around by prefixing the command;
   not patched.
8. **Gate V on the draft reports 16/16 `edge-bleed` BLOCKERs** — all one
   signature. False positive: it measures the review cut's own burned-in corner
   markers. The clean master returns 0/0. Same behaviour as the runway-risk reels.
9. **`./art final` logs `drawtext: yes` on the master anyway.** Markers were
   verified by cropping the corners at full resolution, not by trusting that line.
10. **Motion histogram advisory** (non-blocking): `remotion` carries 8/8 beats
    (100%), over the ~40% single-language cap in `MOTION.md`.

## Open items for the author

11. **`FACTCHECK.md` is pending sign-off.** 22 rows: 13 ✅ / 2 ⚠️ / 7 📝. Row 10 is
    addressed on screen only (item 4). **Row 14 is still open**: B04's "biased
    models have denied loans along racial lines" is true of *lenders* (The Markup
    2021: 80% more likely to deny Black applicants, 17 controls) but the main
    *algorithmic* lending study (Bartlett et al., Berkeley) found algorithmic
    lenders did **not** discriminate on approval — the algorithmic harm was
    pricing. The narration attributes denial to models.
12. **`metadata.date` is 2026-09-18**, two days after the original build stamp.
    Fine if it is a scheduled publish date; otherwise correct it.
13. **The three sibling reels** (`temperature-trap`, `embeddings-lie`,
    `rag-silent-failure`) still have no paperwork set and will block on GATE F the
    next time anyone runs them.
14. **Not uploaded.** Nothing was sent anywhere.
