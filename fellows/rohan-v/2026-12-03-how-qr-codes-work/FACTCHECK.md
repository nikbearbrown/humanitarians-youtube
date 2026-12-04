# FACTCHECK — How QR Codes Work

Status: claims checked 2026-12-03 by an independent fact-check agent (Claude Code) against `week-14/_research/facts-qr.md`,
`qr.py`, `evidence/run.log` and `evidence/results.json` (plus qrcode.com and Google Patents for row 26); 4 claims were held
UNVERIFIED and have been re-worded as proposed (now CORRECTED); Rohan V.'s review of the 4K finals still to come.

Every spoken claim, plus the on-screen strings of B00, B07 and B08 (B01–B06 visuals not built at check time, so
their narration only), its source, and its verdict. "The run" means `qr.py` → `evidence/run.log` /
`evidence/results.json` / `evidence/scene.json`. It is a **from-scratch QR encoder** (byte mode only, versions 1–6
only, levels L/M/Q/H, all 8 masks scored by the 4 penalty rules) encoding one message, the channel URL
`https://www.humanitarians.ai` (28 bytes). Each level gets the smallest version that fits, so the four codes are
**different sizes**: L = version 2 (25×25), M = version 3 (29×29), Q = version 3 (29×29), H = version 4 (33×33). The
video's "my code" (B01, B03) is the **level-M** code; B04's damage picture and B05's "highest-level code" are the
**level-H** code. Decoding is by an independent decoder, OpenCV's `QRCodeDetector`, on perfect synthetic images
(8 px per module, 4-module quiet zone): no camera, print, blur, tilt or lighting. OpenCV's own encoder produced the
identical module grid at 4/4 levels (remainder bits excluded); OpenCV's main detector read 31/32 level×mask codes, the
32nd (Q, mask 7) was read by its second detector. Damage = whole codewords with every bit flipped, chosen at random
(seed 20261203, 60 trials per count), compared with the Reed-Solomon per-block limit (each block fixes up to half its EC
codewords). It never touches finders or format information, and it counts codewords, not area. The logo test blanks a
centred white square, growing one module at a time until the first failure. **One message, one decoder, clean images:
the numbers describe these four codes, not QR codes in general.** No person is named (fellows-repo rule); the presenter
and the code's designer are referred to by role. Confidence: HIGH / MED as graded in the fact sheet; "measured" = a
number from the run. Verdicts: PASS, PASS (simplified), EXEMPT (a title card, not a claim); UNVERIFIED = held, blocks
GATE F.

