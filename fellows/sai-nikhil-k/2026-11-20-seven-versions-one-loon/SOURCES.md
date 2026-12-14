# SOURCES — Seven Versions, One Loon

## Provenance (what Sai supplied)

- 2026-12-01: the brief (a rundown of Gavia's evolution, first release to latest,
  mostly visual, little math or text, what changed and why), the week (Nov 20),
  the title, and headless capture. Repo: https://github.com/nikhil-kunapareddy/gavia
  (cloned fresh, HEAD `0ec74c7`, 2026-11-24). Its CHANGELOG.md is the "why".
- Everything else on screen is measured here or reused from an earlier weekly with
  its sidecar.

## Releases (the window is the whole history)

| Version | Commit | Date (CHANGELOG) | Mac DMG bytes | What changed (CHANGELOG) |
|---|---|---|---|---|
| 0.1.0 | `152e81d` (no tag) | 2026-09-15 | 87,879,427 (Sai's copy, 09-18-1/data) | First macOS build: React in Tauri + frozen Python backend (YOLO11s via ONNX Runtime) |
| 0.2.0 | `78b383e` (tag v0.2.0) | 2026-09-23 | 47,183,690 | Rust core, no sidecar; Windows + Linux; Settings (theme, storage, model); Help; loon icon; "Loons detected" count; Take a photo removed |
| 0.3.0 | `3b8dbe6` | 2026-09-29 | 48,338,789 | Updater; Settings → Updates switch |
| 0.3.1 | `760e465` | 2026-09-29 | 48,342,473 | Up to 25 images at once, progress bar, Stop |
| 0.4.0 | `808c2a4` | 2026-10-30 | 72,790,923 | Check an audio (looncall 1.0 = BirdNET 2.4 + classifier) |
| 0.5.0 | `5dd8471` | 2026-11-01 | 104,904,978 | Model menu; Vegnet 1.0 (four invasive plants) |
| 0.6.0 | `0ec74c7` | 2026-11-24 | 105,264,839 | New look (Inter bundled, HAI palette), new icon, Tauri 2.12 |

Sizes: `gh api repos/nikhil-kunapareddy/gavia/releases` (evidence/versions.out).

## Authors

| Author | Commits | In the reel |
|---|---|---|
| Sai Nikhil Kunapareddy | 63 | host; the app |
| Swara Joshi | `f7a9928` Windows changes, `663feeb` loon count (both 0.2.0) | named in B03 |
| dependabot[bot] | 3 dependency bumps | not narrated |

## Sources on screen

| What | Source |
|---|---|
| Every headless interface shot | each release's own source, evidence/capture.mjs (+ patch_preview.py for 0.2.0–0.6.0) |
| Boxes on them | 0.1.0's backend; Gavia's Rust Detector at v0.2.0 / v0.6.0 (detect_one.rs) |
| 0.3.1 Updates + batch frames | weekly_updates/2026-10-02-refuse-dont-guess/ui/takes/ (real app, 2 Oct 2026) |
| Audio screens | 2026-10-30-every-three-seconds/images/src/ (real app **0.5.0**, 9 Nov 2026) |
| Vegnet + Model menu | 2026-11-06-same-app-new-plants/images/src/ (real app 0.5.0, 9 Nov 2026) |
| Icons | `icon.png` at each release via `git show` |
| Loon photo | Commons, "Eistaucher (Gavia immer)", Jens Freitag, CC BY-SA 4.0 |

## Honesty log

1. **CHANGELOG 0.2.0 "84 MB to 43 MB"** — measured 87.9 → 47.2 MB (83.8 → 45.0 MiB).
   Same ratio (≈ 0.54); the reel shows the measurement.
2. **Release dates** — CHANGELOG dates used. GitHub published 0.3.0/0.3.1 at
   2026-09-29 03:50 UTC and 0.5.0 at 2026-11-02 01:51 UTC (US evening of Sep 28 / Nov 1;
   tags carry those dates).
3. **The browser preview invents detections.** Not shown anywhere: every preview
   shot was patched to the real Rust Detector output for its release.
4. **0.5.0's preview crashes on Save** (its `save_result` drops `subject`). Preview-only;
   its history shot was taken empty and is not used.
5. **Audio screenshots are from 0.5.0**, captioned as such.
6. **Times fallback** — reproduced by applying each release's own CSP; the computed
   heading font still reports "Fraunces" (CSS can't see a blocked webfont), so the claim
   rests on CHANGELOG 0.6.0 and the rendered frames.
7. **Scratch path in the 0.3.1 Settings frame** (contains the Mac user name) — cropped out.
