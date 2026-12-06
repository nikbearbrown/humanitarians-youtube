# FACTCHECK — More Than a DMG

| Claim | Where | How verified | Result |
|---|---|---|---|
| Gavia ships as a DMG | B00, B04 | release v0.6.0 assets (gh) | ✓ |
| First open: “Gavia” Not Opened … could not verify … malware | B01 | real alert, macOS 27.0.1, this Mac | ✓ (re-signed copy, disclosed) |
| Way past it: System Settings › Open Anyway | B01 | real Settings row | ✓ |
| README says right-click → Open | B01 | README.md:69 | ✓ |
| Right-click no longer works since macOS 15 | B01 | Apple developer news (Sequoia runtime protection); the macOS 27 alert offers only Move to Trash / Done | ✓ |
| Signed only ad hoc, no developer name | B02 | Signature=adhoc, TeamIdentifier=not set | ✓ |
| No hardened runtime | B02, B03 | flags=0x2(adhoc) | ✓ |
| No notarization ticket | B02 | stapler: "does not have a ticket stapled" | ✓ |
| Gatekeeper rejects it; DMG not signed | B02 | spctl rejected ×2; "code object is not signed at all" | ✓ |
| ad hoc 0x2, runtime 0x10000, hardened 0x10002 | B03 | flags_test.out; 0x2 + 0x10000 = 0x10002 asserted in build_beats --check | ✓ |
| Notary service won't accept without hardened runtime | B03 | Apple notarization doc ("Enable the Hardened Runtime capability…") | ✓ |
| $99 a year | B04, B06 | developer.apple.com/programs | ✓ |
| Developer ID + hardened runtime → notary service → ticket → staple | B04 | Apple notarization doc | ✓ |
| Tauri's build can do it | B04 | Tauri sign/macos: set the env vars, rerun the build; `--skip-stapling` exists | ✓ |
| App Store: sandboxed, signed for distribution, signed installer, listing, review | B05 | 2.4.5(i)(ii); Tauri app-store page (Apple Distribution, Mac Installer Distribution, productbuild, App Store Connect) | ✓ |
| Updates must come from the App Store | B05 | 2.4.5(vii) | ✓ |
| Homebrew drops apps failing this check since September | B06 | brew_check.out: makemkv disabled 2026-09-01, fails_gatekeeper_check | ✓ |

## Rendered-frame math review
- **16:9 and 9:16, B03 at 15/50/90%**: rows land on "Ad hoc is" / "The hardened runtime adds" / "so a hardened"; `+`, `=` and
  monospace hex render cleanly (no tofu); legible at 1080p in both aspects.
- **B02**: the first render's 3-line note touched the 4th row; note shortened to one line and B02 re-rendered (both aspects).
- **Both masters:** 3840×2160 and 2160×3840, 102.2 s; GATE V on the clean candidates 0 BLOCKER / 0 MAJOR.
