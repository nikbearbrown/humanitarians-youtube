# Ledger command re-run on Walker main (1468f11), 2026-12-18

Input: `asset-ledger.jsonl`, the 6-line ledger from the offline end-to-end test of 2026-12-11
(`2026-12-11-walker-asset-ledger/evidence/e2e-gdd/asset-ledger.jsonl`, copied unchanged).

Run: in a scratch directory holding `design/asset-ledger.jsonl` and the four asset paths the test left on disk
(`assets/img/crate.png`, `assets/img/robot.png`, `assets/glb/robot.glb`, `assets/img/bg.png`, empty files; the
test's `bg_draft.png` was deleted, as in the test), with main's own `asset-gen/tools/ledger.py`:

    python3 -I -B -c "import sys; sys.path.insert(0, '<walker>/asset-gen/tools'); import ledger; from pathlib import Path; print(ledger.render(ledger.read(Path('design/asset-ledger.jsonl'))))"

This is exactly what `asset_gen.py ledger` runs (`cmd_ledger`: `print(ledger.render(ledger.read(path)))`, asset_gen.py:562-567).
`asset_gen.py` itself was not started because it imports the provider SDKs at load time; no provider was called and
no money was spent. Output: `ledger_output_main_1468f11.md`, byte-identical to the 2026-12-11 test output.
