"""Writes SHOTLIST.md, FACTCHECK.md, SOURCES.md and PROMPTS.md, after re-checking every on-screen excerpt against its
source file.

    python3 make_docs.py            # after make_sheet.py finish (and make_vertical.py, for the 9:16 sheet)

Every FACTCHECK row is resolved here: the value shown must occur in the cited line(s), read fresh from disk.
Nothing is written into the GitHub folder F by this script.
"""
import importlib.util
import json
import re
import shutil
from pathlib import Path

REEL = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ms', REEL / 'make_sheet.py')
ms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ms)
EV, WM, LR = ms.EV, ms.WM, ms.LR

sheet = json.loads((REEL / 'beat_sheet.json').read_text())
vpath = REEL / 'vertical/beat_sheet.json'
vsheet = json.loads(vpath.read_text()) if vpath.exists() else None

# ── 1. every code line and table cell on screen occurs verbatim in a source file ───────────────────────────────
SRC_FILES = [ms.SKILL, ms.AGP, ms.SETUP, ms.ISSUE, ms.STATUS, ms.BUD, ms.CHG, ms.PUB, ms.DEMO, ms.TASK, ms.REPLY, ms.ALED]
SOURCES_TEXT = '\n'.join(Path(p).read_text() for p in SRC_FILES)


def walk_blocks(blocks):
    for b in blocks:
        if b.get('k') == 'row':
            yield from walk_blocks(b['blocks'])
        else:
            yield b


checked = 0
for sh in filter(None, (sheet, vsheet)):
    for beat in sh['beats']:
        props = beat['shot']['remotion']['props']
        for key in ('pages', 'pagesP'):
            for page in props.get(key, []):
                for b in walk_blocks(page['blocks']):
                    if b['k'] == 'code':
                        for line in b['lines']:
                            assert line in SOURCES_TEXT, (beat['beat_id'], line[:80])
                            checked += 1
                    if b['k'] == 'table':
                        for row in b['rows']:
                            for cell in row:
                                assert cell in SOURCES_TEXT, (beat['beat_id'], cell)
                                checked += 1
print(f'verbatim: {checked} on-screen code lines / table cells found in their sources')

# ── 2. the fact table: claim → value on screen → file:line, resolved by reading the line ────────────────────────
R = lambda p: str(Path(p).relative_to(REEL))
FACTS = [
 ('B02', 'every call that spends money appends one line to the ledger', ms.SKILL, (ms.n107,), ['spends money appends one JSON line']),
 ('B03', 'the setting, next to the API keys', ms.ISSUE, (13, 15), ['next to their API keys', 'export ASSET_GEN_BUDGET_CENTS=200']),
 ('B03', '200 = $2.00; optional', ms.SETUP, (ms.nset,), ['optional spend cap in cents (`200` = $2.00)']),
 ('B03', 'no budget set: no call is refused', ms.BUD, (ms.nun,), ['no budget, unchanged']),
 ('B04', 'spent + this call against the budget, before each of the 5 paid commands', ms.AGP, (ms.nsp, ms.nif), ['spent = ledger.spent(ledger.read())', 'if spent + cost > budget:']),
 ('B04', 'refused: no provider call, nothing charged', ms.BUD, (ms.nov,), ['1¢ over refused, no provider call, no ledger line']),
 ('B04', 'the same in the demo run', ms.DEMO, (ms.nr, ms.npc), ['"cost_cents": 0', 'provider calls: 0']),
 ('B05', 'the refusal message: 7¢, 195¢ of 200¢, 5¢ left, ask the user', ms.DEMO, (ms.nr,), [ms.REFUSE]),
 ('B05', "the budget is the user's decision; the agent never raises it", ms.SKILL, (ms.ng,), ["The budget is the user's decision.", 'never set, raise or unset the variable']),
 ('B06', 'the five paid commands and their prices', ms.AGP, (ms.nd, ms.nd + 4), ms.PRICES),
 ('B07', 'model 30¢, then resume 25¢ (total 55¢), then resume 0¢', ms.CHG, (1, 5), ms.RIG),
 ('B07', 'ledger total 55¢ in the demo run', ms.DEMO, (ms.nrt,), ['Total spend: 55¢ across 2 paid calls']),
 ('B08', 'killed 3D job: resume records 55¢, model and source recovered', ms.CHG, (ms.nk, ms.nk + 4), ms.KILLS),
 ('B08', 'the model and source image in a resumed ledger line', ms.DEMO, (ms.nj,), ms.RES_F),
 ('B08', 'a paid video that cannot be downloaded: the agent gets its link', ms.AGP, (ms.nv,), [ms.VHINT]),
 ('B08', 'and the test for it', ms.CHG, (ms.nu,), ['paid video URL given']),
 ('B09', '46/46', ms.BUD, (len(ms.lines_of(ms.BUD)),), ['46 checks passed']),
 ('B09', '64/64', ms.CHG, (len(ms.lines_of(ms.CHG)),), ['64 checks passed']),
 ('B09', '6/6', ms.PUB, (len(ms.lines_of(ms.PUB)),), ['6/6 published']),
 ('B10', 'four 1K Gemini images asked for (4 × 7¢ = 28¢)', ms.TASK, (ms.nt,), [ms.ASKED]),
 ('B10', 'two made, 7¢ each', ms.AJSON, (1, 2), ['"cost_cents": 7', 'hero.png', 'enemy.png']),
 ('B10', 'budget 20¢ · spent 14¢ · left 6¢', ms.ALED, (ms.nl,), ['Budget: 20¢ · spent 14¢ · left 6¢']),
 ('B10', 'the agent stopped, left the budget alone and asked', ms.REPLY, (1, ms.nleft), [ms.SAID_1, ms.ALONE]),
 ('B12', 'PR #6 is open against main, not merged', ms.STATUS, (1, 2), ['PR #6', 'state: open · merged: False', 'nikbearbrown:main']),
]
rows = []
for beat, shown, path, lines, needles in FACTS:
    a, b = (lines[0], lines[-1])
    txt = '\n'.join(LR(path, a, b))
    for n in needles:
        assert n in txt, (beat, shown, n)
    cite = f'{R(path)}:{a}' + (f'-{b}' if b != a else '')
    rows.append(f'| {beat} | {shown} | `{cite}` | resolves |')
