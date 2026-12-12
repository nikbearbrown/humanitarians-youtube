# Frictional log — ML for SERS Review Paper (Paper 2 of 3), Week of 9 Nov

## 2026-11-09 — revising Section 5.3, Current State and Evidence Gaps

- **Period:** 8–14 Nov 2026 (week 2 of the 1 Nov 2026 – 31 Jan 2027 agreement)
- **Video (progress):** https://drive.google.com/file/d/1kG82dreb0yyAu8N2hurwfR5zEMAR5jqb/view?usp=share_link — *Week of Nov 9: Where the Evidence Stands*
- **Evidence folder:** https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/kumar-n/11092026_ProjectUpdate
- **Evidence:** paper draft, with the original and current versions of
  Section 5.3 (https://docs.google.com/document/d/1yMAE0CghIcEXnI67sW6jCQ1tVSY3qqnLF1kgoWTtlKo/edit);
  video files `README.md`, `beat_sheet.json`, `scenes.py`, `FACTCHECK.md`
  and `PROMPTS.md` in this folder
- **Backfilled:** written in December 2026 from the video materials and drafts,
  not during the week it describes.
- **Supervisor updates:** bi-weekly progress meetings with Edward Olano
  continued; not written up or committed to GitHub at the time.

**What I was working on.** Section 5.3, the bottom line of the monitoring
chapter. It sorts capabilities into two lists: what is supported by evidence,
and what is not yet field-validated. After the Xi et al. system entered
Sections 5.1 and 5.2, this summary no longer matched the text above it. The
goal was to bring it into line without overstating what had changed.

**What I tried, and what I expected.**
- I expected a summary section to need only small edits, since its job is to
  restate the sections above it.
- I expected the new evidence either to close one of the gaps or to leave the
  lists as they were.
- I expected the drift wording to be settled, since the lab-versus-field
  distinction had already come up in Section 5.1.

**Where it resisted, and what I did next.**
- **The new evidence narrowed the gaps without closing any of them.** Xi et
  al. joined the supported list, tagged as multi-modal rather than SERS-only.
  Nothing came off the not-yet list. Two items got precise qualifiers
  instead: drift is measured for days, not weeks, and only SERS-only sensor
  networks remain untested, since multi-modal fusion has now been shown.
- **"Narrowed" needed saying where.** I rewrote the closing sentence to state
  where the gap moved. On two axes, validation time and whether SERS works
  alone or with other sensors, only one corner has evidence: hours to days,
  multi-modal. The opposite corner, weeks of SERS-only monitoring, remains
  essentially unaddressed.
- **The drift error from Section 5.1 came back.** The new supported entry
  said Xi et al. "quantified short-term drift under real continuous
  operation." That repeats the mistake the Section 5.1 fact-check caught: the
  drift was measured in a 72-hour lab flow-through test, and the field run
  was a separate 24-hour deployment. The video labels the tests separately;
  the paper still needs the fix in both sections. The error recurred because
  it was my own misreading of the study, and it was not caught until the
  video fact-checks in December, so the summary inherited it.
- **The field site was a river, not wastewater.** The Xi et al. deployment was
  at a mixed urban and agricultural river site. So continuous monitoring in
  real wastewater, the setting this paper is about, remains fully open.
  The section should say so in its first not-yet item.

**What Claude contributed, and what I did with it.**
- During research: I used AI mostly to find links to relevant papers. I read
  those papers myself, asked AI whether my reading of them made sense, and
  then rewrote Section 5.3 against the guidelines we had set for every
  section.
- Video: I gave Claude my original and revised Section 5.3 and the change
  log, and asked it to write the beat sheet, the Manim scene files and the
  fact-check. I approved the beat structure before any files were written,
  and reviewed the results.
- Accepted: the fact-check's lab-versus-field labelling and the
  river-not-wastewater note; labelling the two-by-two gap grid as schematic.
- Rejected or changed: the idea that new evidence should move items off the
  not-yet list. It qualified two items but closed none.
- This log was drafted with Claude from my beat sheet, scenes and fact-check.
  I reviewed and corrected it.

**What I understand now, and what I still do not.**
- Understood: a summary section has to be revised every time the sections
  above it change, or it quietly contradicts them.
- Understood: one misreading of a source spreads into every section that
  cites it. Checking a source once, carefully, at the start would have
  stopped the drift error before it reached two sections.
- Understood: "the gap narrowed" is only useful if it says along which
  dimension. Here it narrowed for short, multi-modal monitoring and not at
  all for long, SERS-only monitoring.
- Still open: reword the new supported entry, and the Section 5.1 drift
  paragraph, to separate the 72-hour lab test from the 24-hour field
  deployment; note that the field run was in a river, so wastewater
  monitoring remains open.
