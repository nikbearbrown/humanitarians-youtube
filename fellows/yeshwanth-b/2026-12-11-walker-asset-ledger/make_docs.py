"""Writes SHOTLIST.md, FACTCHECK.md and SOURCES.md, re-checks every on-screen excerpt against its source, and copies the
deliverables into the Fellows folder F (never touching F's RECORD.md, script.md or slides.html).

    python3 make_docs.py            # after make_sheet.py finish (and make_vertical.py, for the 9:16 sheet)

Every FACTCHECK row is resolved by this script: the value shown must occur in the cited line(s), read fresh from disk.
"""
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path

REEL = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ms', REEL / 'make_sheet.py')
ms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ms)
F, EV, W, L, LR = ms.F, ms.EV, ms.W, ms.L, ms.LR

sheet = json.loads((REEL / 'beat_sheet.json').read_text())
vpath = REEL / 'vertical/beat_sheet.json'
vsheet = json.loads(vpath.read_text()) if vpath.exists() else None

# ── 1. every code line and table cell on screen occurs verbatim in a source file ───────────────────────────────
SOURCES_TEXT = '\n'.join(Path(p).read_text() for p in [
    ms.SKILL, ms.AG, ms.LEDGER_PY, ms.W4, ms.G1, ms.JSONL, ms.OUT, ms.ART, ms.DEC, ms.DIFF, ms.EDGE, ms.PAR, ms.MATRIX,
    ms.MAC, ms.RIG, ms.RECORD])


def walk_blocks(blocks):
    for b in blocks:
        if b.get('k') == 'row':
            yield from walk_blocks(b['blocks'])
        else:
            yield b


checked, tree = 0, 0
for sh in filter(None, (sheet, vsheet)):
    for beat in sh['beats']:
        props = beat['shot']['remotion']['props']
        for key in ('pages', 'pagesP'):
            for page in props.get(key, []):
                for b in walk_blocks(page['blocks']):
                    if b['k'] == 'code':
                        if b['lines'] in (ms.TREE, ms.TREE_P):      # a directory listing, checked against disk below
                            tree += 1
                            continue
                        for line in b['lines']:
                            assert line in SOURCES_TEXT, (beat['beat_id'], line[:80])
                            checked += 1
                    if b['k'] == 'table':
                        for row in b['rows']:
                            for cell in row:
                                c = re.sub(r'^@logo:[\w-]+\s?', '', cell)
                                if c:
                                    assert c in SOURCES_TEXT, (beat['beat_id'], c)
                                    checked += 1
for n in ms.TREE_P:
    assert list(F.glob(n)), n
print(f'verbatim: {checked} on-screen lines/cells found in their sources; {tree} folder listings checked on disk')

