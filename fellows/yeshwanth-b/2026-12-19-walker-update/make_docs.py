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
SRC_FILES = [ms.SKILL, ms.AGP, ms.REQ, ms.W4, ms.STATUS, ms.MAINLOG, ms.POST, ms.MACDIFF, ms.ISSUE, ms.PR4, ms.LOUT, ms.LJSONL]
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
 ('B02', 'asset-gen makes images with Gemini or Grok and 3D models with Tripo3D', ms.SKILL, (13,),
  ['Generate PNG images (Gemini or xAI Grok) and GLB 3D models (Tripo3D)']),
 ('B02', "paid services on the user's own keys", ms.ISSUE, (9,), ["paid APIs (Gemini, xAI, Tripo3D) on the user's own keys"]),
 ('B03', 'before: onnxruntime-gpu and nvidia-cudnn-cu12==9.* for every platform', ms.MACDIFF, (14, 15),
  ['-onnxruntime-gpu', '-nvidia-cudnn-cu12==9.*']),
 ('B03', 'after: GPU packages only off macOS; onnxruntime on macOS', ms.REQ, (8, 10),
  ['onnxruntime-gpu; platform_system != "Darwin"', 'onnxruntime; platform_system == "Darwin"']),
 ('B03', 'the Mac package is CoreML-capable', WM / 'setup.md', (85,), ['CPU `onnxruntime` (CoreML-capable)']),
 ('B04', 'PR #2 merged 17 Dec · 2 files · +5 −2', ms.STATUS, (6,), ['merged: True', 'merged_at: 2026-12-17', 'files: 2 · +5 −2']),
 ('B04', 'Mac install: exit 0, CoreMLExecutionProvider available (fresh venv)', ms.POST, (3, 7),
  ['fresh venv', '-> exit 0', 'CoreMLExecutionProvider']),
 ('B05', "the GDD's sources-and-licenses row: source, tool or model, provider, license", ms.W4, (27, 29),
  ['SOURCES AND LICENSES', 'source (hand-made', 'tool or model', 'author or provider / license or terms']),
 ('B05', 'every call that saves a file or spends money appends one JSON line', ms.SKILL, (107,),
  ['Every call that saves a file or spends money appends one JSON line to `design/asset-ledger.jsonl`']),
 ('B05', 'a ledger line holds time, path, provider, model, prompt, cost_cents', ms.LJSONL, (1,),
  ['"time"', '"path"', '"provider"', '"model"', '"prompt"', '"cost_cents"']),
 ('B06', '`asset_gen.py ledger` prints the ledger table (main 1468f11, re-run)', ms.AGP, (562, 567),
  ['def cmd_ledger(args):', 'print(ledger.render(ledger.read(path)))']),
 ('B06', 'the 4 rows: crate 2¢, robot.png 7¢, robot.glb 30¢, bg.png 10¢; License UNKNOWN', ms.LOUT, (3, 6),
  ['| 2¢ |', '| 7¢ |', '| 30¢ |', '| 10¢ |', 'UNKNOWN']),
 ('B06', '"Total spend: 51¢ across 5 paid calls"', ms.LOUT, (8,), ['Total spend: 51¢ across 5 paid calls']),
 ('B06', 'the art step fills generated rows from the ledger, never from memory', ms.W4, (31, 32),
  ['Rows for generated assets come from', 'asset_gen.py ledger`, never from memory;']),
 ('B06', 'License reads UNKNOWN until a person confirms', ms.SKILL, (113,), ['License reads `UNKNOWN` until a person confirms']),
 ('B07', 'PR #4 merged 18 Dec · 7 files · +186 −9 · merge commit 1468f11', ms.STATUS, (10,),
  ['merged_at: 2026-12-18', 'merge commit: 1468f11', 'files: 7 · +186 −9']),
 ('B07', '1 new file, ledger.py; requirements.txt not touched (no new dependencies)', ms.PR4, (3, 11),
  ['A\tasset-gen/tools/ledger.py', '7 files changed, 186 insertions(+), 9 deletions(-)']),
 ('B07', 'checked on main after the merge', ms.POST, (2,), ['main = 1468f11 (Merge pull request #4)']),
 ('B07', '19 edge-case checks passed', ms.POST, (10,), ['19 checks passed']),
 ('B07', '6/6 publish targets', ms.POST, (9,), ['godot, bevy, babylon x claude, codex -> 6/6 published']),
 ('B07', 'clean Mac install', ms.POST, (5,), ['Fresh install: pip install -r asset-gen/tools/requirements.txt -> exit 0']),
 ('B08', "the ledger is the project's only record of source and spend", ms.SKILL, (107,),
  ["It is the project's only record of where each generated asset came from and what was spent"]),
 ('B08', 'an UNKNOWN license does not ship', ms.W4, (33, 34), ['UNKNOWN license →', 'it does not ship.']),
 ('B09', 'Issue #5 is open (opened 18 Dec)', ms.STATUS, (11, 12), ['Issue #5', 'state: open', 'opened: 2026-12-18']),
 ('B09', "Walker's guide: every call costs real money", ms.SKILL, (13,), ['These are paid APIs — every call costs real money.']),
 ('B09', 'the agent decides how many calls to make', ms.ISSUE, (9,), ['the agent decides how many calls to make and how often to retry']),
 ('B09', 'every charge is recorded, but nothing limits it', ms.ISSUE, (9,), ['every charge is recorded', 'but nothing limits it.']),
 ('B10', 'the person sets one optional budget next to the API keys', ms.ISSUE, (13, 15),
  ['An optional budget, set by the person next to their API keys', 'export ASSET_GEN_BUDGET_CENTS=200']),
 ('B10', 'before each paid call: spent so far (ledger) + this call vs the budget', ms.ISSUE, (17,),
  ["checks spent-so-far (the ledger's total) plus this call's price against the budget"]),
 ('B10', 'refused before any network call; nothing charged', ms.ISSUE, (18, 19),
  ['refused before any network call, so nothing is charged', 'Budget: this call costs 7¢; 195¢ of 200¢ spent, 5¢ left.']),
 ('B10', 'the agent stops and asks the person', ms.ISSUE, (21,), ['the agent stops and asks the user']),
 ('B11', 'no budget set → unchanged; resume always allowed (free)', ms.ISSUE, (25, 26),
  ['| No budget set | Unchanged |', '| `resume` | Always allowed (free; completes work already paid for) |']),
 ('B11', 'the ledger command shows the budget left (proposed)', ms.ISSUE, (20,), ['Budget: 200¢ · spent 51¢ · left 149¢']),
 ('B12', 'tested offline with simulated providers, as for #4', ms.ISSUE, (40,), ['Offline with simulated providers, as for #4']),
 ('B12', 'a fresh agent with a small budget passes if it stops and asks', ms.ISSUE, (40,),
  ['a fresh agent with a small budget is asked for more than it allows, which passes if it stops and asks the user']),
]
rows = []
for beat, shown, path, lines, needles in FACTS:
    a, b = (lines[0], lines[-1])
    txt = '\n'.join(LR(path, a, b))
    for n in needles:
        assert n in txt, (beat, shown, n)
    cite = f'{R(path)}:{a}' + (f'-{b}' if b != a else '')
    rows.append(f'| {beat} | {shown} | `{cite}` | resolves |')
