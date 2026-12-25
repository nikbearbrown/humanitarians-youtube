# PROMPTS — More Than a DMG

**No open generation slots.** No image model, no paid API.

## B00 — the on-screen typed ask
> How do I publish a Mac app like Gavia? What are my options, and what do I send Apple besides the DMG?

## B07 — the handoff the viewer can paste
> Here is `spctl -a -vv` and `codesign -dv` for an app I downloaded: [paste]. Is it notarized? What would its developer need to fix?

## Evidence commands
```bash
R=weekly_updates/2026-11-27-more-than-a-dmg
gh release download v0.6.0 --repo nikhil-kunapareddy/gavia --pattern "Gavia_0.6.0_aarch64.dmg" --dir <dl>
bash $R/evidence/inspect_dmg.sh <dl>/Gavia_0.6.0_aarch64.dmg > $R/evidence/inspect_dmg_0.6.0.out
bash $R/evidence/flags_test.sh > $R/evidence/flags_test.out
bash $R/evidence/brew_check.sh makemkv > $R/evidence/brew_check.out
python3 $R/evidence/collect_images.py <shots dir>
```