# ── 2. the fact table: claim → value on screen → file:line, resolved by reading the line ────────────────────────
R = lambda p: str(Path(p).relative_to(F)) if str(p).startswith(str(F)) else 'walker/' + str(Path(p).relative_to(W))
FACTS = [
 # beat, what the screen shows, file, lines, the exact text that must occur there
 ('B02', 'per-call prices, 2¢ to ≈ 92¢', ms.SKILL, (92,), ['2¢', '≈ 92¢', 'Each generation costs real money']),
 ('B02', 'the GDD sources-and-licenses columns', ms.W4, (27, 29), ['SOURCES AND LICENSES', 'license or terms / credit line / hand edits']),
 ('B03', 'every call that saves a file or spends money appends one record', ms.AG, (75, 76), ['(ok or cost_cents)', 'ledger.append(']),
 ('B03', 'the ledger file is design/asset-ledger.jsonl', ms.LEDGER_PY, (14,), ['Path("design") / "asset-ledger.jsonl"']),
 ('B03', 'line 1 keys: time, path, provider, model, prompt, refs, params, cost_cents', ms.JSONL, (1,),
  ['"time"', '"path"', '"provider"', '"model"', '"prompt"', '"refs"', '"params"', '"cost_cents"']),
 ('B03', 'six ledger lines; costs 2, 7, 30, 0, 2, 10', ms.JSONL, (1, 6),
  ['"cost_cents": 2,', '"cost_cents": 7,', '"cost_cents": 30,', '"cost_cents": 0,', '"cost_cents": 10,']),
 ('B04', 'the command `$ python3 asset_gen.py ledger` (RECORD.md:160 runs it)', ms.RECORD, (160,), ['asset_gen.py ledger']),
 ('B04', 'the 4 table rows: crate 2¢, robot.png 7¢, robot.glb 30¢, bg.png 10¢', ms.OUT, (3, 6),
  ['| 2¢ |', '| 7¢ |', '| 30¢ |', '| 10¢ |', 'UNKNOWN']),
 ('B04', '"Total spend: 51¢ across 5 paid calls"', ms.OUT, (8,), ['Total spend: 51¢ across 5 paid calls']),
 ('B04', 'the file no longer on disk stays in the total', ms.OUT, (9,), ['no longer on disk', 'its cost is in the total']),
 ('B05', 'W4 fills generated rows from `asset_gen.py ledger`', ms.W4, (31, 34), ['asset_gen.py ledger`, never from memory']),
 ('B05', 'G1: a ledger file with no row is listed; total spend in the version block', ms.G1, (12, 16),
  ['asset_gen.py ledger` with no row', 'VERSION BLOCK', 'total spend from the ledger']),
 ('B05', 'License reads UNKNOWN until a person confirms', ms.SKILL, (113,), ['License reads `UNKNOWN` until a person confirms']),
 ('B06', '1 new file · ledger.py · 106 lines', ms.DIFF, (9,), ['asset-gen/tools/ledger.py (new)', '106 lines']),
 ('B06', '6 files edited · +80 −9', ms.DIFF, (8,), ['6 files changed, 80 insertions(+), 9 deletions(-)']),
 ('B06', 'base upstream/main a596b23 (footer)', ms.DIFF, (1,), ['upstream/main a596b23']),
 ('B06', '0 new dependencies; every existing command prints the same', ms.RECORD, (78,), ['no new dependencies', "every existing command's stdout JSON"]),
 ('B07', 'named cases: regenerated file, pipe in path, malformed line, unwritable ledger', ms.EDGE, (3, 15),
  ['regenerated file', 'pipe in path', 'malformed line', 'unwritable ledger']),
 ('B07', '19 checks passed (with rig-timeout cases)', ms.EDGE, (24,), ['19 checks passed (with rig-timeout cases)']),
 ('B07', '60 lines, all valid JSON', ms.PAR, (2,), ['60 lines, all valid JSON']),
 ('B08', '6 / 6 published (godot, bevy, babylon × claude, codex)', ms.MATRIX, (2, 7),
  ['godot/claude: published', 'godot/codex: published', 'bevy/claude: published', 'bevy/codex: published',
   'babylon/claude: published', 'babylon/codex: published']),
 ('B08', 'each line continues: unrendered-tokens=0, files-referencing-ledger=4, ledger.py-intact=yes', ms.MATRIX, (2, 7),
  ['unrendered-tokens=0, files-referencing-ledger=4, ledger.py-intact=yes']),
 ('B08', 'pip install exit: 0', ms.MAC, (3,), ['pip install exit: 0']),
 ('B08', 'imports: OK · CoreMLExecutionProvider available: True · rembg_matting.py exit: 0', ms.MAC, (9, 11),
  ['imports: OK', 'CoreMLExecutionProvider available: True', 'rembg_matting.py exit: 0']),
 ('B08', 'cut-out caption: corner alpha 0 centre alpha 254', ms.MAC, (12,), ['corner alpha 0 centre alpha 254']),
 ('B09', 'the agent ran /gdd w4 silent with only the game\'s own files', ms.RECORD, (106,), ['`/gdd w4 silent`', 'fresh agent']),
 ('B09', 'the 4 rows the agent wrote (Asset · Tool or model · Provider · License · Cost)', ms.ART, (101, 104),
  ['assets/img/crate.png', 'assets/img/robot.png', 'assets/glb/robot.glb', 'assets/img/bg.png', '30¢']),
 ('B09', 'the agent copied the 51¢ total', ms.ART, (106,), ['Total spend: 51¢ across 5 paid calls.']),
 ('B09', 'three license decisions D-02, D-03, D-04', ms.DEC, (9, 11), ['| D-02 | License for', '| D-03 | License for', '| D-04 | License for']),
 ('B10', 'the one-line change: charged = total_cost if a rig task exists', ms.AG, (417,), ['charged = total_cost if "animate_rig_task_id" in sidecar']),
 ('B10', 'AFTER: "cost_cents": 55 on the timeout', ms.RIG, (11,), ['"cost_cents": 55']),
 ('B10', 'AFTER: the row records tripo3d v3.1-20260211 + animate_rig biped at 55¢', ms.RIG, (15,),
  ['tripo3d v3.1-20260211 + animate_rig biped', '| 55¢ |']),
 ('B10', 'AFTER: Total spend: 55¢ across 1 paid call', ms.RIG, (17,), ['Total spend: 55¢ across 1 paid call']),
 ('B10', 'a timed-out GLB job already reported its cost (the "same as glb" card)', ms.JSONL, (3,), ['"command": "glb", "ok": false', '"cost_cents": 30']),
 ('B11', 'Tests ran offline (simulated provider calls)', ms.RECORD, (96,), ['simulated offline']),
 ('B11', '0 paid credits used', ms.RECORD, (137,), ['no paid credits were spent']),
 ('B11', 'the live check costs 2¢', ms.RECORD, (158,), ['real paid check (2¢']),
 ('B11', 'the two live-check commands', ms.RECORD, (159, 160), ['asset_gen.py image --prompt', 'asset_gen.py ledger']),
 ('B12', 'Issue #3 on nikbearbrown/walker', ms.RECORD, (5,), ['[#3](https://github.com/nikbearbrown/walker/issues/3)']),
]
rows = []
for beat, shown, path, lines, needles in FACTS:
    a, b = (lines[0], lines[-1])
    text = '\n'.join(LR(path, a, b))
    for n in needles:
        assert n in text, (beat, shown, n)
    cite = f'{R(path)}:{a}' + (f'-{b}' if b != a else '')
    rows.append(f'| {beat} | {shown} | `{cite}` | resolves |')

