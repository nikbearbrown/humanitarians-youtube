"""Asset ledger: an append-only record of every generated asset and its cost.

One JSON object per line in design/asset-ledger.jsonl, relative to the working
directory (asset_gen.py runs from the project root). `render` turns the ledger
into the sources-and-licenses table that /gdd w4 asks for, plus the total spend.
"""

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

LEDGER_PATH = Path("design") / "asset-ledger.jsonl"

# Fields a `resume` record lacks; taken from the earlier record for the same file.
_CARRY = ("provider", "model", "prompt", "refs", "params")


def append(record: dict, ledger: Path = LEDGER_PATH) -> None:
    """Append one record. Never raises: a ledger failure must not lose a paid asset."""
    record = {"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), **record}
    line = (json.dumps(record, ensure_ascii=False) + "\n").encode()
    try:
        ledger.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(ledger, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
        try:
            os.write(fd, line)  # one write per record keeps parallel calls from interleaving
        finally:
            os.close(fd)
    except OSError as e:
        print(f"WARNING: could not write {ledger}: {e}", file=sys.stderr)


def read(ledger: Path = LEDGER_PATH) -> list[dict]:
    records = []
    for n, raw in enumerate(ledger.read_text().splitlines(), 1):
        if not raw.strip():
            continue
        try:
            records.append(json.loads(raw))
        except json.JSONDecodeError:
            print(f"WARNING: {ledger}:{n} is not valid JSON; skipped", file=sys.stderr)
    return records


def spent(records: list[dict]) -> int:
    """Total recorded spend in cents."""
    return sum(int(r.get("cost_cents") or 0) for r in records)


def _cents(c: int) -> str:
    return f"{c}¢" if c < 100 else f"${c / 100:.2f}"


def _cell(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def render(records: list[dict]) -> str:
    """Markdown sources table (one row per file) followed by the spend summary."""
    assets: dict[str, dict] = {}
    total = spent(records)
    paid_calls = 0

    for r in records:
        cost = int(r.get("cost_cents") or 0)
        if cost:
            paid_calls += 1
        path = r.get("path")
        if not path:
            continue
        key = os.path.normpath(path)
        a = assets.setdefault(key, {"path": path, "cost": 0, "ok": False})
        a["cost"] += cost
        for field in _CARRY:
            if r.get(field) and (r.get("command") != "resume" or not a.get(field)):
                a[field] = r[field]
        if r.get("ok"):
            a["ok"] = True

    rows = []
    missing = 0
    for key, a in assets.items():
        if not a["ok"]:
            continue
        if not Path(key).exists():
            missing += 1
            continue
        model = a.get("model") or "unknown"
        provider = a.get("provider") or "unknown"
        rows.append(
            f"| {_cell(a['path'])} | generated | {_cell(model)} | {_cell(provider)} | UNKNOWN "
            f"| Generated with {_cell(model)} ({_cell(provider)}) | none recorded | {_cents(a['cost'])} |"
        )

    out = [
        "| Asset | Source | Tool or model | Provider | License | Credit line | Hand edits | Cost |",
        "|---|---|---|---|---|---|---|---|",
        *rows,
        "",
        f"Total spend: {_cents(total)} across {paid_calls} paid call{'s' if paid_calls != 1 else ''}",
    ]
    if missing:
        many = missing != 1
        out.append(
            f"{missing} recorded file{'s are' if many else ' is'} no longer on disk and left out of the "
            f"table; {'their' if many else 'its'} cost is in the total."
        )
    return "\n".join(out)
