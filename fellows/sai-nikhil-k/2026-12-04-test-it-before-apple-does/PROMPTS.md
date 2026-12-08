# PROMPTS — Test It Before Apple Does

**No open generation slots.** No image model, no paid API.

## B00 — the on-screen typed ask
> How do I test Gavia for speed, and for the Mac App Store's rules, before I submit it?

## B07 — the handoff the viewer can paste
> Here is `codesign -d --entitlements -` for a Mac app: [paste]. Which Mac App Store rule would it fail first, and how do I test the fix locally?

## Evidence commands
```bash
R=weekly_updates/2026-12-04-test-it-before-apple-does
gh release download v0.6.0 --repo nikhil-kunapareddy/gavia --pattern "Gavia_0.6.0_aarch64.dmg" --dir <dl>
git clone https://github.com/nikhil-kunapareddy/gavia <src> && git -C <src> checkout v0.6.0
cp $R/evidence/perf_check.rs <src>/desktop/src-tauri/examples/
(cd <src>/desktop/src-tauri && cargo build --release --example perf_check &&
 /usr/bin/time -l ./target/release/examples/perf_check --split ~/Documents/loonet/data/annotated/loonnet_v1/val.txt --runs 3) \
  > $R/evidence/perf_check_0.6.0.out 2>&1
bash $R/evidence/appstore_check.sh <dl>/Gavia_0.6.0_aarch64.dmg <src> > $R/evidence/appstore_check_0.6.0.out
ditto <mounted DMG>/Gavia.app <scratch>/Gavia-060.app
bash $R/evidence/sandbox_test.sh <scratch>/Gavia-060.app <scratch>/sbx > $R/evidence/sandbox_test_0.6.0.out
```