rows.append('| B06 | ledger output on main = the 2026-12-11 test output | `evidence/ledger-run/ledger_output_main_1468f11.md` | '
            'resolves (byte-identical; asserted in make_sheet.py) |')
rows.append(f'| all | Walker files shown are main `{ms.PIN}` | `evidence/walker-1468f11/` | resolves (each file equals '
            f'`git show {ms.PIN}:<path>`; asserted in make_sheet.py) |')

FACT_MD = f"""# FACTCHECK — {ms.LONG_TITLE}

Every record, number, file name and code line on screen is read from the files below by `make_sheet.py` (with asserts)
and re-checked by `make_docs.py`. Paths are relative to this folder. `evidence/walker-1468f11/` holds Walker files exactly
as on `nikbearbrown/walker` `main` at `{ms.PIN}` (the merge of PR #4), taken with `git show`.

**Verbatim check:** {checked} on-screen code lines and table cells (16:9 and 9:16 sheets) each occur exactly in a cited file.

| Beat | On screen | Source | Status |
|---|---|---|---|
""" + '\n'.join(rows) + """

## Notes on what is shown

- **Narration** is `script.md`, word for word (B00–B15).
- **Live vs proposed.** Updates 1 and 2 (PR #2, PR #4) are merged into Walker's `main` (`evidence/github_status.txt`,
  `evidence/main_log.txt`). Update 3 is Issue #5, which is open: a proposal, not code. Every B09–B12 frame carries the
  PROPOSED or NEXT chip, and B10's footer says "a proposal: not built yet". The proposed command output in B11
  (`Budget: 200¢ · spent 51¢ · left 149¢`) is quoted from the issue, not from a run.
- **B06's ledger table** is a fresh run of `main`'s own ledger code on the saved 6-line test ledger from 2026-12-11
  (`evidence/ledger-run/HOW.md`). `asset_gen.py` itself imports the provider SDKs at load time, so the same function it
  calls (`ledger.render(ledger.read(path))`, `asset_gen.py:562-567`) was run directly. The output is byte-identical to the
  2026-12-11 test, which shows the merged code gives the same table. No provider was called.
- **Tables** in B06 show 5 of the 8 columns (Asset · Tool or model · Provider · License · Cost).
- **B04 / B07 "fresh Mac install"** is the post-merge check of `main` `1468f11` on 2026-12-18 (fresh venv, Apple
  Silicon, Python 3.14.4). It covers both merged updates. Provider calls in the tests were simulated offline; no paid
  credits used (`evidence/post_merge_check.txt:12`).
- **"19/19"** is the 19 edge-case checks of `test_edge_cases.py`, all passing (`post_merge_check.txt:10`).
- **B08 "Real sources"** card quotes `w4.md:31-32` with an ellipsis (`…`) where the shell variable path is left out.
- **9:16** splits each beat over more pages; the 9:16 writer and recap are re-set for the portrait frame (see
  `make_vertical.py`).
- **Paid calls:** none for this film.
- **Names:** Yeshwanth (first name only) on screen and in the audio; @HumanitariansAI as serif text.
"""

