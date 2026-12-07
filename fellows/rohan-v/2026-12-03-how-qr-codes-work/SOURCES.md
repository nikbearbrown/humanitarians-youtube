# SOURCES — How QR Codes Work

Full notes, confidence levels and the "don't say" items: `week-14/_research/facts-qr.md`. Checked 2026-12-03. No
person is named here, in the narration or on screen (fellows-repo rule); the code's designer is referred to by role.

## Origin and patent

- Denso Wave, "History of QR Code": announced in 1994 by Denso Wave, then "a division of DENSO CORPORATION"; adopted
  by the auto industry "for use in their electronic Kanban"; the 1:1:3:1:1 finder ratio chosen as "the least used
  ratio of black and white areas on printed matter"; "QR" stands for Quick Response.
  <https://www.qrcode.com/en/history/>. B01, B06.
- SlashGear on the Toyota connection: Denso is a Toyota-group company; the code came from a subsidiary, not from
  Toyota itself, which is why the film says "a Toyota group parts maker" and never that Toyota invented it.
  <https://www.slashgear.com/1850019/qr-code-inventor-toyota-connection/>. B06.
- Denso Wave, "Standards": the patent right waived "for standardized QR Codes only" (Patent No. 2938338); AIM
  standard 1997, JIS X 0510 in 1999, ISO in June 2000. <https://www.qrcode.com/en/about/standards.html>. B06.
- Google Patents, US 5,726,435: the US counterpart, listed as expired (anticipated expiration 2015-03-14). Why B06
  says "patented the design but chose not to enforce the patent" rather than "holds the patent" (FACTCHECK row 26).
  <https://patents.google.com/patent/US5726435A/en>. B06.
- Denso Wave, FAQ: no licence fee, "no licensing contract is required"; the word "QR Code" is a registered
  trademark (the word only, not the pattern). <https://www.qrcode.com/en/faq.html>. B06.
- IEEE Spectrum on how the design was inspired: the designer's own account (a board game, "five times faster").
  <https://spectrum.ieee.org/how-a-board-game-and-skyscrapers-inspired-the-development-of-the-qr-code>. Background;
  not stated.

## Structure

- Denso Wave, "QR Code version": modules; versions 1 (21 × 21) to 40 (177 × 177), 4 modules more per side each
  version, so side = 17 + 4 × version. <https://www.qrcode.com/en/about/version.html>. B01.
- Denso Wave, "About": three finders make the code "Readable from any direction in 360°".
  <https://www.qrcode.com/en/about/>. B01.
- Thonky, "Module placement in matrix": finders, separators, timing, alignment from version 2, the dark module,
  version information from version 7. <https://www.thonky.com/qr-code-tutorial/module-placement-matrix>. B01, B02.
- Keyence, "QR Code" basics: timing patterns, format information ("contains the error correction rate and mask
  pattern"), the quiet zone of four modules.
  <https://www.keyence.com/ss/products/auto_id/codereader/basic_2d/qr.jsp>. B01, B02, B07.

## Error correction and masks

- Denso Wave, "Error correction feature": "adding a Reed-Solomon Code to the original data"; fixing N codewords needs
  2N spares; "Level M (15%) is most frequently selected"; Q or H where codes "get dirty"; a higher level leaves less
  room for data. <https://www.qrcode.com/en/about/error_correction.html>. B04, B07.
- The four levels restore about L 7%, M 15%, Q 25%, H 30% of codewords (Keyence, above; Wikipedia,
  <https://en.wikipedia.org/wiki/QR_code>). B04 ("up to about thirty percent of the bytes").
- A logo works because error correction treats the covered modules as damage: inferred in the fact sheet (§3, MED),
  not quoted from Denso Wave, and measured in the run. B05.
- Thonky, "Data masking": eight masks, four penalty rules, the lowest score wins; masks touch only data and
  error-correction modules. <https://www.thonky.com/qr-code-tutorial/data-masking>. B03.

## Capacity

- Keyence and Wikipedia (above): the version-40 maximums per mode; Denso Wave's FAQ for "about 3 KB or less".
  Background; not stated. B07's "keep the link short" rests on `qr.py`'s block table (FACTCHECK row 31).

## Today, and the advice

- FTC consumer alert, December 2023: scammers cover QR codes with their own; "inspect the URL before you open it".
  <https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information>. B06.
- Apple developer video 206, fall 2017 (iOS 11 camera scanning), Android Authority on Google Lens, Wikipedia on Alipay, and
  the IMF on UPI (fact sheet §6). Background; not stated.

## Evidence and tools

- `qr.py`, `build_hf.py`, `author_sheet.py`, `hyperframes/scenes/` and `evidence/` in this folder; the shared week
  kit in `week-14/_kit/` (`hfkit.py`, `hfparts.py`, `kit3.js`, `author.py`, `add_qc.py`, `vertical_strings.py`,
  `inkfloor.py`); `week-14/run_audio.sh`, `render_hf.sh`, `snap.sh`, `hfgate.py`.
- OpenCV 5.0.0 (`QRCodeDetector`, `QRCodeDetectorAruco`, `QRCodeEncoder`) and NumPy 2.5.2, the versions installed on
  the build machine on 2026-12-03.
- three.js 0.187.0 (MIT licence), shipped in `hyperframes/assets/` (`three.module.min.js`, `three.core.min.js`,
  `three-LICENSE.txt`); vendored for the week in `week-14/_vendor`.
- HyperFrames 0.8.43 (HTML rendered to video, GSAP timeline); Remotion 4.0.535 for B00, B07, B08; Kokoro `af_bella`
  for the narration; Source Serif 4 and Inter for type.
