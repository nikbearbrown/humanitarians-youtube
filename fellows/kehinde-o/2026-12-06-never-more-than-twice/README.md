# Never More Than Twice

**Volunteer:** Kehinde Obidele  
**Week:** 13  
**Type:** STEM / AI explainer  
**Runtime:** 2m41s  
**Source project:** github.com/Kenny0bi/gradmesh  

When several machines train one model, they share gradients after every step. Passing
every full gradient to every other worker costs D(N-1) bytes per worker, which grows with
every machine you add. Ring all-reduce costs 2D(N-1)/N, which never reaches twice the
gradient.

I measured it on my own gradmesh, four real processes over TCP with a 4 MB gradient each:
6 MB per worker against 12, and 7 against 28 at eight workers. After 60 training steps the
four workers hold bit-for-bit identical parameters, and differ from one process training
alone by at most 2.98e-08, because the ring adds in a different order.

All figures come from `evidence_run.py`, which calls the repo's own test helpers.

Narration is an AI voice (Kokoro). Research and script are mine.

## Video files

The 4K renders are on the shared Google Drive:
[Week 13 - never-more-than-twice](https://drive.google.com/drive/folders/1mWoL1LnLlGTkZ1crMTQ7V6ESD9Sdy9Vl?usp=drive_link)

- `never-more-than-twice.mp4` (16:9, 3840x2160)
- `never-more-than-twice-short.mp4` (9:16, 2160x3840)

## Build record

- Brutalist: commit `a26e3e2e` (upstream `ecb63431`, pulled 6 Dec 2026)
- SHA-256 `never-more-than-twice.mp4`: `2e12a79f9d1f284ec68cb9d2aeeb04c0c9bdc63410f039bd84ab2e88f29bdb23`
- SHA-256 `never-more-than-twice-short.mp4`: `b5ee7d4d015a010667f4b2b201e2912c520d54f7cc74338806cb0ef40872d9de`

## Files in this repo

- `beat_sheet.json`: the script and beat structure
- `PEDAGOGY.md`: pedagogy review, VERDICT: PASS
- `FACTCHECK.md`: every on-screen claim and how it was measured
- `SHOTLIST.md`: the typed work order
- `PROMPTS.md`: the on-screen prompts
- `REPORT.md`: what the week produced
- `FRICTIONAL.md`: the frictional log
- `evidence_run.py`: the script that produced every number on screen
- `evidence.json`: its output
- `manim_ring.py`, `manim_ring_916.py`: the ring animation, landscape and portrait

Media files are not committed.