| # | Beat | Claim (as spoken / shown) | Source | Confidence | Verdict |
|---|---|---|---|---|---|
| 1 | B00 | Opening line "Hi, I am … and this video is about …" | `docs/FELLOWS-SUBMISSION.md` line 29 (verbatim; the fellows repo was not on this drive at check time, wording matches the week-13 check) | — | PASS |
| 2 | B00 | AI narration disclosed | on screen "Narration: AI voice (Kokoro af_bella), script by …" (presenter's first name + initial only) + `metadata.ai_disclosure` | — | PASS |
| 3 | B00 | "how a square of dots holds a link, and why a scratched one still scans". Screen: "How does a QR code hold a link, and still scan when it's scratched?" | topic statement; answered by B01–B05. "Scratched" is simulated in the run as destroyed codewords, not a real scratch | — | PASS (simplified) |
| 4 | B00 | "I built my own encoder to see how" | `qr.py` (own GF(256)/Reed-Solomon, placement, masks, format bits); run: OpenCV's encoder gives the identical grid at 4/4 levels; OpenCV decoded all 4 chosen codes. Limited to byte mode, versions 1–6 | measured | PASS |
| 5 | B00 | Screen: "corner squares tell the camera where it is" / "the bytes snake through the grid" / "spare bytes repair the damage" | §2 (finders, placement), §3 (Reed-Solomon); summary of B01, B02, B04. "Repair the damage" means damage within the limit (row 19) | HIGH | PASS (simplified) |
| 6 | B01 | A QR code is a grid of squares called modules | §2 ("Each black or white square is a 'module'") | HIGH | PASS |
| 7 | B01 | "mine is twenty-nine by twenty-nine" | run: "level M: version 3 (29x29 = 841 modules)"; side = 17 + 4 × 3 (§2). "Mine" = the level-M code; my L code is 25×25 and my H code 33×33, so the B01 visual must show the M code | measured | PASS |
| 8 | B01 | Three big corner squares tell the camera where the code is and which way up | §2 (three 7×7 finders in three corners; "Readable from any direction in 360°") | HIGH | PASS |
| 9 | B01 | Their stripes, one, one, three, one, one, were picked because that pattern is rare in print | §2 ("1:1:3:1:1", "the least used ratio of black and white areas on printed matter") | HIGH | PASS |
| 10 | B02 | "Everything else is data" → now "Almost everything else is data" | run, level M: 841 modules = 147 finder + 567 data + **127 other fixed modules** (45 separator, 26 timing, 25 alignment, 30 format, 1 dark). §2 lists timing, alignment and format information as non-data parts, and format info is what tells the scanner the level and mask (B03, B04). So 18% of the non-corner modules are not data. Proposed: "Almost everything else is data." (the cue `data` anchor "everything else is data" is still in the phrase; check the resolver's case handling) Re-worded as proposed. | measured / HIGH | CORRECTED |
| 11 | B02 | The link becomes bytes, which snake through the grid two columns at a time, from the bottom right corner | §2/§5 (byte mode); `qr.py` `place()`: starts at column n−1, bottom row, two columns per pass, alternating up/down, skipping column 6 | HIGH | PASS |
| 12 | B02 | My link is twenty-eight bytes, plus a short header | run: "https://www.humanitarians.ai (28 bytes)"; header = 4-bit mode + 8-bit length = 12 bits. Not said: a terminator and padding bytes then fill the code's 44 data codewords | measured | PASS |
| 13 | B03 | Data can form patterns that confuse a camera, like a fake corner square | §4 (penalty rule for finder-like 1:1:3:1:1 runs; "Masking breaks up patterns … that might confuse a scanner") | HIGH | PASS |
| 14 | B03 | The encoder tries eight masks that flip the data, scores each, and keeps the cleanest | §4 (8 masks, 4 penalty rules, lowest score wins); masks flip data **and error-correction** modules, never finders/timing/alignment | HIGH | PASS (simplified) |
| 15 | B03 | "Mine scored five hundred and nine; no mask at all, eight hundred and sixty-seven" | run "masks (level M)": mask 0 → 509 (chosen); "no mask at all" → 867. Level M = the 29×29 code of row 7, consistent. Not claimed: that every mask beats no mask (mask 5 scored 905). The unmasked grid is scored with its format strips blank, so 867 is approximate | measured | PASS |
| 16 | B04 | Spare bytes let a scanner repair damage, using a method called Reed-Solomon | §3 ("adding a Reed-Solomon Code to the original data") | HIGH | PASS |
| 17 | B04 | … the highest of four levels | §3 (L, M, Q, H; H restores the most) | HIGH | PASS |
| 18 | B04 | About two thirds of the bytes are spares | run, level H: 36 data + 64 EC = **64%** of 100 codewords (`ec_share` 0.64). Two thirds is 66.7%; "about" covers it. Other versions at H are similar (v1-H 17/26 = 65%, from the standard's block table in `qr.py`) | measured | PASS |
| 19 | B04 | "and they can fix about a third of the code" → now "they can repair up to about thirty percent of the bytes, if the damage is spread out" | §3: H restores **about 30% of codewords**; DON'T: "you can destroy 30% of the code anywhere" (codewords, not area). Run: "Reed-Solomon limit 32 (32.0%) **if spread evenly** over its 4 block(s)", but with random damage H "always decoded up to 13 destroyed (13.0%), half the time up to 26 (26.0%)": each block of 25 fixes only 8, so unlucky damage fails far below a third. "Of the code" reads as area and "a third" overstates the standard's 30%. Proposed: "and they can repair up to about thirty percent of the bytes, if the damage is spread out." (move cue `third` to "thirty percent") Re-worded as proposed. | measured / HIGH | CORRECTED |
| 20 | B04 | When I destroyed random bytes, the decoder failed exactly where the maths said it would, in over ninety-nine percent of trials | run "decoder agreed with the per-block limit": L 100.0%, M 99.9%, Q 100.0%, H 99.7%, so true at **all four** levels. "The maths" = the per-block Reed-Solomon limit, not "a third". Disagreements: 8 of 4,980 trials (1 at M, 7 at H), all the decoder failing where the maths said it could repair; never the reverse. Many trials are easy cases (no damage, hopeless damage), but in H's uncertain range (12–31 destroyed) agreement is still about 99.4% | measured | PASS |
| 21 | B05 | That's how a logo fits in the middle: the scanner treats it as damage | §3 safe wording (inferred, not quoted from Denso Wave); run: blanking the centre decodes up to a size that grows with level | MED | PASS (simplified) |
| 22 | B05 | On my highest-level code, a blank square thirteen modules wide still scanned | run "logo": "H: 13x13 modules (15.5% of the symbol)", on the 33×33 code (not the 29×29 of B01; the B05 visual must use the H code) | measured | PASS |
| 23 | B05 | At the lowest level, only four | run: "L: 4x4 modules (2.6% of the symbol)". Note the L code is smaller (25×25), so 13 vs 4 compares different-sized codes; by area it is 15.5% vs 2.6%, still a large gap | measured | PASS |
| 24 | B06 | QR codes came from Denso Wave, a Toyota group parts maker | §1 safe wording ("Denso Wave, a Toyota-group parts maker"); does not say Toyota invented it (DON'T line respected). In 1994 Denso Wave was "a division of DENSO CORPORATION"; it is the parent Denso that makes car parts | HIGH / MED | PASS (simplified) |
| 25 | B06 | … in nineteen ninety-four, to track car parts | §1 (announced 1994; adopted "for use in their electronic Kanban") | HIGH | PASS |
| 26 | B06 | "It holds the patent but chose not to enforce it" → now "It patented the design but chose not to enforce the patent, so anyone can make them" | §1: Denso Wave "declared that it would not exercise" its rights; standards page: it "has waived the rights to a patent in its possession (Patent No. 2938338) for standardized QR Codes only" (https://www.qrcode.com/en/about/standards.html). But the core patents are from 1994: JP application filed 1994-03-14; the US counterpart US 5,726,435 is listed **"Expired"**, anticipated expiration 2015-03-14 (https://patents.google.com/patent/US5726435A/en). Japan's 20-year term would end about 2014 (inference). "Holds" in the present tense is very likely out of date. "Chose not to enforce" matches the facts. Proposed: "It patented the design but chose not to enforce the patent, so anyone can make them." Re-worded as proposed. | HIGH (waiver) / MED (expiry) | CORRECTED |
| 27 | B06 | … so anyone can make them | §1 (no licence fee; "no licensing contract is required"). The waiver covers standardized codes; the word "QR Code" is a trademark (not claimed otherwise) | HIGH | PASS |
| 28 | B06 | Since a QR code is just a link in disguise, check where it goes before you tap | §6 safe wording verbatim; FTC 2023 ("inspect the URL before you open it") | HIGH | PASS |
| 29 | B07 | Leave a blank border around it | §2 (quiet zone: "a margin of four modules"); the run's images use a 4-module quiet zone. The width is not spoken | HIGH | PASS |
| 30 | B07 | Pick a higher level if it will get dirty or carry a logo | §3 (Q or H where codes "get dirty"; logo as damage, MED); run rows 22–23. Trade-off not spoken: a higher level makes the code bigger (run: L 25, M 29, H 33 for the same link) | HIGH / MED | PASS |
| 31 | B07 | Keep the link short so the code stays small | §3/§5 capacity; `qr.py` block table: at level M, version 1 (21×21) holds up to 14 bytes, version 2 (25×25) up to 26, version 3 (29×29) up to 42. My 28-byte link missed 25×25 by 2 bytes, so a shorter link really does give a smaller grid. "Small" = fewer modules (at the same print size, bigger, easier modules) | HIGH / measured | PASS |
| 32 | B07 | Screen: title "Make a Good QR Code", lede "Corners, a border, spare bytes.", steps "Leave a blank border." / "Higher level for logos or dirt." / "Short link, smaller code." | summary of B01, B04 and rows 29–31 | — | PASS |
| 33 | B07 | Screen sparkLine: "Spare bytes turn damage into nothing." → now "Spare bytes turn small damage into nothing." | Absolute: the run shows damage beyond the limit always fails (rows 19–20; level H failed half the time at 26 destroyed codewords, L beyond 5), and §3's DON'T line warns damage to finders or format info can break a scan regardless. Proposed: "Spare bytes turn small damage into nothing." (update `SPARK_TEXT` for GATE T to match) Re-worded as proposed. | measured / HIGH | CORRECTED |
| 34 | B08 | "Corners to find it, a snake of bytes, and spares to fix it. I'm …, for Humanitarians AI." | summary of B01, B02, B04; sign-off uses the phonetic first name only | — | PASS |
| 35 | B08 | Screen: "How QR Codes Work", "@HumanitariansAI", presenter's first name + initial | title card | — | EXEMPT |

## Held rows: proposed wording (4 rows, all re-worded as proposed: now CORRECTED)

- **Row 10 (B02).** Current: "Everything else is data." Proposed: "Almost everything else is data." One word longer.
- **Row 19 (B04).** Current: "… about two thirds of the bytes are spares, and they can fix about a third of the code."
  Proposed: "… about two thirds of the bytes are spares, and they can repair up to about thirty percent of the bytes, if
  the damage is spread out." Keeps the 2N rule honest (64 spares fix up to 32) and matches the standard's 30%. Re-anchor
  cue `third`.
- **Row 26 (B06).** Current: "It holds the patent but chose not to enforce it, so anyone can make them." Proposed: "It
  patented the design but chose not to enforce the patent, so anyone can make them." True whether or not the patents
  have expired.
- **Row 33 (B07 screen).** Current: "Spare bytes turn damage into nothing." Proposed: "Spare bytes turn small damage
  into nothing."

## Arithmetic, checked separately

- **Sizes.** side = 17 + 4 × version: v2 = 25, v3 = 29, v4 = 33 (run). Module parts at M: 147 + 45 + 26 + 25 + 30 + 1 +
  567 = 841 = 29².
- **Header.** Byte mode: 4-bit mode indicator + 8-bit count = 12 bits, then 28 × 8 = 224 bits; 236 bits fit level M
  version 3's 44 data codewords (352 bits), not version 2's 28 (224 bits). Hence 29×29.
- **Spares.** Level H, version 4: 4 blocks × (9 data + 16 EC). 64 ÷ 100 = 64%; each block fixes 16 ÷ 2 = 8, so 32 in all
  (32%) only if the damage falls 8, 8, 8, 8. Random damage of 13 can already put 9 in one block.
- **Agreement.** Trials per level = 60 × number of damage counts tried: L 540, M 1,020, Q 1,320, H 2,100 (4,980 in all).
  Curve-vs-theory gaps give 1 disagreement at M (13 destroyed) and 7 at H (14, 16, 17, 23 and three at 25), all decoder
  failures where the per-block limit said "repairable"; 1 − 8 ÷ 4,980 = 99.84% overall.
- **Masks.** Level M totals 509, 787, 615, 617, 637, 905, 674, 714; minimum 509 (mask 0), balance penalty 0 for all.
  No mask: 281 + 306 + 280 + 0 = 867.
- **Logo.** 13² ÷ 33² = 15.5%; 4² ÷ 25² = 2.6%; M 8² ÷ 29² = 7.6%; Q 10² ÷ 29² = 11.9%.

## Not claimed

- That the run's percentages hold for real, printed, photographed codes; they are clean synthetic images read by OpenCV.
- That a third (or 30%) of a code's **area** can be destroyed anywhere (§3 DON'T line).
- That Toyota invented the QR code (§1 DON'T line); that Denso Wave "gave up" its patent (§1 DON'T line).
- That every mask beats no mask (mask 5 scored 905 > 867).
- That a QR code can only hold a link; "a link in disguise" is the FTC-safe advice wording, not a capacity claim.
- Anything about the designer's board-game inspiration or "five times faster" (§1, his claim, not used).
