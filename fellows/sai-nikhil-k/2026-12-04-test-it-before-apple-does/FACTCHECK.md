# FACTCHECK — Test It Before Apple Does

Every figure is read from `evidence/*.out` by `build_beats.py`, which asserts them before it writes the sheet.

| Claim | Where | How verified | Result |
|---|---|---|---|
| App Review sets no speed target | B01, B06 | Read the full guidelines text for a speed or time threshold (2026-12-07); performance appears only as 2.1 and 2.4.2 | ✓ |
| Rejects crashes; battery, heat; private APIs | B01 | 2.1(a), 2.4.2, 2.5.1, verbatim in `evidence/apple_rules.md` | ✓ |
| Mac: must be sandboxed; no self-updating | B01 | 2.4.5(i), 2.4.5(vii) | ✓ |
| M2 Pro, 0.17 s a photo (one pass, median) | B02, B00, B06 | `perf_check_0.6.0.out`: median 0.174 s over 26 photos, median of 3 runs each | ✓ |
| Tiled median 2.8 s, slowest 5.5 s | B02 | same: 2.797 s, max 5.459 s (5253 × 7004 photo, 63 tiles) | ✓ |
| Peak memory about 580 MB | B02 | `/usr/bin/time -l`: peak memory footprint 581,485,696 B (whole run; includes 63.4 MB of photo files held in memory) | ✓ (upper bound) |
| Tiles 640 px, overlap a fifth, step 512 | B03 | `preprocess.rs` defaults (640 input, overlap 0.2); ⌊640 × 0.8⌋ = 512 asserted | ✓ |
| First photo: 9 columns × 5 rows = 45 tiles | B03 | 4282 × 2335: ⌈3642/512⌉ + 1 = 9, ⌈1695/512⌉ + 1 = 5; perf_check counted 45; asserted equal | ✓ |
| 76 ms a tile → about 3.4 s; it took 3.35 s | B03 | median per-tile time over the split 0.076 s; 45 × 0.076 = 3.42; measured 3.350 s | ✓ |
| No sandbox | B04 | `appstore_check_0.6.0.out`: no entitlements at all | ✓ |
| A disk image, not a signed installer | B04 | release ships a DMG; DMG unsigned; 2.4.5(ii) + Tauri: upload a .pkg signed with Mac Installer Distribution | ✓ |
| Its own updater, pointed at GitHub | B04 | `tauri-plugin-updater/2.14.1` and the `…/releases/latest/download/latest.json` endpoint in the binary; `can_self_update() = true` | ✓ |
| Models ship inside the app | B04 | `Contents/Resources/models`: loon_v1, veg_v1 (.onnx + .json) | ✓ |
| Store category is set | B04 | Info.plist `LSApplicationCategoryType = public.app-category.utilities` | ✓ |
| Links no private frameworks | B04 | `otool -L`: 0 PrivateFrameworks; Tauri `macos-private-api` feature off | ✓ (narrow claim; SOURCES #4) |
| Sandboxed copy still runs; library moves into its container | B05 | `sandbox_test_0.6.0.out`: up 20 s of 20 s; `gavia.db` under `~/Library/Containers/…sandboxtest/Data/Library/Gavia` | ✓ |
| Storage outside the container → crash at launch, "Operation not permitted" | B05 | same: "Failed to setup app … Could not create … Operation not permitted (os error 1)", Abort trap 6, folder never created; macOS crash reports `gavia-2026-12-07-0036*.ips` | ✓ |
| "as its settings allow" | B05 | `chooseDataDir` in settingsService.ts; Settings folder and `GAVIA_DATA_DIR` share `storage::open` (service.rs) | ✓ (by source; SOURCES #5) |
| Up to 10,000 testers on TestFlight | B06 | developer.apple.com/testflight ("up to 10,000 external testers") | ✓ |

## Algebra (asserted in `build_beats.py --check`)
- step = ⌊640 × (1 − 0.2)⌋ = 512
- columns = ⌈(4282 − 640)/512⌉ + 1 = ⌈7.11⌉ + 1 = 9; rows = ⌈(2335 − 640)/512⌉ + 1 = ⌈3.31⌉ + 1 = 5; 9 × 5 = 45 = perf_check's count
- t ≈ 45 × 0.076 s = 3.42 s vs 3.350 s measured (2.1% apart; the check fails above 10%)

## Rendered-frame math review
<!-- filled after the renders are looked at -->
