Gavia ships as a DMG. On a Mac, a DMG alone isn't enough. Here is what Apple wants from a developer, and the two ways to publish a Mac app.

This week's first reel covers how to publish a Mac app like Gavia, the free offline loon app. We checked Gavia's real 0.6.0 download, captured what macOS shows when someone opens it, and walked through what each route needs.

What Mac users see today: the first time they open Gavia, macOS 27 says "“Gavia” Not Opened. Apple could not verify “Gavia” is free of malware that may harm your Mac or compromise your privacy." The only way past it is System Settings › Privacy & Security › Open Anyway. Gavia's README says to right-click and choose Open, but macOS 15 and later no longer allow that.

What the download has (we checked it with codesign, spctl and stapler):
- The app is signed, but only "ad hoc", with no developer team on it.
- No hardened runtime (its signature flags are 0x2; the hardened runtime would make them 0x10002).
- No notarization ticket.
- The DMG itself is not signed. Gatekeeper rejects both the app and the DMG.

Route 1, your own website (what Gavia does now, done properly):
1. Join the Apple Developer Program ($99 a year).
2. Sign the app with a Developer ID Application certificate, with the hardened runtime and a secure timestamp.
3. Send it to Apple's notary service. Apple scans it and returns a ticket.
4. Staple the ticket to the app and DMG, so it opens cleanly even offline.
Tauri can sign and notarize during the build once you give it the certificate and App Store Connect API keys.

Route 2, the Mac App Store:
- The app must be sandboxed and signed with an Apple Distribution certificate, inside a .pkg installer signed with a Mac Installer Distribution certificate, with a provisioning profile.
- You upload it to App Store Connect with a store listing, and App Review checks it.
- Updates must come through the Mac App Store, so Gavia's own updater would have to go. The sandbox also limits which folders the app can use.

Homebrew asks the same now: since September 2026, Homebrew's main cask list disables apps that fail the Gatekeeper check.

Try it yourself: run "spctl -a -vv" and "codesign -dv" on an app you downloaded, and ask an assistant what its developer would need to fix.

Links
Gavia: https://github.com/nikhil-kunapareddy/gavia
Apple: Notarizing macOS software before distribution — https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution
Apple: Developer ID — https://developer.apple.com/developer-id/
Apple: App Review Guidelines 2.4.5 (Mac apps) — https://developer.apple.com/app-store/review/guidelines/
Tauri: macOS Code Signing — https://v2.tauri.app/distribute/sign/macos/
Tauri: App Store — https://v2.tauri.app/distribute/app-store/
Homebrew 5.0.0 — https://brew.sh/2025/11/12/homebrew-5.0.0

Chapters
0:00 A DMG isn't enough
0:09 What Mac users see
0:24 What the download has
0:36 Reading the signature's flags
0:49 Route 1: your own website
1:04 Route 2: the Mac App Store
1:20 Verdict
1:31 Your turn

Production note: the macOS screens are real screenshots from Sai's Mac (macOS 27.0.1). This Mac had already approved Gavia 0.6.0, so the warning was raised by an ad-hoc re-signed copy of that build. The documentation screenshots come from the Tauri v2 docs (MIT). Narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: macOS, Gavia, notarization, Developer ID, code signing, Gatekeeper, Mac App Store, App Sandbox, Tauri, DMG, hardened runtime, Homebrew, desktop app, app distribution, Humanitarians AI, Computational Skepticism

HASHTAGS: #macOS #Tauri #HumanitariansAI
