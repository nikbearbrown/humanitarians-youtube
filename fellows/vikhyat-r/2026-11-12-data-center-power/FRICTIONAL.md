# FRICTIONAL — How Much Power, Really?

Append-only. Newest entry at the bottom.

Built 10 November 2026 alongside `hai-copies-of-copies`.

---

## 2026-11-10 — Getting the primary PDFs

- **LBNL.** The obvious URL (`lbnl-2024-united-states-data-center-energy-usage-report.pdf`) returned a
  CloudFront 403, and an OSTI "purl" returned an unrelated Sandia poster. The working copy is on LBNL's
  own site under `us_data_center_energy_usage_report_lbnl-2001637.pdf` (82 pp.). Every page carries a
  header "EMBARGOED REPORT: DO NOT DISTRIBUTE" — a leftover from the pre-release file; it is LBNL's
  public December 2024 release, linked from their publication page.
- **IEA.** iea.org serves a Cloudflare challenge to scripts, so its PDF link couldn't be followed.
  The file read is the IEA's own PDF (Author: International Energy Agency, 9 Apr 2025, 304 pp.,
  CC BY 4.0) as mirrored by the European Commission's BUILD UP portal.

---

## 2026-11-10 — Nothing here is measured

The brief said "measured vs projected". Both reports say otherwise: IEA (p. 61) — historical figures
"are modelled estimates, not measured data"; LBNL (p. 8) — "the lack of direct energy data". So the
reel says *estimated* vs *projected*, the subtitle became "Data Centers, Estimated vs Projected", and
that admission became its own beat (B04).

---

## 2026-11-10 — Two numbers that look like one

LBNL's 176 TWh is the US in 2023; IEA's ~180 TWh is the US in 2024, from a model built on LBNL's
method (IEA p. 62). Secondary coverage often blends them. B07 puts them side by side with their years.
IEA's own 2035 range differs between its Executive Summary (700–1,700) and Chapter 2 (700–1,720), so
the reel stops at 2030.

---

## 2026-11-10 — Script choices for the voice

- "US" could be read as "us", so the narration says "the United States", "American" or "the country".
- "LBNL" and "IEA" aren't spoken as letters; the narration says "Berkeley Lab" / "Berkeley" and
  "the International Energy Agency" / "the Energy Agency". The full names are on screen.
- Numbers are spelled as spoken ("one hundred seventy-six terawatt-hours"); the unit is dropped in
  B07–B08 where it's on screen, to keep the reel near 100 seconds.

---

## 2026-11-12 — Pre-check, then by eye (build resumed after a pause)

Build paused on 11 November and resumed at 6 am on 12 November. Audio and alignment were already
complete and were re-checked; the narration transcribed back to the script (digits for spelled-out
numbers, nothing else), so nothing was reworded.

- **What resisted.**
  - B01 failed Gate A ("shapes never change"): the cards only changed outline colour. Each card now
    draws an underline under its name, a real shape change.
  - B03 had a cue 0.25 s late: the "176 TWh" animation ran 1.0 s but "four point four" is spoken 0.75 s
    after it. Shortened to 0.7 s. No timing was edited by hand.
- **Gates found, then fixed in the scene source:** B03 "2017" label on a line and under the 4.4% card;
  portrait B02 and B09 labels on lines and one past the safe edge; portrait B04 "estimate" stamp over
  its caption; portrait B06 ratio text on the first lever card.
- **By eye, after the gates passed:**
  - B02: the arrow landed on the "about 60 TWh a year" label; the label now sits under the line.
  - Portrait B03: the 4.4% card was crossed by the 2017 marker; the card moved right and the
    marker label is three short lines instead of one shrunken line.
  - Portrait B05: the two cards ran over the range band; narrower cards, and the first one moved
    below the "TWh a year" label.
  - Portrait B06: the "high end" caption touched the bar above it; bars spaced further apart.
  - B04 and B09: the "IEA, on all past figures" caption and the "today's estimates" label were
    touching shapes; moved clear.
