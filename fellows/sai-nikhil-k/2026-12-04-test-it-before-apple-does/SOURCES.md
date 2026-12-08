# SOURCES — Test It Before Apple Does

## Provenance
- Sai's brief and choices, 2026-12-07: "a video that talks about how to test an app for gavia, for
  performance and making sure that it is suitable for apple app store". Picks: Mac App Store, released
  0.6.0, ~1.5 min, title "Test It Before Apple Does".
- Gavia at tag `v0.6.0` (`0ec74c7`, 2026-11-24), cloned fresh into a scratch folder. The local clone's
  `feature/test-files` branch (0.7.0, PR #41, unreleased) was not used.
- Released asset `Gavia_0.6.0_aarch64.dmg`, 105,264,839 B, sha256 `53e164a1…`, the same file last week's reel inspected.
- Test data: `~/Documents/loonet/data/annotated/loonnet_v1/val.txt` (26 photos, local only).

## Apple (fetched 2026-12-07; verbatim quotes in `evidence/apple_rules.md`)
| Claim | Source |
|---|---|
| No speed target; crashes / obvious technical problems rejected | App Review Guidelines, Before You Submit + 2.1(a) |
| Battery drain, excessive heat, unnecessary strain | 2.4.2 |
| Mac: sandboxed (i), packaged with Xcode tech, no third-party installers (ii), updates only via the Mac App Store (vii) | 2.4.5 |
| Public APIs only | 2.5.1 |
| No reading/writing outside the designated container | 2.5.2 |
| TestFlight: up to 10,000 external testers | developer.apple.com/testflight |

## Tauri v2 (MIT), "App Store", updated Aug 20, 2026
| Claim | Source |
|---|---|
| App Sandbox capability required; "make sure your app works when running in an App Sandbox context"; upload a .pkg signed with Mac Installer Distribution | v2.tauri.app/distribute/app-store/ |

## Gavia source (v0.6.0) read for this reel
| What | Where |
|---|---|
| Tiles: 640 px, overlap 0.2, max 64; step = ⌊640 × 0.8⌋; window count = ⌈(W − 640)/step⌉ + 1, last window flush to the edge; tiles grow ×1.5 past 64 | `desktop/src-tauri/src/detection/preprocess.rs` `TileSettings::default`, `plan_tiles`, `window_starts` |
| Default library `~/Library/Gavia`; updater replaces Gavia.app in place on macOS | `src/platform/macos/mod.rs` `default_data_dir`, `can_self_update` |
| Storage: `GAVIA_DATA_DIR`, else the folder chosen in Settings, else the default, all through one `storage::open` | `src/service.rs` `Service::open`; `desktop/src/services/settingsService.ts` `chooseDataDir` |
| Auto-update check at launch, on unless switched off | `desktop/src/App.tsx` L117–126, `src/lib/updates.ts` `readAutoUpdate` |

## Week-scope authors
v0.5.0..v0.6.0: 18 commits by Sai Nikhil Kunapareddy, 3 by dependabot. The reel narrates measurements of the
release, not anyone's week; no collaborator work is described.

## Honesty log
1. **Speed is the detector, not the whole app.** `perf_check.rs` calls `Detector::detect`, the call the app makes
   per photo, from a command-line example; the GUI's rendering and saving are not timed. ONNX Runtime ran on the CPU
   provider, 8 threads (Gavia's `default_thread_count` on a 10-core M2 Pro). The first call (0.228 s) is excluded as warm-up.
2. **Peak memory is an upper bound.** 581,485,696 B `peak memory footprint` from `/usr/bin/time -l` for the whole run,
   which also holds all 26 photo files in memory (63,390,813 B). Spoken "about 580 megabytes" (1 MB = 10⁶ B).
3. **The B03 prediction uses the split's median per-tile time** (0.076 s); that photo's own per-tile time is 3.350/45
   = 0.0744 s. Predicted 3.42 s, measured 3.35 s (2% apart); `build_beats.py --check` asserts < 10%.
4. **"No private frameworks linked"** is the narrow claim: `otool -L` lists only public frameworks, and Tauri's
   `macos-private-api` feature is off. The binary does contain the string `drawsBackground` (a WebKit key wry can set);
   a static check can't say whether App Review would object, so the reel doesn't claim "public APIs only".
5. **The crash was tested with `GAVIA_DATA_DIR`,** not by clicking the Settings button. The narration's "as its settings
   allow" rests on the source: the env var and the Settings folder take the same `storage::open` path in `Service::open`.
6. **Network not claimed.** `sandbox_test.sh` saw 0 TCP connections in 4-second samples for every copy, including the
   unsandboxed one, so it can't show the updater being blocked. The updater point rests on 2.4.5(vii) and the binary.
7. **Kept off screen:** privacy manifests for macOS uploads (no Apple text naming macOS found); GPL/AGPL vs App Store
   terms (FSF, 2010: the analysis "would apply to all versions of the GNU GPL and AGPL"); `ITSAppUsesNonExemptEncryption`
   absent from Info.plist. All three are in PEDAGOGY for Sai.
