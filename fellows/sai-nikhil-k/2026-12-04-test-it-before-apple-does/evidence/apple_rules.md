# Apple's rules, as read on 2026-12-07

Fetched from the live pages on 2026-12-07. Quotes are verbatim unless marked.

## App Review Guidelines — https://developer.apple.com/app-store/review/guidelines/

- **Before You Submit:** "Test your app for crashes and bugs." · "Ensure that all app information and metadata is complete and accurate."
- **2.1(a):** "Make sure your app has been tested on-device for bugs and stability before you submit it" · "We will reject incomplete app bundles and binaries that crash or exhibit obvious technical problems."
- **2.2:** "Demos, betas, and trial versions of your app don't belong on the App Store – use TestFlight instead."
- **2.4.2:** "Apps should not rapidly drain battery, generate excessive heat, or put unnecessary strain on device resources."
- **2.4.5** "Apps distributed via the Mac App Store have some additional requirements to keep in mind:"
  - (i) "They must be appropriately sandboxed, and follow macOS File System Documentation."
  - (ii) "They must be packaged and submitted using technologies provided in Xcode; no third-party installers allowed. They must also be self-contained, single app installation bundles and cannot install code or resources in shared locations."
  - (iv) "They may not download or install standalone apps, kexts, additional code, or resources to add functionality or significantly change the app from what we see during the review process."
  - (vii) "They must use the Mac App Store to distribute updates; other update mechanisms are not allowed."
  - (viii) "Apps should run on the currently shipping OS and may not use deprecated or optionally installed technologies (such as Java)."
- **2.5.1:** "Apps may only use public APIs and must run on the currently shipping OS."
- **2.5.2:** "Apps should be self-contained in their bundles, and may not read or write data outside the designated container area, nor may they download, install, or execute code which introduces or changes features or functionality of the app, including other apps."

Apple sets **no speed number** anywhere in these guidelines. Performance enters only as
crashes / obvious technical problems (2.1) and battery, heat and resource strain (2.4.2).

## TestFlight — https://developer.apple.com/testflight/

- "TestFlight makes it easy for testers to give feedback on your apps, games, and App Clips across Apple platforms before you publish."
- "You can also invite up to 10,000 external testers to join your beta program."
- "Designate up to 100 members of your development team ... as beta testers."

## Tauri v2, "App Store" — https://v2.tauri.app/distribute/app-store/ (last updated Aug 20, 2026)

Short quotes (non-Apple page):
- "Your app must include the App Sandbox capability to be distributed in the App Store."
- "Make sure your app works when running in an App Sandbox context."
- "You must upload your macOS application as a .pkg file to the App Store."
- "You must sign the PKG with a Mac Installer Distribution signing certificate."
- The page says nothing about the updater plugin; leaving it out of a store build is our reading of 2.4.5(vii).

## NOT confirmed — keep off screen

- Whether privacy manifests (required-reason APIs) are required for **macOS** uploads: Apple's
  2024-02-29 news item ("Privacy updates for App Store submissions") names no platform, and the
  documentation pages returned no body text to the fetcher.
- GPL/AGPL and the App Store: the FSF (2010-05-26) says App Store usage rules are "further
  restrictions" the GPL forbids and that "this analysis would apply to all versions of the GNU GPL
  and AGPL." Gavia is AGPL-3.0-only. This is a licensing decision for Sai, not a narrated claim.