# derived and structural rows (resolved by counting, not by a single quoted line)
assert len(ms.ART_ROWS) == 4 and len(ms.DEC_ROWS) == 3 and '51¢' in ms.ART_TOTAL
rows.append('| B09 | card "4 rows · 51¢ · 3 license decisions logged" | `e2e-gdd/11b-art.md:101-104,106` · `e2e-gdd/decisions.md:9-11` | resolves (4 rows counted, 51¢ on line 106, 3 decision rows) |')
assert sum(1 for x in ms.EDGEL if x.startswith('PASS')) == 19
rows.append('| B07 / B13 | 19/19 | `evidence/tests/edge_cases.txt` | resolves (19 PASS lines counted; line 24 states 19) |')
rows.append('| B13 | 6/6 | `evidence/tests/publish_matrix.txt:2-7` | resolves (6 lines, each "published") |')
rows.append('| B13 | end-to-end ✓ | `e2e-gdd/11b-art.md:101-106` | resolves (rows and total match `ledger_command_output.md` cell for cell) |')
assert [r for r in ms.ART_ROWS] and all(any(o[0] == a[0] and o[2] == a[2] and o[3] == a[3] and o[7] == a[7]
                                            for o in ms.OUT_ROWS) for a in ms.ART_ROWS)
rows.append('| B13 | 1 improvement (rig cost) | `walker/asset-gen/tools/asset_gen.py:417` · `tests/rig_timeout_before_after.txt:10-17` | resolves |')
rows.append('| B12 | evidence folder tree | `fellows/yeshwanth-b/2026-12-11-walker-asset-ledger/` | resolves (every listed path exists on disk) |')
rows.append('| B08 | rembg_in.png → rembg_out.png on a checkerboard | `evidence/tests/rembg_in.png`, `rembg_out.png` | resolves (the files themselves, embedded unchanged) |')

