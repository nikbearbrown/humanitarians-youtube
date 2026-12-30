# FACTCHECK — How Green Screens Work

Status: checked by Claude, 2026-12-11; Verdict column added 2026-12-23 after comparing the measured rows with the evidence files again.

Every spoken or on-screen claim, with where it comes from. Two kinds of source:

- **MEASURED**: `greenscreen.py` → `evidence/run.log` and `evidence/measurements.json`. This is a made-up studio shot: a
  960×540 figure with fine hair strands and a semi-transparent veil, filmed in front of a coloured screen. Because the
  program builds the shot, it knows the true alpha of every pixel. Spill and a simulated colour-filter-mosaic sensor (RGGB, noise per
  photosite, bilinear demosaic) are added on top. No footage and no people are used.
- **SOURCED**: `week-16/_research/facts-greenscreen.md` (research pass, 2026-12-11), with the primary URLs below.

| Beat | Claim (as narrated / shown) | Value | Source | Verdict |
|---|---|---|---|---|
| B01 | Every pixel gets an alpha: 1 subject, 0 screen, edges in between | definition | standard alpha compositing; the program composites `alpha·fg + (1−alpha)·bg` | PASS |
| B01 | Pixels partly see-through (hair and veil) | 35,530 | MEASURED `image.soft_pixels` | PASS |
| B01/B02 | My veil's true alpha | 0.4 | MEASURED `image.veil_true_alpha` (set by the program) | PASS |
| B02 | Hard key: yes/no, best threshold found by sweep | 0.33 | MEASURED `hard_key.best_threshold` (swept 0.05–0.79 against the truth) | PASS |
| B02 | It lost every strand of hair; veil vanished completely | veil alpha 0.0; 2 levels | MEASURED `hard_key.veil_alpha_measured`, `levels_used` | PASS |
| B02 | Average error on hair and veil | 42% | MEASURED `hard_key.soft_pixels_mean_error` 0.421 | PASS |
| B03 | Colour difference: how much greener than red and blue, G − max(R,B) | method | the colour-difference principle of the 1959 patent US 3,158,477 (used for Ben-Hur, 1959, per the Academy); not narrated, and no person named (fellows-repo rule) | PASS |
| B03 | Veil came back at forty-one percent, against a true forty | 0.41 | MEASURED `difference_key.veil_alpha_measured` | PASS |
| B03 | Error on the hair dropped by more than two thirds | 42% → 12% (−71%) | MEASURED `soft_pixels_mean_error` 0.421 → 0.122; clip levels 0.16/0.78 by sweep | PASS |
| B04 | Green tint on my grey shirt's edges | 24.5 levels (0–255), shown and narrated as 24 (rounded down) | MEASURED `spill.green_excess_in_shot_0_255` = 24.5 | PASS |
| B04 | Fix: green never above the brighter of red and blue; tint to zero | 0.0 | MEASURED `spill.green_excess_after_suppression_0_255` | PASS |
| B05 | Most camera sensors have twice as many green pixels as red or blue | half green, ¼ red, ¼ blue | SOURCED: Eastman Kodak colour-filter-array patent US 3,971,065 (1976): green elements in "half of the element positions" — https://patents.google.com/patent/US3971065A/en | PASS |
| B05 | About thirty percent less noise in green in my test | 4.88 vs 6.90 levels (−29%) | MEASURED `why_green.green/blue.channel_noise_0_255` (same noise per photosite) | PASS |
| B05 | The screen colour vanishes from the subject too: green scarf | 98.9% keyed out on green, 0.0% on blue | MEASURED `why_green.*.scarf_keyed_out_pct` | PASS |
| B06 | One corner a third darker, a fold in the cloth | 35% darker corner, one fold shadow | MEASURED (set by the program) `lighting.darkest_corner_pct` | PASS |
| B06 | Key left nearly a third of the background behind; even light, half a percent | 31.7% vs 0.54% of background pixels with alpha > 0.1 | MEASURED `lighting.uneven_bg_leak_pct`, `even_bg_leak_pct` | PASS |
| B07 | Light the screen evenly; stand well back; don't wear its colour | advice | SOURCED: Adobe (even light, separate subject light, "about 10 to 15 feet" from the screen, avoid the key colour) — https://www.adobe.com/creativecloud/video/discover/how-to-use-green-screen.html ; Videomaker ("as far away from the backdrop as possible") — https://www.videomaker.com/article/f5/13055-the-keys-to-chromakey-how-to-use-a-green-screen | PASS |

## Honest limits (said or shown where they matter)

- **"Why green" is mixed in my test.** The green channel was 29% less noisy, as the colour-filter mosaic predicts. The key
  itself was no cleaner, though: blue's alpha noise on the screen was 0.026 against green's 0.028, and blue's overall
  error was 3.1% of pixels against green's 3.7%. So the film doesn't claim green keys more cleanly. It says green
  "comes out cleaner" (the channel noise, measured), then moves to the scarf, which is the clear result.
- **Whole-image composite error favours the hard key.** It averages 2.6 levels against 3.2 for difference plus
  despill, because sensor noise in the soft key's alpha spreads small errors everywhere. On the hair and veil pixels
  the difference key halves the error (18.8 → 9.0). The film only speaks about the hair and veil.
- **Both keyers were tuned on the truth** (threshold or clip levels by sweep), which is the best case for each and
  fair to both. A real keyer is tuned by eye.
- **Dropped from the script after the research pass:** a film-era reason for blue screens (sources contradict each
  other), and "the earliest blue screen" (travelling-matte patents go back to 1927).
