# PROMPTS — Checking Was the Hard Part

**No open generation slots.** No image model, no paid API.

## B00 — the on-screen typed ask
> Anthropic rewrote its Messages API in Rust. Claude wrote a first version in a week. Why did the migration take months, and how did they check it?

## B08 — the handoff the viewer can paste
> Write the string "crab 🦀" as JSON in Python and in Rust. Will the bytes match? If not, show me how to make them match.

## Evidence command
```bash
R=weekly_updates/2026-11-27-checking-was-the-hard-part
(cd $R/evidence/emoji_json && cargo build --release)
python3 $R/evidence/emoji_check.py $R/evidence/emoji_json/target/release/emoji_json > $R/evidence/emoji_check.out
```