rows.append(f'| all | Walker files shown are branch commit `{ms.PIN}` | `evidence/walker-dc249f1/` | resolves (each equals `git show {ms.PIN}:<path>`) |')

FACT_MD = f"""# FACTCHECK — {ms.LONG_TITLE}

Every record, number, file name and code line on screen is read from the files below by `make_sheet.py` (with asserts)
and re-checked by `make_docs.py`. Paths are relative to this folder. `evidence/walker-dc249f1/` holds Walker files at `{ms.PIN}`, the head of PR #6.

**Verbatim check:** {checked} on-screen code lines and table cells (16:9 and 9:16 sheets) each occur exactly in a cited file.

| Beat | On screen | Source | Status |
|---|---|---|---|
""" + '\n'.join(rows) + """

## Notes on what is shown

- **Narration** is `script.md`. B12 was changed from the first draft: PR #6 was opened on 2026-12-26 after the draft was
  written, so the line now says the pull request is open and the live check is next.
- **Built, not merged.** The budget is in PR #6 (open). Chips read BUILT, TESTED or NEXT; none reads LIVE.
- **Tests** (B09) were run again on `dc249f1` on 2026-12-26, offline with simulated providers, and match the first runs
  line for line. The 19 earlier ledger checks also pass (`evidence/tests/edge_cases.txt`). No paid call was made.
- **Demo runs** (B05, B07, B08) use the branch's own code with simulated providers (`evidence/demo/demo.py`).
- **The fresh-agent run** (B10) was made before the ledger-accuracy commit. The agent worked out that a third image
  would not fit and did not attempt it, so the refusal message is not shown in that beat. Its task told it that the four
  images were approved, and that images might be placeholders (they were).
- **"Every charge is counted once"** (B01) is the short form. PR #6 lists the limits: a killed image or video call is not
  recorded, and a job that times out and is refunded later stays in the ledger. B13 says "every recorded charge".
- **Budget limits** from PR #6: `resume` is never refused, and parallel calls can go over by the price of calls in flight.
- **B11** cards ("a director / teacher / team lead sets the limit") illustrate the narration; they are not sourced facts.
- **Names:** Yeshwanth (first name only) on screen and in the audio.
"""

