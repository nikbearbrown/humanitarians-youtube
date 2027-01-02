# PROMPTS — fixing-how-the-agent-reads-existing-company-debt

AI Debt Tracker, week 12 (2027-01-01). GATE F.

**Open slots: 0. Paid generations: 0. Cost: $0.00.**

This reel has no image prompts, no video prompts and no generated stills. Fellow Tier runs
entirely free, and nothing here needs a key. Every frame is drawn by code.

---

## Why there is nothing to fill in

| Asset class | This reel | Why |
|---|---|---|
| AI video beats (Higgsfield) | **none** | Fellow Tier. No CLI, no login, no per-beat approval needed. |
| Generated stills | **none** | Every body beat is a native animated Remotion scene (REBUILD LAW). |
| Stock / pantry imagery | **none** | The subject is measured numbers; a photograph would decorate, not inform. |
| Screen captures | **none** | The Claude UI beats are rendered by `ClaudeComposerAsk`, `ClaudeVerdictArtifact` and `ClaudeTitleOutro`, not screenshotted. |
| Company logos | **none** | LOGO LAW does not apply — see below. |
| Narration | Kokoro `am_onyx`, local | $0.00. Durations are ground truth. |

---

## The four figures in this folder are REFERENCE, not media

`adt-w12-fixes.*`, `adt-w12-result.*`, `adt-w12-misses.*` and `adt-w12-week.*` are the author's
own figures. They are the **source of the numbers** and are checked against in `FACTCHECK.md`.

None is slotted as media. Every body beat is rebuilt as a native Remotion scene, so the figures
animate, re-layout for 9:16, and carry intervals and chips the flat SVGs do not. REBUILD LAW.

---

## LOGO LAW does not apply here

Devon, Hertz, Core Scientific, HF Sinclair, Optimum, O'Reilly, Danaher, Graphic Packaging and
Mastercard all appear in this reel. None appears as a **visual reference to the company**: each
is the subject of a ledger row, a measured count, or a quoted line of filing text.

LOGO LAW governs a beat that refers *visually* to a company — a bare text chip standing in for a
brand. A company name inside a sentence about what its filing said is data, and a logo beside it
would imply the reel is about the company rather than about the agent's reading of its filing.

---

## PROFESSOR BEAR LAW does not apply

No beat in this reel needs an icon of a person. No person token is drawn anywhere.

---

## What a rebuild needs

```
figdata.json          every number, typed once
build_beat_sheet.py   reads figdata, writes beat_sheet.json, asserts the lot
lock_durations.py     stamps measured Kokoro durations into the sheet
make_vertical.py      writes vertical/beat_sheet.json, rewires to *916 compositions
```

Plus, in the toolkit (`brutalist.art`):

```
runtime/remotion/src/FixingHowItReads.tsx   the six W12 scenes
runtime/remotion/src/Root.tsx               12 compositions registered under adt-week12
runtime/scripts/type_check.py               GATE T
runtime/qc/final_frame_check.py             GATE V
```

Order, and the one trap:

```
build_beat_sheet.py --check
build_beat_sheet.py
generate_audio_kokoro.py <reel>
lock_durations.py beat_sheet.json      # <- re-running build_beat_sheet.py DROPS the
make_vertical.py                       #    durations; always re-run these two after it
remotion_scenes.py <reel> --stills     # preflight, 960x540, seconds
final_frame_check.py --frames-dir <reel>/_qc/preflight
remotion_scenes.py <reel> --force      # 4K; --force or beats report "filled already (skip)"
type_check.py                          # GATE T
./art final <reel> --height 2160 --out <reel>/mp4
./art final <reel>/vertical --height 3840 --out <reel>/vertical/mp4
final_frame_check.py <reel> --mp4 <exact file>   # GATE V needs the explicit path
```

`--out <reel>/mp4` is not optional: the book repo's `.gitignore` ignores `**/mp4/` and nothing
else, so a master written to the reel root would be committed.
