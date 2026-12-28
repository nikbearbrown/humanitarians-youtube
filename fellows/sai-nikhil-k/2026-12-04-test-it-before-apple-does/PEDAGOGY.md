# PEDAGOGY — Test It Before Apple Does

**Reel** `weekly_updates/2026-12-04-test-it-before-apple-does/` · **slug** `claude-sai-test-it-before-apple-does`
**Subject** How to test a Mac app like Gavia before you submit it: speed, and the Mac App Store's rules · **week of** 2026-12-04 (built 2026-12-07)
**Host** Sai, in his own name · **Voice** Kokoro `am_onyx` · **Length** ~1.5 min (Sai's pick)

## The ONE idea

> App Review sets no speed target; it rejects crashes, battery drain and broken rules.
> So test both halves yourself, for free, before you submit. Time the slow path on real
> photos, read the download against the Mac rules, and turn the sandbox on yourself to
> see what changes. Gavia 0.6.0 is quick (well under a second untiled, a few seconds
> tiled), fails three store rules, and still runs when sandboxed.

Sai's brief (2026-12-07): "a video that talks about how to test an app for gavia, for
performance and making sure that it is suitable for apple app store". His picks: the Mac
App Store, the released 0.6.0, ~1.5 minutes, title "Test It Before Apple Does".

Continuity: last week's reel ("More Than a DMG") named the Mac App Store route and said
"the sandbox limits its folders" without testing it (its honesty log #3). This reel
tests it.

## Act structure

| Beat | Act | Pattern | Why |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | Last week: ship it. This week: test it before Apple does. |
| B01 | WHAT APP REVIEW CHECKS | `ClaudeScienceChipGrid` | No speed target; 2.1, 2.4.2, 2.4.5(i)(vii), 2.5.1, 2.5.2. |
| B02 | SPEED, MEASURED | `ExecutedData` (4 rows) | One pass, tiled median, tiled slowest, peak memory. |
| B03 | WHERE THE TIME GOES | `TypesetMath` (3 rows) | `plan_tiles`: columns, tiles, time ≈ tiles × per-tile cost. |
| B04 | THE RULES, CHECKED | `DivergentFates` | 3 pass / 3 fail on the real DMG. |
| B05 | TURN THE SANDBOX ON YOURSELF | `BinaryBranch` | Same build, sandbox entitlement on: what changes. |
| B06 | VERDICT | `ClaudeVerdictArtifact` | One page + TestFlight. |
| B07 | HANDOFF | `ClaudeComposerAsk` | codesign the entitlements of any Mac app; ask which rule fails first. |
| B08 | OUTRO | `LogoOutro` | `@HumanitariansAI`. |

## ILLUSTRATE LAW check
Claude UI at B00, B07 and the verdict only. Body: `ChipGrid → ExecutedData → TypesetMath → DivergentFates → BinaryBranch`. No repeats.

## 9:16
Every pattern has a `*916` sibling. No plates. Portrait-only edits: listed below if any.

<!-- EVIDENCE:BEGIN -->
## Evidence and honesty

- **Speed** (`evidence/perf_check.rs` → `perf_check_0.6.0.out`; MacBook Pro M2 Pro, 16 GB, macOS 27.0.1, on AC):
  a companion to Gavia's `examples/evaluate.rs` that times `Detector::detect`, the call the app makes per photo,
  on the 26-photo loonnet_v1 val split at tag v0.6.0. CPU provider, 8 threads, median of 3 runs, warm-up excluded.
  One pass: median 0.174 s, max 0.648 s. Tiled: median 2.797 s, p95 4.551 s, max 5.459 s; 848 tiles, 0.076 s a tile.
  Peak memory footprint 581 MB for the whole run (it also holds the 63 MB of photo files), so an upper bound.
- **Store rules** (`appstore_check.sh` → `appstore_check_0.6.0.out`, on the released DMG, read-only): no entitlements
  at all; shipped as an unsigned DMG; `tauri-plugin-updater/2.14.1` + the GitHub `latest.json` endpoint in the binary.
  Passes: models in `Contents/Resources`, `LSApplicationCategoryType` set, no private frameworks linked.
- **Sandbox, turned on by hand** (`sandbox_test.sh` → `sandbox_test_0.6.0.out`): three ad-hoc copies of the released
  app, each with its own bundle id so the real Gavia's data and WebKit storage were never touched (the real
  `~/Library/Gavia` is still dated Sep 23). As shipped: runs. Sandboxed: runs, library in its container. Sandboxed
  with storage outside the container: aborts within 4 s, "Could not create …: Operation not permitted (os error 1)".
  The crash was triggered with `GAVIA_DATA_DIR`; the Settings folder takes the same code path (SOURCES #5).
- **Rules text** (`evidence/apple_rules.md`): App Review Guidelines and TestFlight, fetched 2026-12-07, verbatim.

### For Sai — found while testing, not narrated
1. **A store build would crash for anyone who moved their library.** Sandboxed, a storage folder outside the
   container can't be created or reopened at the next launch without a security-scoped bookmark, and
   `Service::open` turns that error into a failed setup hook, which aborts the app. Fix: bookmark the folder
   `chooseDataDir` returns, or hide the storage setting in a store build. Either way, a setup error should show a
   message instead of aborting.
2. **AGPL-3.0 and the App Store.** The FSF says App Store terms add restrictions the GPL family forbids (2010; "would
   apply to all versions of the GNU GPL and AGPL"). A copyright holder can grant an extra permission; contributors'
   code (e.g. Swara Joshi's commits) complicates that. A decision for you, not the video.
3. `ITSAppUsesNonExemptEncryption` is absent, so App Store Connect asks the export-compliance question on every upload.
4. `NSHumanReadableCopyright` reads "AGPL-3.0-only" (tauri.conf.json `copyright` holds a licence id), and it shows
   in the About box.
5. **Test leftovers on this Mac:** macOS refuses `rm` on the two test containers. Delete
   `~/Library/Containers/ai.humanitarians.gavia.sandboxtest` and `…outsidetest` in Finder when convenient. Four
   crash reports `~/Library/Logs/DiagnosticReports/gavia-2026-12-07-00*.ips` are from these runs, not from your Gavia.
6. Toolkit: `runtime/remotion/node_modules` was still Remotion 4.0.486 / React 18 after the 12-01 merge (which needs
   4.0.535 / React 19), so every render failed until `npm ci --ignore-scripts` reinstalled it from the lockfile.
   4.0.548 is out; upgrading (`./art remotion-upgrade`) is Bear's rule but changes tracked files, so it was not done here.
   The merge also brought GATE T and renamed `qc.sparse` to `qc.sparse_by_design`. To pass them: B02 has no
   note or column headers (both render under the 41 px floor; provenance moved into its title), B03's note
   ends "3.35 seconds", and B01, B02, B06 and B08 declare `sparse_by_design` with reasons.

## Review checklist
- [ ] B05's crash claim reads fairly ("as its settings allow" rests on the source, tested via `GAVIA_DATA_DIR`)
- [ ] Items 1–2 above: decide whether either belongs in a later reel
- [ ] B02 and B03 checked in both aspects (FACTCHECK.md)
<!-- EVIDENCE:END -->

<!-- NARRATION:BEGIN (generated by fill_narration.py) -->

### B00 · ASK — `ClaudeComposerAsk` · 8.1s measured (31 words)

> Last week: how to ship Gavia. This week: how to test it before Apple does.
> This is Sai. Is it fast enough, and would the Mac App Store let it in?

### B01 · WHAT APP REVIEW CHECKS — `ClaudeScienceChipGrid` · 12.1s measured (37 words)

> Start with what App Review checks. Its guidelines set no speed target. They
> reject apps that crash, drain the battery, run hot or use private APIs, and on
> the Mac, apps that aren't sandboxed or update themselves.

### B02 · SPEED, MEASURED — `ExecutedData` · 13.3s measured (40 words)

> So we timed it, on an M two Pro. Gavia checks a photo in zero point one seven
> seconds. With tiling on, the median is two point eight seconds, and the
> slowest, five point five. Peak memory: about 580 megabytes.

### B03 · WHERE THE TIME GOES — `TypesetMath` · 17.0s measured (46 words)

> The tiled time follows from the code. Tiles are 640 pixels, overlapping by a
> fifth, so each step is 512. Our first photo needs 9 columns by 5 rows, 45
> tiles, at 76 milliseconds each: about three point four seconds. It took three
> point three five.

### B04 · THE RULES, CHECKED — `DivergentFates` · 14.0s measured (45 words)

> Then the rules, on the real download. Three fail: no sandbox, a disk image
> instead of a signed installer, and its own updater, pointed at GitHub. Three
> pass: the models ship inside the app, the store category is set, and it links
> no private frameworks.

### B05 · TURN THE SANDBOX ON YOURSELF — `BinaryBranch` · 14.6s measured (49 words)

> You can test the sandbox before Apple does: sign a copy with it switched on,
> and open it. Gavia still runs, and its library moves into its own container.
> But point its storage at a folder outside, as its settings allow, and it
> crashes at launch. Operation not permitted.

### B06 · VERDICT — `ClaudeVerdictArtifact` · 12.9s measured (41 words)

> So test both halves. Speed is yours to judge; Apple rejects crashes and drain.
> The rules, and that crash, you can find today, for free. Then TestFlight puts
> the store build in front of up to ten thousand testers before review.

### B07 · HANDOFF — `ClaudeComposerAsk` · 7.7s measured (26 words)

> Your turn. Print the entitlements of any Mac app with codesign, paste them to
> an assistant, and ask which App Store rule it would fail first.

### B08 · OUTRO — `LogoOutro` · 2.7s measured (6 words)

> Test it before Apple does. Sai.

**Total: 321 words** → 102.7s measured (1:42). Audio remains the master clock.

<!-- NARRATION:END -->

---

VERDICT: __________ — reviewer: ___ date: ___
