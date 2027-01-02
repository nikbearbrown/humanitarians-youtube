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
SRC_FILES = [ms.README, ms.RUNTIME, ms.S4, ms.ISSUE, ms.STATUS, ms.COUNT, ms.BUILT, ms.DELTA, ms.YARD]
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
                        assert b.get('example'), beat['beat_id']   # an invented layout, labelled as an example on screen
                    if b['k'] == 'table' and not b.get('example'):
                        for row in b['rows']:
                            for cell in row:
                                assert cell in SOURCES_TEXT, (beat['beat_id'], cell)
                                checked += 1
print(f'verbatim: {checked} on-screen code lines / table cells found in their sources')

# ── 2. the fact table: claim → value on screen → file:line, resolved by reading the line ────────────────────────
R = lambda p: str(Path(p).relative_to(REEL))
FACTS = [
 ('B02', "Walker's six-step loop", ms.README, (ms.nl,), [' → '.join(ms.STEPS)]),
 ('B02', 'judge progress from the running game', ms.RUNTIME, (ms.nj,), [ms.JUDGE]),
 ('B02', 'the playtest is done by a person today', ms.README, (27, 28), ['Playtest, record what did and did not work']),
 ('B03', '56 checks passed; a person pressed a key; nothing happened; no check had pressed a key', ms.BUILT, (ms.n56,), ['Fifty-six automatic checks', ms.CHECKS_Q, ms.NEVER_Q]),
 ('B04', 'Delta: the pause menu ignores mouse clicks; the keyboard works', ms.DELTA, (ms.nd,), [ms.DELTA_Q, 'work only with the arrow keys and Enter']),
 ('B04', 'Night Yard: after Options, the pause key stops pausing and the game keeps running', ms.YARD, (ms.ny,), [ms.YARD_Q, 'the game keeps running behind it']),
 ('B05', '7 games, 6,197 lines, 11 shared functions', ms.COUNT, (ms.ng, ms.ng + 2), ['7 scripted players, 6,197 lines', '11 shared functions', ms.SHARED]),
 ('B06', 'the proposed command', ms.ISSUE, (ms.nc,), [ms.CMD]),
 ('B06', 'any Godot game, no setup', ms.ISSUE, (1, 20), ['One command that works on any Godot game, with no setup.']),
 ('B07', 'edge cases get a T-xx ID in Walker today', ms.S4, (ms.ns,), [ms.S4L]),
 ('B07', 'the T-04 script', ms.ISSUE, (ms.nt, ms.nt + 3), ms.T04),
 ('B08', 'columns: ID, result, what happened, screenshot; "not run" is never "passed"', ms.ISSUE, (ms.nr,), ['ID, result, what happened, screenshot', ms.NOTRUN]),
 ('B08', 'the report says it was a scripted run', ms.ISSUE, (ms.nsr,), [ms.SRL]),
 ('B09', 'real input only', ms.ISSUE, (ms.ni,), [ms.INPUTL]),
 ('B09', 'runs on a copy', ms.ISSUE, (ms.ncp,), [ms.COPYL]),
 ('B09', 'no new dependencies, no paid calls', ms.ISSUE, (ms.nn,), ['no new dependencies and no paid calls']),
 ('B10', 'same sweep on seven games, target 6 of 7', ms.ISSUE, (ms.ntg,), ['on all seven games', ms.TGT]),
 ('B10', 'misses and false alarms are published', ms.ISSUE, (ms.nfa,), [ms.FAL]),
 ('B12', 'Issue #7 is open', ms.STATUS, (1, 2), [ms.ISSUE_T, 'state: open']),
]
rows = []
for beat, shown, path, lines, needles in FACTS:
    a, b = (lines[0], lines[-1])
    txt = '\n'.join(LR(path, a, b))
    for n in needles:
        assert n in txt, (beat, shown, n)
    cite = f'{R(path)}:{a}' + (f'-{b}' if b != a else '')
    rows.append(f'| {beat} | {shown} | `{cite}` | resolves |')
rows.append(f'| all | Walker files shown are `main` commit `{ms.PIN}` | `evidence/walker-8318d70/` | resolves (each equals `git show {ms.PIN}:<path>`) |')