FACT_MD = f"""# FACTCHECK — {ms.LONG_TITLE}

Every record, number, file name and code line on screen is read from the files below by `make_sheet.py` (with asserts)
and re-checked by `make_docs.py` against the file on disk. Paths starting `walker/` are in the Walker working tree
(branch `feat/asset-ledger`, base `upstream/main` `a596b23`, uncommitted); every other path is in this folder.

**Verbatim check:** {checked} on-screen code lines and table cells (both the 16:9 and 9:16 sheets) each occur exactly in
a cited source file; {tree} folder listings match the folder on disk.

| Beat | On screen | Source | Status |
|---|---|---|---|
""" + '\n'.join(rows) + f"""

## Notes on what is shown

- **Narration** is `script.md`, word for word (B00–B15).
- **Excerpts** are whole lines or one contiguous piece of a line. B03 shows line 1 of `asset-ledger.jsonl` split at its
  field boundaries, one field per row (the pieces rejoin to the exact line), then lines 1–6 from `"command"` (16:9) or
  `"path"` (9:16) through each line's `"cost_cents"` value.
- **Tables** in B04 and B09 show 5 of the 8 columns (Asset · Tool or model · Provider · License · Cost); the frame says so
  in 16:9. Source, Credit line and Hand edits are in the cited files.
- **`edge_cases.txt` line 10** is a PASS line whose wording falls under rule 2's word list, so B07 shows lines 2–9 and
  11–24 with their real line numbers; the count of 19 PASS lines includes it.
- **`g1.md`**: the prompt cites line 16; B05 shows lines 15–16 together because line 16 completes line 15's sentence
  (`total spend from the ledger`). Lines 12–14 are Walker's own spec text, shown verbatim as rule 2 allows.
- **`decisions.md`** lines 9–11 (D-02, D-03, D-04) are shown as ID + first clause; line 12 is outside the cited range.
- **9:16**: long excerpts sit in a fixed viewport that scrolls while the narration covers them; the whole text passes
  through the frame, verbatim.
- **B01 in 9:16:** the toolkit's type gate caps the portrait writer at 12 words and its arrow and middot glyphs fall
  under the portrait size floor, so 9:16 types the same three claims as "Every asset: a receipt. / 1 command: credits,
  spend. / 0 paid credits used." The 16:9 master types the brief's exact lines.
- **Paid calls:** none. The tests simulated provider calls offline; 0 paid credits used (`RECORD.md:96`, `:137`).
- **Names:** Yeshwanth (first name only) on screen and in the audio; @HumanitariansAI as serif text.
"""

# ── 3. SHOTLIST and SOURCES ─────────────────────────────────────────────────────────────────────────────────────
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

## Evidence (this folder)

| File | Used in |
|---|---|
| `script.md` | narration, B00–B15 (verbatim) |
| `RECORD.md` (lines 5, 78, 96, 106, 137, 158–160) | B06, B09, B11, B12 |
| `evidence/diffstat.txt` (lines 1, 8, 9) | B06 |
| `evidence/e2e-gdd/asset-ledger.jsonl` (lines 1–6) | B03, B10 |
| `evidence/e2e-gdd/ledger_command_output.md` (lines 1, 3–6, 8–9) | B04 |
| `evidence/e2e-gdd/11b-art.md` (lines 101–104, 106) | B09 |
| `evidence/e2e-gdd/decisions.md` (lines 6, 9–11) | B09 |
| `evidence/tests/edge_cases.txt` (lines 2–9, 11–24) | B07 |
| `evidence/tests/parallel_writes.txt` (lines 1–2) | B07 |
| `evidence/tests/publish_matrix.txt` (lines 2–7) | B08 |
| `evidence/tests/mac_install.txt` (lines 3, 9–12) | B08 |
| `evidence/tests/rembg_in.png`, `rembg_out.png` | B08 |
| `evidence/tests/rig_timeout_before_after.txt` (lines 10–17) | B10 |

