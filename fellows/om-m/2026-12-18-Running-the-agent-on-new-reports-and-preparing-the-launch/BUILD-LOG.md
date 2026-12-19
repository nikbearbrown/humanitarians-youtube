# BUILD-LOG — running-the-agent-on-new-reports-and-preparing-the-launch

AI Debt Tracker, week 10. What was built, what the figures became, what went wrong and what was
decided. The gate results are in CHECKS-REPORT.md; the claims and their warrants are in
PEDAGOGY.md and FACTCHECK.md.

---

## The week's editorial problem

Week 10 inverts week 9. Last week the tracker had a gain that was shown and a floor beneath it.
This week it is **behind overall** by an interval entirely below zero, and **ahead on the AI-25**
by an interval whose lower bound is **exactly +0.0**, on **nine** quarters.

Three things follow, and they shape the whole reel:

1. **The overall number leads.** It is the one that generalises, so B02 carries it and B03 splits
   it. Opening on the AI-25 would report a week this one did not have.
2. **"Ahead" is the only word the AI-25 number allows.** The author's own note is *"'Ahead' is
   fair but the interval touches zero."* The build refuses the sheet if any of ten stronger
   phrasings reaches it, and B03 draws the band running precisely to the zero rule.
3. **The September run is a replay, everywhere.** That is the explicit condition the author
   cleared the week's gate on, so the caveat string is asserted into the sheet rather than
   trusted to survive editing.

## Figure → beat

The four source PNGs/SVGs are **reference**. Every body beat is rebuilt as a native animated
Remotion scene; none of the figures is slotted as media.

| Author's figure | Beat | Composition | What changed in the rebuild |
|---|---|---|---|
| `adt-w10-live.svg` | B01 | `W10Live` | drawn as an **ordered column, not a ring** — step 4 is gated on an outside event months away, and a ring hides that by closing |
| `adt-w10-replay.svg` | B02 | `W10Replay` | recall bars kept; the **paired n** (72, 9) added beside each group's n, and the replay caveat promoted to a full-width band |
| *(derived)* | B03 | `W10Split` | **new frame, no source figure** — the paired differences on one signed scale, which the recall-bar figure cannot show |
| `adt-w10-amd.svg` | B04 | `W10Amd` | the 8 bonds as **tokens per reader**; the four-token gap between the rows *is* the four new bonds |
| `adt-w10-launch.svg` | B05 | `W10Launch` | five rows at equal weight, the gap accented as the fifth |
| *(report §9 + FRICTIONAL)* | B06 | `W10Open` | **new frame** — the four open questions at full size, with the gate record and the defect ids |

B03 is the reel's load-bearing addition. `adt-w10-replay.png` draws recall; the week's argument
is about **paired differences with their own smaller denominators**, and a still of the recall
bars would have let the AI-25 result read as a win.

## Script

The author's script targets 2:00–2:15 at 291 spoken words across five body sections plus two
on-camera sections. Twelve beats cannot carry 291 words at the series' pacing, and the five
sections became six body beats: the 0:38 section splits into the overall result (B02) and the
split (B03), because *behind overall* and *ahead on the AI-25* are different claims with
different warrants.

479 words, body beats 42–58. Measured runtime **2:20.3** — 5.3s over the author's ceiling.
Trimming to the letter of the target would cost either the replay caveat or one of the paired
n's, and both are load-bearing, so the runtime was kept. (Week 9 ran 58s over its own target.)

## What went wrong, and what fixed it

**B07 rendered the component's default card.** The verdict beat showed *"The split — Chat /
Cowork / Code"* with a clean `ok:` in the render log. `ClaudeVerdictArtifact`'s schema is
`artifactTitle` / `artifactHeading` / `artifactLines[str]`; the beat passed `title` / `subtitle` /
`findings[{label, body}]`, and **zod strips unknown props silently**, so the component fell back
to its defaults with no error anywhere. Found by looking at the frame, not by any gate. Week 9
used the correct names, so that master is unaffected. `build_beat_sheet.py` now carries a
`TOOLKIT_PROPS` guard that fails the build on any undeclared prop for a `proven-core` pattern.
The same pass fixed `ClaudeTitleOutro`'s `subtitle` → `slug` and dropped a non-existent
`effortLabel`.

**Six portrait blockers on the bookends, in a shared toolkit component.** `ClaudeComposerAsk`'s
segment title had two landscape assumptions baked in: the box had no `right` and no width, so it
wrapped at the **frame** edge rather than the safe edge; and its size came off `height`, which is
1080 in landscape but 1920 in portrait, rendering the same title at 73px instead of 41px. Fixed
in the component — both changes are no-ops at 16:9, where `Math.min(width, height)` *is* `height`.
**This edits a shared toolkit file**, so it would change week 9's portrait bookends if that reel
were ever re-rendered; its delivered master is untouched.

**Underfill in both cuts.** `W10Open`'s chips were laid out from the top and its reveals landed
at 0.5/0.24, which GATE V reads as underfill at the 50% sample; `W10Split`'s portrait band was
sized for landscape and graded 54% against a 55% floor. Fixed by distributing the chips, pulling
every reveal earlier, and raising the portrait band height.

**Five §8.5 violations the previous week had already taught.** B01–B04 and B06 each carried a
`note` over the 12-word cap. The rule was learned in week 9 and not carried into this build
script's assertions — a process failure, not a new discovery.

**A duplicated clause on the verdict card.** B07 read *"copying forward catches 0, copying forward
catches none by construction"* — the beat interpolated both the count and a note that restated it.
Caught by reading the frame after it was already rendering correct content.

**A background render was stopped mid-run** when the machine ran low on memory. Not a command
failure; it was resumed from where it stopped rather than restarted from the top.

## Decisions recorded on the frames, not asserted as results

Three of the week's claims are the author's judgment, and each beat that uses one says so: that
the September replay counts as the first live episodes (recorded as a replay); that "ahead" is
fair while the interval touches zero; and that the fresh run meets the demo check. The gate
record on B06 names who cleared it, when, and on what.

## Build order

```
figdata.json  →  build_beat_sheet.py --check  →  build_beat_sheet.py
              →  generate_audio_kokoro.py     →  lock_durations.py  →  make_vertical.py
              →  remotion_scenes.py --stills  (preflight, ×3)
              →  remotion_scenes.py <reel> --force  ×2 orientations
              →  type_check.py  (GATE T, until PASS)
              →  ./art final --height 2160 --out <reel>
                 ./art final --height 3840 --out <reel>/vertical
              →  final_frame_check.py --mp4 <each delivered file>
              →  read the frames
```

Re-running `build_beat_sheet.py` rewrites the sheet **without** `durationInSeconds`, so
`lock_durations.py` and `make_vertical.py` were re-run after every rebuild and both sheets
re-checked for `missing durationInSeconds: none` before any render.

---

**10 beats · 6 body · 0 slates · 2:20.3 · `$0.00` · nothing published.**