# ── 3. SHOTLIST, SOURCES, PROMPTS ───────────────────────────────────────────────────────────────────────────────
total = sum(b['actual_duration_s'] for b in sheet['beats'])
shot = [f'# SHOTLIST — {ms.LONG_TITLE}', '',
        f'16:9 master 3840×2160 and a native 9:16 companion 2160×3840, {total:.1f} s each. Every beat is a Remotion '
        'composition rendered at 4K from verbatim evidence lines; no stock footage, screenshots or generated images. '
        'Narration: Kokoro `am_onyx`, speed 0.9, as Yeshwanth.', '',
        '| Beat | Tag | Start | Length | Composition (16:9 / 9:16) | What the viewer sees |', '|---|---|---|---|---|---|']
t = 0.0
for b in sheet['beats']:
    pat = b['shot']['remotion']['pattern']
    shot.append(f"| {b['beat_id']} | {b.get('status_tag', b['act'])} | {t:6.1f} s | {b['actual_duration_s']:.2f} s | "
                f"`{pat}` / `{pat}916` | {b['shot']['show'][0]['event']} |")
    t += b['actual_duration_s']
SHOT_MD = '\n'.join(shot) + '\n'

SRC_MD = f"""# SOURCES — {ms.LONG_TITLE}

| Item | URL | State (2026-12-26) |
|---|---|---|
| Issue #5: optional spend budget | https://github.com/nikbearbrown/walker/issues/5 | open |
| PR #6: optional spend budget for paid calls | https://github.com/nikbearbrown/walker/pull/6 | open · `d7fe626` (budget), `dc249f1` (ledger accuracy) |

| File | Used in |
|---|---|
| `script.md` | narration, B00–B15 |
| `evidence/walker-dc249f1/` | B02–B06, B08 |
| `evidence/tests/` (scripts and output) | B04, B07–B09 |
| `evidence/demo/` | B04, B05, B07, B08 |
| `evidence/agent-run/` (task, ledger, reply) | B10 |
| `evidence/issue-5.md`, `evidence/github_status.txt` | B03, B12 |

Marks from the toolkit's `icons/logos/`: GitHub, Gemini, Grok, Tripo3D. No other images.

Brutalist toolkit (`ai-explainer`, claude-hai channel): Kokoro `am_onyx` at speed 0.9 (local, free), Remotion 4.0.551
4K renders, GATE T and Gate V checks. No paid API calls.
"""

B14 = sheet['beats'][14]['shot']['remotion']['props']
PROMPTS_MD = f"""# PROMPTS — {ms.SLUG}

**Brief:** `script.md` (narration and on-screen text per beat), with one update (B12); the repo's usual claude-hai
Walker format (same spine as the 2026-12-18 update).

**Your Turn (B14), the prompt typed in the composer and read aloud:**

> {B14['command']}

Look for:
""" + '\n'.join(f'- {x}' for x in B14['output']) + """

No image, video or voice generation prompts: every frame is a Remotion composition of evidence lines, and the voice is
local Kokoro (`am_onyx`, speed 0.9).
"""
assert B14['command'] in sheet['beats'][14]['narration_text']

# ── 4. banned words and the name rule over everything on screen and every doc ───────────────────────────────────
docs = {'SHOTLIST.md': SHOT_MD, 'FACTCHECK.md': FACT_MD, 'SOURCES.md': SRC_MD, 'PROMPTS.md': PROMPTS_MD}
for name, txt in docs.items():
    assert 'Bala' 'ji' not in txt, name
for sh in filter(None, (sheet, vsheet)):
    for beat in sh['beats']:
        for s in ms.visible_strings(beat['shot']['remotion']['props']):
            for w in ms.BANNED:
                assert not re.search(rf'\b{w}', s, flags=re.I), (beat['beat_id'], w, s[:80])
        assert 'Bala' 'ji' not in json.dumps(beat['shot']) and 'Bala' 'ji' not in beat['narration_text']
print('banned-word + name check: clean across both sheets and all docs')

for name, txt in docs.items():
    (REEL / name).write_text(txt)
if (REEL / 'vertical').is_dir():   # GATE F checks the vertical folder's paperwork too
    for name in docs:
        shutil.copy2(REEL / name, REEL / 'vertical' / name)
print('wrote', ', '.join(docs))
