# SOURCES — More Than a DMG

## Provenance
- Sai's brief and choices, 2026-12-01 (topic, ~1.5 min, title, live capture allowed).
- Gavia repo, cloned 2026-12-01 (HEAD `0ec74c7`): README.md line 69 (right-click → Open), ROADMAP.md line 91 ("Signed installers"),
  `.github/workflows/desktop.yml` (Tauri updater signing key only; no Apple signing secrets), `desktop/scripts/make-dmg.sh`
  (`codesign --verify` checkpoint; `hdiutil create`, no DMG signing), `tauri.conf.json` (no `bundle.macOS` block).

## Apple (fetched 2026-12-01)
| Claim | Source |
|---|---|
| Notarization needs Developer ID cert, hardened runtime, secure timestamp, no get-task-allow; apps, UDIF disk images, flat pkgs | developer.apple.com — "Notarizing macOS software before distribution" (tutorials/data/...md) |
| "the notary service generates a ticket for you to staple to your software" | same |
| "Notarization of macOS software is not App Review"; App Store builds need not be notarized | same |
| Developer ID lets Gatekeeper verify a trusted developer; Account Holder creates it | developer.apple.com/developer-id/ |
| $99 annual membership | developer.apple.com/programs/ |
| 2.4.5(i) sandboxed; (ii) packaged with Xcode tech, no third-party installers; (vii) updates only via the Mac App Store | developer.apple.com/app-store/review/guidelines/ |
| Sequoia removed the Control-click Gatekeeper override; use System Settings › Privacy & Security › Open Anyway | developer.apple.com/news/?id=saqachfa ("Updates to runtime protection in macOS Sequoia"); MacRumors, 9to5Mac, Aug 2024 |

## Tauri v2 docs (MIT)
| Claim | Source |
|---|---|
| Developer ID Application (outside the store) vs Apple Distribution (store); signingIdentity / APPLE_SIGNING_IDENTITY; APPLE_CERTIFICATE(+_PASSWORD) for CI; notarization via APPLE_API_ISSUER/APPLE_API_KEY/APPLE_API_KEY_PATH or APPLE_ID/APPLE_PASSWORD/APPLE_TEAM_ID; rerun the build | v2.tauri.app/distribute/sign/macos/ (updated May 17, 2026) |
| App Store: App Sandbox entitlement, application-identifier + team-identifier, embedded.provisionprofile, ITSAppUsesNonExemptEncryption, universal build, `productbuild` .pkg signed with Mac Installer Distribution, `xcrun altool --upload-app --type macos` | v2.tauri.app/distribute/app-store/ (updated Aug 20, 2026) |

## Homebrew
| Claim | Source |
|---|---|
| Casks failing Gatekeeper disabled from Sept 2026 | brew.sh/2025/11/12/homebrew-5.0.0; brew.sh/2026/06/11/homebrew-6.0.0; measured: `brew info --cask makemkv` (Homebrew 7.0.9) |

## Honesty log
1. The alert was raised by a re-signed copy (this Mac had approved the original); disclosed on screen and above.
2. The pasted Tauri App Store page also has iOS steps; only macOS steps are described.
3. "The sandbox limits its folders": a sandboxed app reaches files outside its container only through user selection /
   security-scoped access; Gavia's movable storage folder would need that. Stated generally, not as a tested claim.