FACT_MD = f"""# FACTCHECK — {ms.LONG_TITLE}

Every record, number, file name and code line on screen is read from the files below by `make_sheet.py` (with asserts)
and re-checked by `make_docs.py`. Paths are relative to this folder. `evidence/walker-8318d70/` holds Walker files at `{ms.PIN}` (`main` on 2027-01-02). `evidence/games/` holds my game records from `nikbearbrown/humanitarians-youtube`, at the commit in `evidence/FELLOWS_COMMIT.txt`.

**Verbatim check:** {checked} on-screen code lines and table cells (16:9 and 9:16 sheets) each occur exactly in a cited file. The B08 example table is the one exception (see below).

| Beat | On screen | Source | Status |
|---|---|---|---|
""" + '\n'.join(rows) + """

## Notes on what is shown

- **Narration** is `script.md`, word for word as given.
- **A proposal.** The playtester is not built. Chips read OBSERVED, PROPOSED, CONTEXT or NEXT; the proposed beats also say
  "not built yet" or "not run yet" in the source line.
- **The B08 report is an example.** Its rows are made up to show the layout, and the screen says "example layout, not real
  results" ("Example, not real results" in 9:16).
- **56 checks** (B03) is the number that passed when the keyboard was found not to respond. Nine keyboard checks were added
  later, so the Tower Defense record says 65. The keyboard has since been fixed, and the screen says so.
- **6,197 lines** (B05) counts each game's `capture_driver.gd`, the script that ran. Helper files that were merged into it
  are not counted twice. The 11 functions are those present in all seven, leaving out names that start with `_`
  (`evidence/count_drivers.py`).
- **"Seven things it should find"** (B10) are the seven rows in Issue #7. Six are still in the games; for Tower Defense the
  key bindings will be removed on a copy. They are known in advance, so finding them does not show that the sweep finds everything.
- **"Any Godot game"** (B06) is the aim. Issue #7 lists the limits: menus not built from Godot's button controls need a
  short script, and the sweep only reaches screens it can get to without skill.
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

| Item | URL | State (2027-01-02) |
|---|---|---|
| Issue #7: playtest | https://github.com/nikbearbrown/walker/issues/7 | open |
| My game records | https://github.com/nikbearbrown/humanitarians-youtube/tree/main/fellows/yeshwanth-b | on `main` |

| File | Used in |
|---|---|
| `script.md` | narration, B00–B15 |
| `evidence/walker-8318d70/` | B02, B07 |
| `evidence/games/` | B03, B04, B05 |
| `evidence/count_drivers.py`, `evidence/driver_count.txt` | B05 |
| `evidence/issue-7.md`, `evidence/github_status.txt` | B06–B10, B12 |

Marks from the toolkit's `icons/logos/`: GitHub. No other images.

Brutalist toolkit (`ai-explainer`, claude-hai channel): Kokoro `am_onyx` at speed 0.9 (local, free), Remotion 4.0.553
4K renders, GATE T and Gate V checks. No paid API calls.
"""

B14 = sheet['beats'][14]['shot']['remotion']['props']
PROMPTS_MD = f"""# PROMPTS — {ms.SLUG}

**Brief:** the proposal and `script.md` (narration and on-screen text per beat); the repo's usual claude-hai Walker format
(same spine as the spend-budget film).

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
    assert 'Balaji' not in txt, name
for sh in filter(None, (sheet, vsheet)):
    for beat in sh['beats']:
        for s in ms.visible_strings(beat['shot']['remotion']['props']):
            for w in ms.BANNED:
                assert not re.search(rf'\b{w}', s, flags=re.I), (beat['beat_id'], w, s[:80])
        assert 'Balaji' not in json.dumps(beat['shot']) and 'Balaji' not in beat['narration_text']
print('banned-word + name check: clean across both sheets and all docs')

for name, txt in docs.items():
    (REEL / name).write_text(txt)
if (REEL / 'vertical').is_dir():   # GATE F checks the vertical folder's paperwork too
    for name in docs:
        shutil.copy2(REEL / name, REEL / 'vertical' / name)
print('wrote', ', '.join(docs))
