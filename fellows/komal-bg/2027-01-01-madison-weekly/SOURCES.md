# SOURCES — Madison Weekly — Jan 1.

Internal research. Collective Madison voice. No teammate names.

## Rails spoken on film

1. **Gavia-test-checklist-2026-12-29.xlsx.** Later receipt. Sheets:
   Summary, Checklist (67 rows), Issues (7), Automated (15 suites).
   COUNTIF on Checklist status: **64 Pass · 1 Fixed · 1 Fail · 0 Partial
   · 1 Not tested** of 67. Ticked off = (Pass+Fixed+Fail+Partial)/67 =
   66/67, shown as 99% on the Summary sheet. Suites passing: 15 of 15
   (`COUNTIF` on Automated Result). Date tested: 14 December 2026; open
   rows rechecked 28 and 29 December 2026. App: Gavia 0.7.0 in
   `/Applications`; on 29 December, the macOS installer from pull
   request 46, whose fixes are merged to main and ship in 0.7.1.
   **Do not claim 0.7.1 is live.**

2. **Three rows that are not Pass (Checklist).**
   - Row 25 · Invasive plants · Vegnet on open water · **Fail.**
     `drone_two_loons.jpg` flagged Common reed 43% and 30% over open
     water. Model false positive, not an app bug. Issues #2.
   - Row 48 · Check an audio · Drag and drop recording · **Not tested.**
     Same window-wide drop fix as photos; photo drop confirmed; a
     recording drop is not yet tried. Recheck in 0.7.1. Issues #7.
   - Row 60 · Settings · Storage: Use default · **Fixed.** Test passes
     (no nested Gavia/). Not rechecked by hand: it moves your history.
     Ships in 0.7.1. Issues #1.

3. **Row 36 now Pass.** Drag and drop photos. Confirmed on pull request
   46's macOS build. That is the extra Pass vs the Dec 25 / 28 Dec
   deck (63 pass, 2 fixed waiting recheck).

4. **Four Rows Left** slides (`four-rows-left-2026-12-25-slides.html`).
   Kick: week of December 25, 2026. Title names a teammate — not used.
   Last slide GitHub URL — not spoken, not on the cut. Used on film
   only for the Vegnet still (slide 8): 43% / 30% over open water,
   cutoff 25%. Counts on slides 2–3 (63 pass, four left) are **older
   than the 29 Dec sheet** and are not the current receipt.

5. **Automated.** 343 frontend / 168 Rust / 15 of 15. Spoken as fifteen
   of fifteen suites, not the inner command list.

## What this reel does not claim

- That 0.7.1 is on the App Store or installed as the daily app.
- That Use default was rechecked by hand.
- That recording drop was tried.
- That Vegnet was retrained.
- VeriScope / TwiBot-20 / live Instagram (that was Dec 18).
- Teammate names. GitHub URLs.
- Exploit detail on the Linux dependency advisory (not this week's sheet).

Distinct from: *Madison Weekly — Dec 25.* *Madison Weekly — Dec 18.*
*The Pre-Test.*
