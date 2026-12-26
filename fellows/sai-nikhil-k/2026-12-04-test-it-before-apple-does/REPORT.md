**Project:** Madison
**Project manager:** Komal

# Weekly Report: week of December 4, 2026

**Period covered:** November 28 – December 4, 2026 (both reels finished December 7–8)  
**Backfilled:** added to the Fellows folder on December 18, 2026. Written December 7 and first submitted in [PR #547](https://github.com/nikbearbrown/humanitarians-youtube/pull/547) on December 8, which had not reached main.

## Test It Before Apple Does

**Fellow:** Sai Nikhil Kunapareddy
**App:** [Gavia](https://github.com/nikhil-kunapareddy/gavia) 0.6.0, the free offline loon app ([release v0.6.0](https://github.com/nikhil-kunapareddy/gavia/releases/tag/v0.6.0), 2026-11-24)

| | |
|---|---|
| This week's reel | *Test It Before Apple Does*, 1:42, 4K 16:9 · [DESCRIPTION.md](DESCRIPTION.md) · [beat_sheet.json](beat_sheet.json) |
| Fact check | [FACTCHECK.md](FACTCHECK.md) · [SOURCES.md](SOURCES.md) |
| Evidence | [evidence/](evidence/): the scripts and their raw output |
| Slides | [test-it-before-apple-does-2026-12-04-slides.html](test-it-before-apple-does-2026-12-04-slides.html) |
| Last week | [More Than a DMG](../2026-11-27-more-than-a-dmg/) (how to publish a Mac app) |

---

## Summary

This week I tested Gavia 0.6.0 against two questions before it goes anywhere near the Mac App Store:
is it fast enough, and would App Review let it in? App Review sets no speed target. It rejects apps
that crash, drain the battery or break the Mac rules. So I tested both.

- **Speed:** I timed the detector on 26 real field photos. One pass takes 0.17 s a photo (median). With
  tiling on, the median is 2.8 s. Peak memory is about 580 MB.
- **The tiled time follows from the code.** I predicted one photo's time from the tile count and got
  3.42 s. The measured time was 3.35 s, 2% apart.
- **Store rules:** I checked the real 0.6.0 download against App Review's Mac rules. Three fail and
  three pass.
- **Sandbox:** I turned the App Sandbox on myself, which is free and needs no Apple account. Gavia still
  runs. Pointed at a storage folder outside its container, it crashes at launch.
- **The reel:** a 1:42 explainer of all of this, built in brutalist.art with no paid services.

---

## Work completed

### 1. Speed, measured

MacBook Pro M2 Pro, ONNX Runtime on the CPU (8 threads), the 26-photo `loonnet_v1` validation split,
median of 3 runs per photo, warm-up excluded.
Script: [evidence/perf_check.rs](evidence/perf_check.rs) → [perf_check_0.6.0.out](evidence/perf_check_0.6.0.out)

| Measure | Median | Slowest |
|---|---|---|
| One pass over a photo | 0.17 s | 0.65 s |
| Tiling on | 2.8 s | 5.5 s |
| Peak memory, whole run | about 580 MB | |

The timing covers `Detector::detect`, the call the app makes for each photo. The app's drawing and
saving are not timed. Peak memory is an upper bound, because the run also holds all 26 photo files in
memory (63 MB).

### 2. Where the tiled time goes

Gavia cuts a photo into 640-pixel tiles that overlap by a fifth, so each step is 512 pixels.

- step = ⌊640 × 0.8⌋ = 512
- a 4282 × 2335 photo: ⌈(4282 − 640) / 512⌉ + 1 = 9 columns, ⌈(2335 − 640) / 512⌉ + 1 = 5 rows, 45 tiles
- 45 tiles × 76 ms a tile ≈ 3.42 s predicted. Measured: 3.35 s.

### 3. The Mac App Store rules, checked on the real download

Script: [evidence/appstore_check.sh](evidence/appstore_check.sh) → [appstore_check_0.6.0.out](evidence/appstore_check_0.6.0.out).
Rule text, quoted word for word: [evidence/apple_rules.md](evidence/apple_rules.md)

| Result | Check | Guideline |
|---|---|---|
| Fail | No App Sandbox: the app has no entitlements at all | 2.4.5(i) |
| Fail | Ships as a DMG, not a signed installer package | 2.4.5(ii) |
| Fail | Has its own updater, pointed at GitHub (`tauri-plugin-updater` 2.14.1) | 2.4.5(vii) |
| Pass | The models ship inside the app (`Contents/Resources/models`) | |
| Pass | The store category is set (`public.app-category.utilities`) | |
| Pass | Links no private frameworks (`otool -L`: 0) | 2.5.1 |

### 4. Turning the sandbox on myself

Script: [evidence/sandbox_test.sh](evidence/sandbox_test.sh) → [sandbox_test_0.6.0.out](evidence/sandbox_test_0.6.0.out)

I signed copies of the released app ad hoc with the sandbox entitlement. Each copy had its own app ID,
so the real Gavia's data was never touched.

- **Sandboxed:** Gavia still runs, and its library moves into its own container.
- **Sandboxed, storage pointed outside the container:** it crashes at launch with "Operation not
  permitted". Gavia's settings let a user move the storage folder, and App Review rejects apps that
  crash (2.1).

### 5. The reel

*Test It Before Apple Does*: 9 beats, 1:42, 3840 × 2160, narrated with Kokoro TTS (`am_onyx`, local and
free). It moves from what App Review checks, to the speed numbers, the tile arithmetic, the rules table
and the sandbox test, then a verdict and a Your Turn prompt. Every number in it is read from the
evidence files and asserted by the build script before rendering ([FACTCHECK.md](FACTCHECK.md)).

---

## Next steps

| Item | Why |
|---|---|
| Make the storage-folder setting work inside the sandbox, or hide it in a store build | A store build would crash at launch for anyone who moved their library |
| Add the sandbox entitlement and build a signed `.pkg` | Fixes the first two failing rules |
| Turn off the GitHub updater in the store build | Mac App Store apps must update through the store (2.4.5(vii)) |
| Put the store build on TestFlight | Up to 10,000 outside testers before App Review |

---

## Links

- Gavia: https://github.com/nikhil-kunapareddy/gavia
- Gavia 0.6.0 release: https://github.com/nikhil-kunapareddy/gavia/releases/tag/v0.6.0
- Apple, App Review Guidelines (2.1, 2.4.2, 2.4.5, 2.5.1, 2.5.2): https://developer.apple.com/app-store/review/guidelines/
- Apple, TestFlight: https://developer.apple.com/testflight/
- Tauri, App Store distribution: https://v2.tauri.app/distribute/app-store/
