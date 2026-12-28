# A Label Is Not A Fix

**Fellow:** Uday Sonawane
**Date:** 2026-12-08
**Format:** `ai-explainer` spine (Brutalist)
**Runtime:** ~4:17 (257.13s measured) · 11 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Topic:** AI · incident response
**Deliverable (local):** `AIOncall_UdaySonawane_12_08_2026.mp4`

## The title was changed, and the change is the argument

Commissioned as *"having AI as Oncall to instantly address the issues and bugs
customers face"*, retitled under the standing permission to make a title
professional and correct.

The retitle is the finding: the published systems **assign a category to an
incident**. Categorising is not resolving, and the gap between those two is what
the commissioned phrasing assumes away.

## What this video is about

B01 splits the job, because being on call is six different things and AI is
measured on only some of them.

**The framework (B02) — three questions for any incident-response AI claim:**

1. What is actually being scored?
2. Against what baseline?
3. What happens to the cases it gets wrong?

B03 starts with the number people quote from RCACopilot. **B04 is the number in
the same paper that almost nobody quotes** — which is the beat the video exists
for. B05 raises the bar using the second paper: not *which* category, but
something harder. B06 is the detail that changes how the result should be read.

B07 gives four limits, and the first one takes apart a figure the video itself
used.

## Sourcing

Two primary sources, both from inside Microsoft's own incident system, both read
directly — no vendor page, no press release, no secondary summary:

- Chen et al., *Automatic Root Cause Analysis via LLMs for Cloud Incidents*
  (RCACopilot, arXiv:2305.15778)
- Roy et al., *Exploring LLM-based Agents for Root Cause Analysis*
  (arXiv:2403.04123)

Using two papers from the same organisation is deliberate: the second raises the
bar the first set, so the comparison is internal rather than across
incompatible setups. Full ledger in [`SOURCES.md`](./SOURCES.md).

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan (source of truth) |
| `README.md` | This file |
| `SOURCES.md` | Both papers, how each was accessed, and what each figure supports |
| `FACTCHECK.md` | Claim-level verdicts |
| `CHECKS-REPORT.md` | PROOF gate, with the teaching arc |
| `SHOTLIST.md` | Per-beat shot plan |
| `PROMPTS.md` | Reproducible prompts used to build the video |
| `scenes.py` | Authored Manim scenes |
| `layout_audit.md` / `.json` | Frame-level layout audit |

Not tracked here (gitignored, local only): `clips/`, `media/`, `manim/`,
`pantry/`, `_qc/`, `mp3/`, `qc-sheet.png`, and the masters.

**No `BUILD-LOG.md` in this package**, as with the other recent videos.

## Toolkit (rebuild)

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install
./setup
```

Audio-first, Kokoro-only, no API keys. Full prompt path is in `PROMPTS.md`.

## Publishing

Not authorized by this package. The master stays local until a human decides to
share or upload.
