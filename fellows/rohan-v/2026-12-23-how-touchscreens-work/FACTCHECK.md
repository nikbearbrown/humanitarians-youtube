# FACTCHECK — How Touchscreens Work

Status: checked claim by claim by Claude, 2026-12-23, against the run and the sources; Rohan V.'s review pending.

Every spoken or on-screen claim, with where it comes from. Two kinds of source:

- **SIMULATED**: `touchscreen.py` → `evidence/run.log` and `evidence/measurements.json`. A 3D solve of the electric
  field at one crossing of a row and a column under cover glass, then a 15 × 32 screen built from that response with
  2% noise. The dimensions are assumed from published designs. **It is a model, not a measurement of any phone**, and
  the film says "my simulated screen" and "in my simulation".
- **SOURCED**: `week-17/_research/facts-touchscreen.md` (research pass, 2026-12-23), with the primary URLs in
  [SOURCES.md](./SOURCES.md).

Verdicts: PASS, with a note in brackets where it is an inference, a simplification or only partly tested.

| Beat | Claim (as narrated / shown) | Value | Source | Verdict |
|---|---|---|---|---|
| B01 | Under the glass is a grid of see-through wires, rows and columns | mechanism | SOURCED: Microchip mXT336UD datasheet ("transparent electrodes", "Indium Tin Oxide (ITO) or metal mesh") | PASS |
| B01 | My simulated screen: 15 columns, 32 rows, 480 crossings | 15 × 32 | SIMULATED (set by the program). Close to a real phone: 15 × 27 electrodes at 4.1 mm on an LG Nexus 5 (IUI 2019 paper) | PASS |
| B01 | Each crossing holds a tiny electric field | 0.69 pF | SIMULATED `crossing_pF`; sources give about 0.75 to 1 pF | PASS |
| B02 | A finger conducts, and pulls some field away from the crossing | mechanism | SOURCED: US 7,920,129 (field lines "shunted to ground through … the finger and the body") | PASS |
| B02 | In my simulation the signal dropped by fourteen percent | 0.69 → 0.592 pF, −14.2% | SIMULATED `finger_drop_pct`; published drops run from 7% to 33% by layout | PASS |
| B02 | The screen isn't feeling how hard you press | inference | follows from the mechanism: nothing bends or closes. Not a quote (see limits) | PASS (inference) |
| B03 | A chip drives one row, listens on every column, moves on; compares with the untouched value | mechanism | SOURCED: US 7,663,607; Infineon AN85951 ("the baseline value provides a reference level") | PASS (simplified) |
| B03 | Around a hundred times a second | 90–150 Hz | SOURCED: mXT336UD (90 Hz typical), PMC8399354 (120 Hz), Cypress Gen4 (150 Hz) | PASS |
| B04 | Crossings about four millimetres apart; a finger covers several | 4.1 mm | SOURCED (Nexus 5) and used in the simulation | PASS |
| B04 | The chip takes a weighted average | centroid | SOURCED: US 7,663,607 ("calculate the centroid of the touch region") | PASS |
| B04 | 5,000 simulated touches: nearest crossing off by 1.6 mm, average off by about a fifth of a millimetre | 1.60 / 0.22 mm | SIMULATED `position` (95% of touches within 2.56 / 0.51 mm) | PASS |
| B05 | Whole rows and columns only: two fingers give four possible spots, two are ghosts | 4, 2 | SIMULATED `two_fingers`; SOURCED: US 9,092,100 ("two phantom touches") | PASS |
| B05 | Reading every crossing shows the real two | 2 spots, 0 ghosts | SIMULATED; SOURCED: mXT336UD ("multiple touches can only be determined by mutual capacitance touch data") | PASS |
| B06 | One millimetre of fabric: signal fell to a fifth | 20.2% of a bare touch | SIMULATED `through.glove_1mm` | PASS |
| B06 | A plastic pen doesn't conduct; the screen saw almost nothing | −0.3%, shown as 0% | SIMULATED; SOURCED: US 5,945,980 (a non-conductive stylus "will not provide the same capacitive effect as a finger") | PASS |
| B06 | Touchscreen gloves have conductive thread in the tips, linking finger to glass | mechanism; shown as "FULL" | SOURCED: US 8,528,117; SIMULATED 109.3% with a 6 mm conductive patch | PASS (shown without the number) |
| B07 | Dry the glass; gloves with conductive tips; a finger, not a plastic pen | advice | SOURCED: Cypress brochure ("Moisture … can confuse an ordinary capacitive touchscreen controller"); the two glove and pen rows above | PASS |

## Honest limits (said or shown where they matter)

- **A model with assumed dimensions.** Wire widths, gaps and glass thickness come from published ranges, not from one
  phone. The percentage drop depends on the layout: published figures run from 7% to about a third.
- **"FULL", not "109%".** With a conductive patch, the simulated signal was slightly above a bare fingertip's, because
  the 6 mm patch is a flat contact. Printing 109% would suggest gloves beat fingers, so the screen says "FULL".
- **Averages are this model's.** 1.6 mm and 0.22 mm hold for 4.1 mm spacing, an 8 mm-radius fingertip and 2% noise. One
  controller datasheet quotes ±0.5 mm typical.
- **"Isn't feeling how hard you press" is an inference.** No source states it in those words. Some phones have had
  separate pressure sensors; this is about the touch grid.
- **One row at a time is the simple version.** Many controllers drive all rows at once with coded signals.
- **Gloves weaken the signal; they don't always block it.** Many phones have a glove mode, so the film says "a
  problem", not "impossible".
- **Phones often use both methods.** Row-and-column totals still help with water and thick gloves; B05 doesn't say
  they are gone.
- **Left out:** 240 scans a second (no source found), screen protectors (no measurement found; simulated 78.8% is in the
  log only), and "water acts like a finger" (a drop can push the signal either way).
