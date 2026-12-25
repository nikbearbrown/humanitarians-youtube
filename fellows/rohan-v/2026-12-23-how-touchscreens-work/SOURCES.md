# SOURCES — How Touchscreens Work

Full notes, quotes and verdicts: `week-17/_research/facts-touchscreen.md` (research pass, 2026-12-23). Pages read
2026-12-23. No person is named here, in the narration or on screen (fellows-repo rule).

## The grid and the signal

- Microchip, mXT336UD-MAU002 touchscreen controller datasheet: transparent electrodes, ITO or metal mesh, 0.15 to
  10 pF at a crossing, 90 Hz typical report rate, ±0.5 mm typical accuracy.
  <https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2736/mXT336UD-MAU002_2.0.pdf>
- US patent application 2008/0309633: about 1 pF at each crossing, a finger changes it by about 10%.
  <https://patents.google.com/patent/US20080309633A1/en>
- US patents 7,920,129 (field shunted through the finger and body) and 8,279,180 (0.75 pF, 0.25 pF change).
  <https://patents.google.com/patent/US7920129B2/en> · <https://patents.google.com/patent/US8279180B2/en>
- A Dublin City University master's thesis on touch-sensor simulation: layouts, dimensions and drops from 7% to 31%.
  <https://doras.dcu.ie/20201/1/MastersCorrectionsFinal.pdf>

## Scanning, position, ghosts

- US patent 7,663,607: one line driven at a time, the scan repeats, the centroid gives the position.
  <https://patents.google.com/patent/US7663607B2/en>
- Infineon AN85951, CapSense design guide: baseline, ghost touches with row/column sensing.
  <https://www.infineon.com/content/dam/infineon/row/public/documents/faq/an85951-psoc-r-4-and-psoc-6-mcu-capsense-r-design-guide.pdf>
- A 120 Hz readout chip for a phone display: <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8399354/>
- Cypress TrueTouch Gen4 brochure (150 Hz):
  <https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/744/TrueTouch_Gen4_Brochure_10-21-14.pdf>
- An IUI 2019 paper: 15 × 27 electrodes, 4.1 mm, on an LG Nexus 5.
  <https://www.medien.ifi.lmu.de/pubdb/publications/pub/le2019investigatingthe/le2019investigatingthe.pdf>
- US patent 9,092,100: two phantom touches. <https://patents.google.com/patent/US9092100B2/en>

## Gloves, pens, water

- US patent 8,528,117: conductive thread in glove tips. <https://patents.google.com/patent/US8528117B2/en>
- US patent 5,945,980: a non-conductive stylus. <https://patents.google.com/patent/US5945980A/en>
- Cypress TrueTouch brochure: moisture can confuse a controller.
  <https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/780/TrueTouch_Touchscreen_Solutions_3-24-15.pdf>

## Simulation inputs

- Corning Gorilla Glass Victus product sheet: 0.4 to 1.2 mm, permittivity about 6.8 (7 used).
  <https://www.corning.com/microsites/csm/gorillaglass/PI_Sheets/Gorilla_Glass_Victus_PI_Sheet.pdf>
- Film and adhesive layers: the thesis above.