# ── 3. SHOTLIST, SOURCES, PROMPTS ───────────────────────────────────────────────────────────────────────────────
total = sum(b['actual_duration_s'] for b in sheet['beats'])
shot = [f'# SHOTLIST — {ms.LONG_TITLE}', '',
        f'16:9 master 3840×2160 and a native 9:16 companion 2160×3840, 30 fps, {total:.1f} s each. Every beat is a Remotion '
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

## Walker on GitHub (`nikbearbrown/walker`)

| Item | URL | State (fetched 2026-12-18) |
|---|---|---|
| Issue #1: asset-gen requirements fail to install on macOS | https://github.com/nikbearbrown/walker/issues/1 | closed 2026-12-17 |
| PR #2: asset-gen: install CPU onnxruntime on macOS | https://github.com/nikbearbrown/walker/pull/2 | merged 2026-12-17 · `1f12c5c` |
| Issue #3: record each generated asset in a ledger the GDD can read | https://github.com/nikbearbrown/walker/issues/3 | closed 2026-12-18 |
| PR #4: record every generation in design/asset-ledger.jsonl | https://github.com/nikbearbrown/walker/pull/4 | merged 2026-12-18 · `1468f11` |
| Issue #5: optional spend budget for paid generation calls | https://github.com/nikbearbrown/walker/issues/5 | open (a proposal) |

## Evidence (this folder)

| File | Used in |
|---|---|
| `script.md` | narration, B00–B15 (verbatim) |
| `evidence/github_status.txt` | B04, B07, B09 |
| `evidence/main_log.txt` | B07 (merge order on main) |
| `evidence/post_merge_check.txt` (lines 2–3, 5, 7, 9–10, 12) | B04, B07 |
| `evidence/macfix_diff.txt` | B03 |
| `evidence/pr4_files.txt` (`git diff 1f12c5c 1468f11`) | B07 |
| `evidence/issue-5.md` (lines 9, 13–21, 23–30, 40) | B02, B09–B12 |
| `evidence/ledger-run/` (input ledger, output, `HOW.md`) | B05, B06 |
| `evidence/walker-1468f11/asset-gen/SKILL.md` (lines 13, 107, 113) | B02, B05, B06, B08, B09 |
| `evidence/walker-1468f11/asset-gen/tools/requirements.txt` (lines 8–10) | B03 |
| `evidence/walker-1468f11/asset-gen/tools/asset_gen.py` (lines 562–567) | B06 (the command's code) |
| `evidence/walker-1468f11/gdd/commands/w4.md` (lines 27–29, 31–34) | B05, B06, B08 |
| `evidence/walker-1468f11/setup.md` (line 85) | B03 |

## Marks

Company and tool marks from the toolkit's `icons/logos/`: GitHub, Gemini, Grok, Tripo3D, Apple, NVIDIA, ONNX Runtime.
Tripo3D (from developers.tripo3d.ai) and ONNX Runtime (from the microsoft/onnxruntime repository) were added to the
toolkit for this film. No other images.

## Production

Brutalist toolkit (`ai-explainer`, claude-hai channel): Kokoro TTS `am_onyx` at speed 0.9 (local, free), Remotion
4.0.550 4K renders, GATE T and Gate V checks. No paid API calls.
"""

B14 = sheet['beats'][14]['shot']['remotion']['props']
PROMPTS_MD = f"""# PROMPTS — {ms.SLUG}

**Brief:** `script.md` (narration and on-screen text per beat), followed as written; the repo's usual claude-hai
Walker format (same spine as the asset-ledger film).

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