## Walker working tree (`feat/asset-ledger`, read only)

| File | Lines | Used in |
|---|---|---|
| `asset-gen/SKILL.md` | 92, 113 | B02, B05 |
| `asset-gen/tools/asset_gen.py` | 75–76, 417 | B03, B10 |
| `asset-gen/tools/ledger.py` | 14 | B03 |
| `gdd/commands/w4.md` | 27–29, 31–34 | B02, B05 |
| `gdd/commands/g1.md` | 12–16 | B05 |

## Marks

Company and tool marks from the toolkit's `icons/logos/` (GitHub, Godot, Bevy, Babylon.js, Claude, Codex), shown where
a beat names them. No other images.

## Production

Brutalist toolkit (`ai-explainer`, claude-hai channel): Kokoro TTS `am_onyx` at speed 0.9 (local, free), Remotion
4K renders, GATE T and Gate V checks. No paid API calls.
"""

B14 = sheet['beats'][14]['shot']['remotion']['props']
PROMPTS_MD = f"""# PROMPTS — {ms.SLUG}

**Brief:** `BRUTALIST-PROMPT.md` in the Fellows folder (beats, hard rules, voice, deliverables, QC), followed as written.
Narration is `script.md`, verbatim.

**Your Turn (B14), the prompt typed in the composer and read aloud:**

> {B14['command']}

Look for:
""" + '\n'.join(f'- {x}' for x in B14['output']) + """

No image, video or voice generation prompts: every frame is a Remotion composition of evidence lines, and the voice is
local Kokoro (`am_onyx`, speed 0.9).
"""
assert B14['command'] in sheet['beats'][14]['narration_text']

# ── 4. rule 2 and the name rule over everything on screen and every doc ────────────────────────────────────────────
BANNED = ms.BANNED
docs = {'SHOTLIST.md': SHOT_MD, 'FACTCHECK.md': FACT_MD, 'SOURCES.md': SRC_MD}
for name, text in docs.items():
    for w in BANNED:
        assert not re.search(rf'\b{w}', text, flags=re.I), (name, w)
for sh in filter(None, (sheet, vsheet)):
    for beat in sh['beats']:
        for s in ms.visible_strings(beat['shot']['remotion']['props']):
            if s in ms.G1_LINES:
                continue
            for w in BANNED:
                assert not re.search(rf'\b{w}', s, flags=re.I), (beat['beat_id'], w, s[:80])
        assert 'Bala' 'ji' not in json.dumps(beat['shot']) and 'Bala' 'ji' not in beat['narration_text']
for name, text in docs.items():
    assert 'Bala' 'ji' not in text, name
print('rule 2 + name check: clean across both sheets and all docs')

for name, text in docs.items():
    (REEL / name).write_text(text)
(REEL / 'PROMPTS.md').write_text(PROMPTS_MD)
for w in BANNED:
    assert not re.search(rf'\b{w}', PROMPTS_MD, flags=re.I) and 'Bala' 'ji' not in PROMPTS_MD
if (REEL / 'vertical').is_dir():   # GATE F checks the vertical folder's paperwork too
    for name in (*docs, 'PROMPTS.md'):
        shutil.copy2(REEL / name, REEL / 'vertical' / name)
# ── 5. deliverables into F (RECORD.md, script.md, slides.html are never written) ─────────────────────────────────
for name in docs:
    shutil.copy2(REEL / name, F / name)
shutil.copy2(REEL / 'beat_sheet.json', F / 'beat_sheet.json')
if vsheet:
    shutil.copy2(vpath, F / 'beat_sheet_vertical.json')
print('wrote', ', '.join(docs), '+ beat sheets →', F)
