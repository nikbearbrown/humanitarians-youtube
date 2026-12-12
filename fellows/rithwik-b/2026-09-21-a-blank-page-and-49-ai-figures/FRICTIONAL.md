# FRICTIONAL — A Blank Page and 49 AI Figures

The frictional log for this piece of work — appended, never rewritten.
<https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-09-21 — Clone, blank page, audit, reel

> **Written 2026-11-02, six weeks after the build.** Reconstructed from the beat sheet,
> the audit and the viewer diff, then drafted with Claude from that record.

**Working on.** Getting the Medhavy bio-art viewer to render, then judging whether the
figures it shows are any good.

**Tried, and expected.** Clone, `npm install`, open the viewer. I expected a gallery.

**Where it resisted, and what I did next.**

- The clone bounced off a password prompt — GitHub no longer takes passwords. Fixed with a
  personal access token.
- The viewer opened to a blank page with no console error. A corrupted npm cache from an
  old `sudo` install had to be cleared first.
- The real crash: the loader read `entry.file` on every entry, and 234 of 245 don't have
  one. Normalized both entry shapes into one, and made the dev server serve `figures/`.
- Once it rendered, I looked at all 49 molecule/drug figures one at a time against their
  prompts. Most were the same few shapes with different labels.

**What Claude contributed — accepted, changed, rejected.**

- Claude traced the blank page to the property read and wrote the normalize fix; accepted.
- Claude helped grade the 49 figures against their prompts and wrote up the audit; the
  rubric and the verdicts are mine.
- Claude built the reel from the session.

**Understand now / still don't.**

- Now: a generator that returns an image for every prompt can still be ignoring most of
  each prompt. Checking output against its own input is the audit.
- Now (2026-11-02 re-check): "pixel-identical" was a word I should have tested. The files
  differ; the pictures are near-identical. The reel says the stronger thing.
- Still open: the fix is uncommitted, and the reel needs a one-beat re-cut before it can publish.

**Evidence:** [`FACTCHECK.md`](./FACTCHECK.md) · [`viewer-fix.diff`](./viewer-fix.diff) ·
[`audit-molecule-drug-figures.md`](./audit-molecule-drug-figures.md)

## 2026-12-04 — Re-cut and re-voice

> Written with Claude on 2026-12-04/05, the same session as the work.

**Working on.** The re-cut the renewal plan promised: fix the two PARTIAL fact-check rows
(B06 "pixel-identical", B01 "four bugs") and re-voice the reel in the series voice so it
can publish with the films.

**Tried, and expected.** Rewrite five beats' narration from the new duplicate-detector
numbers, regenerate all audio in `af_bella`, re-render. I expected one beat to change.

**Where it resisted, and what I did next.**

- The detector changed the B06 claim more than expected. 16 + 15 on two templates became
  49 figures on 16 drawings, with the DNA-repair figures in a separate group from p53.
  The caption's grade counts were also wrong (8 / 38, should be 7 / 39).
- Re-voicing made the reel 3:37, up from 3:05. Bella reads slower than Onyx.
- First compile failed GATE V: 8 MAJOR "underfill" on B01, B04, B06 and B07. The
  September cut never ran this gate. Those compositions have no size props, and
  `ClaudeWindow` ignores its own `width`. The toolkit stays read-only, so those four
  beats moved to `ShowTellCard` focus cards, which the series already uses.
- Frame review found two things the gate passed: the composer folder label still said
  `@NikBearBrown`, and `ClaudeTitleOutro` hardcodes that handle. Folder labels set to
  `@HumanitariansAI`; outro moved to the series' `ShowTellCard` layout.

**What Claude contributed — accepted, changed, rejected.**

- Claude ran the detector, rewrote the narration, and did the gate and frame review.
- Accepted: switching four beats' composition rather than editing the read-only toolkit.

**Understand now / still don't.**

- Now: a re-voice is a re-cut. Every beat's length changes, and so does every check.
- Still open: the re-cut fact-check rows are drafted, not signed.
