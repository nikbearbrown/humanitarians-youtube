# SOURCES — The Fellows YouTube Publishing Script

- Likhith's Apps Script project (Part 2 of the Fellows video pipeline), the Part 2 source files (Main, Rules, Config, Log, Folders, Debug, appsscript.json). Copied verbatim into `evidence/` as `*.source.js`, `Rules.js`, `titleFrom.js` (Main.js lines 277–288).
- Runs: `evidence/rules_run.js`, `title_run.js`, `sim.js` (mocked Drive / Sheets / YouTube in a node vm; no Google calls), outputs in `*.out.txt`. `master_sizes.out.txt` = ls -l of Likhith's own renders.
- Part 1 (the 4K check) is not Likhith's work: shown only as the input Pass folder.
- Project status (tested end to end on a test folder, next steps): Likhith's brief, 2026-11-29.
- Logos: icons/logos/google-drive, google-sheets, youtube (copied to runtime/remotion/public/logos/).
