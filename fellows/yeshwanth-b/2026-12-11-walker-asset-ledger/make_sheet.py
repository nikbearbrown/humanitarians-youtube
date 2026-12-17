"""Builds beat_sheet.json for claude-hai-walker-asset-ledger — "Walker: The Asset Ledger, Built and Tested"
(ai-explainer, claude-hai: Yeshwanth, @HumanitariansAI), on the same spine as claude-hai-walker-weekly:
cold open (ClaudeComposerAsk, "Ciao, Yeshwanth") → hesitant writer (clean, no corrections) → WalkerBoard evidence
beats (claude skin, status chip, serif handle, file:line footer) → verdict page → Your Turn → title outro.

    python3 make_sheet.py author    # narration + shots (before Kokoro)
    python3 make_sheet.py finish    # after Kokoro: pad audio, set durations, place cues on the spoken phrases

Narration is F/script.md, verbatim. Every record, number, file name and code line on screen is READ here from the
evidence folder F/evidence or the Walker working tree (branch feat/asset-ledger, read only) and asserted, never
retyped. Excerpts are whole lines or contiguous substrings of one line; a cropped table keeps whole cells.
"""
import base64
import copy
import json
import math
import re
import subprocess
import sys
from pathlib import Path

REEL = Path(__file__).resolve().parent
TOOLKIT = Path('/Users/yeshwanthbalaji/Documents/Brutalist_Updated')
F = Path('/Users/yeshwanthbalaji/Documents/AI_Content_submission/github/yeshwanth-b/2026-12-11-walker-asset-ledger')
EV = F / 'evidence'
W = Path('/Users/yeshwanthbalaji/Documents/Walker/walker')

SLUG = 'claude-hai-walker-asset-ledger'
LONG_TITLE = 'Walker: The Asset Ledger, Built and Tested'
FPS = 30
HANDLE = '@HumanitariansAI'
KICKER = 'Irreducibly Human'   # claude-hai fixed kicker (beat_lint branding-kicker)


def lines_of(path):
    return Path(path).read_text().splitlines()


def L(path, n):                 # one line, 1-based
    return lines_of(path)[n - 1]


def LR(path, a, b):             # lines a..b inclusive
    return lines_of(path)[a - 1:b]


def sub(line, start, end=None):
    """A contiguous substring of one line, from `start` up to and including `end`."""
    i = line.index(start)
    j = len(line) if end is None else line.index(end, i) + len(end)
    return line[i:j]


def uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(Path(path).read_bytes()).decode()


def logo(slug, n='01'):
    return uri(TOOLKIT / f'icons/logos/{slug}/{slug}-{n}.svg', 'image/svg+xml')


LOGOS = {k: logo(k) for k in ['github', 'godot', 'bevy', 'babylonjs', 'claude', 'codex']}

# ── the narration: F/script.md, verbatim ─────────────────────────────────────
SCRIPT = (F / 'script.md').read_text()
NARR = {m.group(1): m.group(2).strip() for m in
        re.finditer(r'^## (B\d\d) · [A-Z]+(?: · [A-Z]+)*\n\n(.+?)\n', SCRIPT, flags=re.M)}
assert len(NARR) == 16, sorted(NARR)

# ── verbatim sources ─────────────────────────────────────────────────────────
SKILL = W / 'asset-gen/SKILL.md'
AG = W / 'asset-gen/tools/asset_gen.py'
LEDGER_PY = W / 'asset-gen/tools/ledger.py'
W4 = W / 'gdd/commands/w4.md'
G1 = W / 'gdd/commands/g1.md'
JSONL = EV / 'e2e-gdd/asset-ledger.jsonl'
OUT = EV / 'e2e-gdd/ledger_command_output.md'
ART = EV / 'e2e-gdd/11b-art.md'
DEC = EV / 'e2e-gdd/decisions.md'
DIFF = EV / 'diffstat.txt'
EDGE = EV / 'tests/edge_cases.txt'
PAR = EV / 'tests/parallel_writes.txt'
MATRIX = EV / 'tests/publish_matrix.txt'
MAC = EV / 'tests/mac_install.txt'
RIG = EV / 'tests/rig_timeout_before_after.txt'
RECORD = F / 'RECORD.md'

COSTS = L(SKILL, 92)
assert COSTS.startswith('Each generation costs real money')
COSTS_P = sub(COSTS, 'Quick reference:')
W4_SRC = LR(W4, 27, 29)
assert W4_SRC[0].startswith('SOURCES AND LICENSES')
HOOK = LR(AG, 75, 76)
assert HOOK == ['    if _ARGS is not None and (ok or cost_cents):', '        ledger.append(_ledger_record(_ARGS, d))']
LPATH = L(LEDGER_PY, 14)
assert LPATH == 'LEDGER_PATH = Path("design") / "asset-ledger.jsonl"'
REC = lines_of(JSONL)
assert len(REC) == 6
for r in REC:
    json.loads(r)
# line 1 split into its fields; the pieces join back to the exact line
FIELDS = re.split(r'(?<=,) (?=")', REC[0])
assert ' '.join(FIELDS) == REC[0]
KEY = lambda k: next(i for i, f in enumerate(FIELDS) if f.lstrip('{').startswith(f'"{k}"'))
SLICE = [sub(r, '"command"', f'"cost_cents": {json.loads(r)["cost_cents"]}') for r in REC]   # "command" … cost
SLICE_P = [sub(r, '"path"', f'"cost_cents": {json.loads(r)["cost_cents"]}') for r in REC]    # "path" … cost
OUTL = lines_of(OUT)
TOTAL, DELETED = OUTL[7], OUTL[8]
assert TOTAL == 'Total spend: 51¢ across 5 paid calls' and DELETED.startswith('1 recorded file')


def md_row(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


HEAD = md_row(OUTL[0])
assert HEAD == ['Asset', 'Source', 'Tool or model', 'Provider', 'License', 'Credit line', 'Hand edits', 'Cost']
CROP = [HEAD.index(h) for h in ['Asset', 'Tool or model', 'Provider', 'License', 'Cost']]
OUT_ROWS = [md_row(x) for x in OUTL[2:6]]
ART_ROWS = [md_row(L(ART, n)) for n in range(101, 105)]
assert all(len(r) == 8 for r in OUT_ROWS + ART_ROWS)
crop = lambda rows: [[r[i] for i in CROP] for r in rows]
ART_TOTAL = sub(L(ART, 106), 'Total spend:', 'paid calls.')
DEC_ROWS = []
for n in (9, 10, 11):
    cells = md_row(L(DEC, n))
    q = cells[1]
    first = q.split(':')[0] if ':' in q else q.split(' (`11b-art`)')[0]
    DEC_ROWS.append([cells[0], first])
assert [r[0] for r in DEC_ROWS] == ['D-02', 'D-03', 'D-04']
DEC_HEAD = md_row(L(DEC, 6))[:2]
assert DEC_HEAD == ['#', 'Question']
W4_LEDGER = LR(W4, 31, 34)
assert W4_LEDGER[0] == 'Rows for generated assets come from'
G1_LINES = LR(G1, 12, 16)
assert G1_LINES[3].startswith('VERSION BLOCK')
LICENSE = sub(L(SKILL, 113), 'License reads', 'not the ledger.')
DIFFL = lines_of(DIFF)
assert DIFFL[7] == ' 6 files changed, 80 insertions(+), 9 deletions(-)'
UNCHANGED = L(RECORD, 78)
assert UNCHANGED.startswith('**Unchanged:**') and 'no new dependencies' in UNCHANGED
EDGEL = lines_of(EDGE)
EDGE_NUMS = [n for n in range(2, 25) if n != 10]   # line 10's wording is left out of the frame (see FACTCHECK.md)
EDGE_SHOWN = [EDGEL[n - 1] for n in EDGE_NUMS]
assert EDGEL[23] == '19 checks passed (with rig-timeout cases)'
assert sum(1 for x in EDGEL if x.startswith('PASS')) == 19
PARL = lines_of(PAR)
assert PARL[1] == '60 lines, all valid JSON'
MATL = lines_of(MATRIX)
MAT = {}
for x in MATL[1:]:
    combo, rest = x.split(': ', 1)
    MAT[tuple(combo.split('/'))] = rest
assert len(MAT) == 6 and len(set(MAT.values())) == 1 and next(iter(MAT.values())).startswith('published, ')
MAT_REST = sub(next(iter(MAT.values())), 'unrendered-tokens')
MAC_NUMS = [3, 9, 10, 11]
MACL = [L(MAC, n) for n in MAC_NUMS]
assert MACL[0].startswith('pip install exit: 0') and MACL[3] == 'rembg_matting.py exit: 0'
ALPHA = sub(L(MAC, 12), 'corner alpha')
RIG417 = L(AG, 417)
assert 'charged = total_cost if "animate_rig_task_id" in sidecar else preset["cost_cents"]' in RIG417
AFTER = {n: L(RIG, n) for n in (11, 15, 17)}
assert '"cost_cents": 55' in AFTER[11] and AFTER[15].endswith('| 55¢ |') and L(RIG, 10).startswith('# AFTER')
LIVE = LR(RECORD, 159, 160)
assert LIVE[1].endswith('asset_gen.py ledger')
IMG_IN = uri(EV / 'tests/rembg_in.png', 'image/png')
IMG_OUT = uri(EV / 'tests/rembg_out.png', 'image/png')
EV_NAMES = sorted(p.name for p in (EV / 'tests').iterdir())

# B12: the evidence folder, every name listed from disk
_t = lambda d, ext: ' · '.join(sorted(n.name for n in (EV / d).iterdir() if n.suffix == ext))
TREE = ['RECORD.md', 'evidence/tests/  ' + _t('tests', '.py'), 'evidence/tests/  ' + _t('tests', '.txt') + ' · ' + _t('tests', '.png'),
        'evidence/e2e-gdd/  ' + _t('e2e-gdd', '.md') + ' · ' + _t('e2e-gdd', '.jsonl') + ' · ' + _t('e2e-gdd', '.json'),
        'evidence/diffstat.txt', 'evidence/asset-ledger.patch']
TREE_P = ['RECORD.md', 'evidence/tests/*.py', 'evidence/tests/*.txt', 'evidence/e2e-gdd/', 'evidence/diffstat.txt',
          'evidence/asset-ledger.patch']
for n in TREE_P:
    assert list(F.glob(n)), n
TREE_AT = [2, 3, 4, 4, 4, 5]

code = lambda path, lines, at=None, **kw: dict(k='code', path=path, lines=lines, at=at, **kw)
text = lambda t, s='l', at=None, **kw: dict(k='text', t=t, s=s, at=at, **kw)
box = lambda t, at, **kw: dict(k='box', at=at, lines=[dict(t=t, bold=True, s='xl')], **kw)
dt = lambda c, d: {'c': c, 'dt': d}


def board(tag, eyebrow, heading, pages, footer, pagesP=None, headingP=None, footerP=None, eyebrowP=None):
    b = dict(skin='claude', tag=tag, eyebrow=eyebrow, heading=heading, bugText=HANDLE, pages=pages,
             footer=footer, footerMono=True, logos=LOGOS)
    for k, v in (('pagesP', pagesP), ('headingP', headingP), ('footerP', footerP), ('eyebrowP', eyebrowP)):
        if v is not None:
            b[k] = v
    return b


TABLE5 = lambda rows, at, rowAt, **kw: dict(k='table', head=[HEAD[i] for i in CROP], rows=crop(rows), at=at, rowAt=rowAt,
                                           mono=[0, 1], weights=[0.21, 0.44, 0.12, 0.145, 0.085], pTitle=0, pCols=[1, 2, 3, 4],
                                           pJoin=True, **kw)
CELL = lambda e, a: MAT[(e, a)]
CELL_P = 'published'


BEATS = [
 dict(id='B00', act='ASK', pattern='ClaudeComposerAsk', tail=1.0,
  props=dict(greeting='Ciao, Yeshwanth', topic=KICKER, segment='Walker · The Asset Ledger',
             command='What did the Walker asset ledger turn into this week?',
             runningText='reading the Walker record…',
             output=['Built.', 'Tested.', "Here's the proof."],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Claude composer: "Ciao, Yeshwanth"; the question typed; answer lines "Built." "Tested." "Here\'s the proof."'),

 dict(id='B01', act='BLUF', pattern='BrutalistHesitantWriter', lead=0.8, tail=1.5,
  props=dict(text='Every asset → a receipt.\n1 command → credits + spend.\nTested offline · 0 paid credits used.',
             triggerWords='', replacementWords='', mistakeRate=0,
             fontSize=88, lineSpacing=1.3, charMs=24, hesitateWithin=1, hesitateBetween=8,
             seed='walker-ledger-2026-12-11', ink='#3D3929', accent='#D97757', bg='#FAF9F5', face='serif',
             align='center', brandLabel=HANDLE),
  show='the writer types three lines cleanly: "Every asset → a receipt." "1 command → credits + spend." "Tested offline · 0 paid credits used."'),

 dict(id='B02', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=["Walker's asset generator", 'Grok, Gemini', 'The design document', 'The generator has every', 'Now it saves them'],
  props=board('OBSERVED', 'Where it started', 'asset-gen has the details.',
   pages=[dict(at=-1, blocks=[dict(k='row', weights=[1, 1], blocks=[
              code('asset-gen/SKILL.md:92', [COSTS], at=1),
              code('gdd/commands/w4.md:27-29', W4_SRC, at=2, start=27)]),
              box('asset-gen has the details → now saved.', 4)])],
   footer='asset-gen/SKILL.md:92 · gdd/commands/w4.md:27-29'),
  show='asset-gen/SKILL.md:92 (the costs line) beside gdd/commands/w4.md:27-29 (the sources-and-licenses columns); "asset-gen has the details → now saved."'),

 dict(id='B03', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['So now, every call', 'appends one line', 'in the design folder', 'The line holds', 'the time', 'the file,', 'the provider',
        'the model', 'the prompt', 'the reference images', 'the settings', 'and the cost', 'The file is only ever'],
  props=board('BUILT', 'Built · the record', 'One JSON line per asset.',
   pages=[dict(at=-1, blocks=[code('asset-gen/tools/asset_gen.py:75-76', HOOK, at=0, start=75, lineAt=[1, dt(1, 0.4)]),
                              code('asset-gen/tools/ledger.py:14', [LPATH], at=2, start=14, mk=[dict(s='"asset-ledger.jsonl"', at=2)])]),
          dict(at=3, blocks=[code('evidence/e2e-gdd/asset-ledger.jsonl · line 1', FIELDS, at=3,
               mk=[dict(s=f'"{k}"', line=KEY(k), at=c) for k, c in (('time', 4), ('path', 5), ('provider', 6), ('model', 7),
                                                                     ('prompt', 8), ('refs', 9), ('params', 10), ('cost_cents', 11))])]),
          dict(at=12, blocks=[code('evidence/e2e-gdd/asset-ledger.jsonl:1-6  ("command" … "cost_cents")', SLICE, at=12,
                                   nums=[1, 2, 3, 4, 5, 6], lineAt=[dt(12, 0.5 * i) for i in range(6)])])],
   footer='evidence/e2e-gdd/asset-ledger.jsonl'),
  show='asset_gen.py:75-76 (the result_json hook) and ledger.py:14 (LEDGER_PATH); line 1 of the real ledger, one field per row, each key lit as it is named; then lines 1-6 typed in'),

 dict(id='B04', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['A new command', 'It prints the sources', 'one row per file', 'plus the total spend', "It's free"],
  props=board('BUILT', 'Built · the command', 'One command: credits + spend.',
   pages=[dict(at=-1, blocks=[dict(k='term', title='evidence/e2e-gdd/ledger_command_output.md', at=0,
                                   lines=[dict(t='$ python3 asset_gen.py ledger', kind='cmd', at=0)]),
                              TABLE5(OUT_ROWS, 1, [dt(1, 0.3 * i) for i in range(4)]),
                              text('5 of the 8 columns shown; Source, Credit line and Hand edits are in the file.', 'l', at=1, color='gray')]),
          dict(at=3, center=True, blocks=[dict(k='stats', items=[dict(n='51¢', label='Total spend', at=3)]),
                                          code('ledger_command_output.md:8-9', [TOTAL, DELETED], at=3, start=8,
                                               mk=[dict(s='51¢', at=3)])])],
   footer='evidence/e2e-gdd/ledger_command_output.md'),
  show='$ python3 asset_gen.py ledger; the 4 real table rows (Asset · Tool or model · Provider · License · Cost); then "Total spend: 51¢ across 5 paid calls" with 51¢ large, and the deleted-file line'),

 dict(id='B05', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['The design commands', 'The art step', 'The final compile', 'and puts the total', 'And the license column', "Walker's licensing rule"],
  props=board('BUILT', 'Built · the specs', 'The GDD reads the ledger.',
   pages=[dict(at=-1, blocks=[code('gdd/commands/w4.md:31-34', W4_LEDGER, at=1, start=31, mk=[dict(s='asset_gen.py ledger', line=1, at=1)])]),
          dict(at=2, blocks=[code('gdd/commands/g1.md:12-16', G1_LINES, at=2, start=12, lineAt=[2, 2, 2, 3, 3],
                                  mk=[dict(s='total spend from the ledger', line=4, at=3)])]),
          dict(at=4, center=True, blocks=[code('asset-gen/SKILL.md:113', [LICENSE], at=4, mk=[dict(s='a person confirms', at=4)]),
                                          box('License: confirmed by a person.', 5)])],
   footer='gdd/commands/w4.md · g1.md · asset-gen/SKILL.md'),
  show='w4.md:31-34 (rows come from asset_gen.py ledger), g1.md:12-16 (a ledger file with no row; total spend from the ledger in the version block); SKILL.md:113 (License reads UNKNOWN until a person confirms); "License: confirmed by a person."'),

 dict(id='B06', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['One new file', 'six files edited', 'and no new', 'Every existing command'],
  props=board('BUILT', 'Built · the size', 'Small by design.',
   pages=[dict(at=-1, blocks=[dict(k='stats', items=[dict(n='1', label='new file · `ledger.py` · 106 lines', at=0),
                                                     dict(n='6', label='files edited · +80 −9', at=1),
                                                     dict(n='0', label='new dependencies', at=2)]),
                              code('evidence/diffstat.txt:8-9', DIFFL[7:9], at=1, start=8)]),
          dict(at=3, blocks=[dict(k='stats', items=[dict(n='1', label='new file · `ledger.py` · 106 lines', at=-1),
                                                    dict(n='6', label='files edited · +80 −9', at=-1),
                                                    dict(n='0', label='new dependencies', at=-1)]),
                             code('RECORD.md:78', [UNCHANGED], at=3, start=78)])],
   footer='evidence/diffstat.txt · base upstream/main a596b23'),
  show='three numbers: 1 new file (ledger.py, 106 lines), 6 files edited (+80 −9), 0 new dependencies; diffstat.txt:8-9; RECORD.md:78 (unchanged: every existing command\'s stdout JSON … requirements.txt)'),

 dict(id='B07', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['Now the tests', 'Nineteen edge cases', 'a file generated twice', 'a pipe character', 'a malformed line', 'and a read-only',
        'Sixty generations'],
  props=board('TESTED', 'Tested · edge cases', '19 of 19 edge cases.',
   pages=[dict(at=-1, blocks=[code('evidence/tests/edge_cases.txt', EDGE_SHOWN, at=0, nums=EDGE_NUMS,
                                   scroll=dict(vh=609.6, vhP=880, a=1, b=dt(5, 1.0)),
                                   mk=[dict(s='regenerated file', line=EDGE_NUMS.index(3), at=2),
                                       dict(s='pipe in path', line=EDGE_NUMS.index(5), at=3),
                                       dict(s='malformed line', line=EDGE_NUMS.index(14), at=4),
                                       dict(s='unwritable ledger', line=EDGE_NUMS.index(15), at=5),
                                       dict(s='19 checks passed', line=EDGE_NUMS.index(24), at=dt(5, 1.0))])]),
          dict(at=6, center=True, blocks=[dict(k='stats', items=[dict(n='19', label=EDGEL[23], at=6),
                                                                 dict(n='60', label=PARL[1], at=dt(6, 0.8))]),
                                          code('evidence/tests/parallel_writes.txt', PARL, at=dt(6, 0.8), start=1)])],
   footer='evidence/tests/edge_cases.txt · parallel_writes.txt'),
  show='edge_cases.txt scrolls (line numbers kept), the named cases lit; it lands on "19 checks passed (with rig-timeout cases)"; then 19 and 60 with "60 lines, all valid JSON"'),

 dict(id='B08', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=['Publishing works', 'Godot', 'Bevy', 'and Babylon', 'Six out of six', 'And on the Mac', 'clean install', 'Core M L',
        'and a real background'],
  props=board('TESTED', 'Tested · publish + Mac', 'Publishes everywhere. Installs on a Mac.',
   pages=[dict(at=-1, blocks=[dict(k='table', head=['', '@logo:claude claude', '@logo:codex codex'], at=0, mono=[1, 2],
                                   weights=[0.4, 1, 1], rowAt=[1, 2, 3], hot=[],
                                   rows=[[f'@logo:{lg} {e}', CELL_P, CELL_P]
                                         for e, lg in (('godot', 'godot'), ('bevy', 'bevy'), ('babylon', 'babylonjs'))]),
                              code('evidence/tests/publish_matrix.txt:2-7 · each line continues', [MAT_REST], at=4),
                              box('6 / 6 published', 4)]),
          dict(at=5, blocks=[dict(k='row', weights=[1.1, 1], align='center', blocks=[
              code('evidence/tests/mac_install.txt', MACL, at=5, nums=MAC_NUMS, lineAt=[6, dt(6, 0.6), 7, dt(7, 0.8)]),
              dict(k='row', weights=[1, 1], blocks=[
                  dict(k='img', src=IMG_IN, label='rembg_in.png', h=330, at=8),
                  dict(k='img', src=IMG_OUT, label='rembg_out.png', caption=ALPHA, h=330, checker=True, at=dt(8, 0.6))])])])],
   footer='evidence/tests/publish_matrix.txt · mac_install.txt'),
  show='publish.sh: Godot / Bevy / Babylon × Claude / Codex, each cell "published, unrendered-tokens=0, files-referencing-ledger=4, ledger.py-intact=yes"; 6 / 6; then mac_install.txt lines 3, 9, 10, 11 and rembg_in.png → rembg_out.png on a checkerboard'),

 dict(id='B09', act='BODY', pattern='WalkerBoard', tail=3.0,
  cues=['The real test', 'I published a test game', 'and gave a fresh agent', 'Its only guide', 'It found the ledger',
        'copied the four rows', 'and the fifty-one-cent', 'and logged three'],
  props=board('TESTED', 'Tested · end to end', 'A fresh agent, end to end.',
   pages=[dict(at=-1, blocks=[dict(k='flow', vertical=True, colFrac=0.7, items=[
              dict(t='published test game', at=1),
              dict(t="/gdd w4 silent · fresh agent, Walker's instructions only", hot=True, at=2),
              dict(t='the section it wrote', at=4)])]),
          dict(at=5, blocks=[TABLE5(ART_ROWS, 5, [dt(5, 0.3 * i) for i in range(4)]),
                             code('evidence/e2e-gdd/11b-art.md:106', [ART_TOTAL], at=6, start=106, mk=[dict(s='51¢', at=6)])]),
          dict(at=7, blocks=[dict(k='table', head=DEC_HEAD, rows=DEC_ROWS, at=7, rowAt=[7, dt(7, 0.5), dt(7, 1.0)],
                                  mono=[0], weights=[0.12, 0.88], pTitle=0, pCols=[1], pJoin=True),
                             box('4 rows · 51¢ · 3 license decisions logged', dt(7, 2.6))])],
   footer='evidence/e2e-gdd/11b-art.md · decisions.md'),
  show='flow: published test game → /gdd w4 silent (fresh agent, Walker\'s instructions only) → the section it wrote; 11b-art.md:101-104 (Asset · Tool or model · Provider · License · Cost) and line 106\'s 51¢ total; decisions.md:9-11 (D-02, D-03, D-04); "4 rows · 51¢ · 3 license decisions logged"'),

 dict(id='B10', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['Testing also brought', 'When a rigged-character', 'the tool now reports', 'up to fifty-five', 'the same way',
        'So the ledger records', "It's a one-line"],
  props=board('TESTED', 'Tested · one improvement', 'Rig timeout: cost recorded.',
   pages=[dict(at=-1, blocks=[code('asset-gen/tools/asset_gen.py:417', [RIG417], at=2, start=417, mk=[dict(s='charged', at=2)]),
                              code('evidence/tests/rig_timeout_before_after.txt · AFTER', [AFTER[11]], at=3, nums=[11],
                                   mk=[dict(s='"cost_cents": 55', at=3)])]),
          dict(at=5, blocks=[code('evidence/tests/rig_timeout_before_after.txt · AFTER', [AFTER[15], AFTER[17]], at=5, nums=[15, 17],
                                  lineAt=[5, dt(5, 0.6)], mk=[dict(s='tripo3d v3.1-20260211 + animate_rig biped', line=0, at=5),
                                                             dict(s='55¢', line=0, at=dt(5, 0.3))]),
                             box('Rig timeout → cost + model recorded · same as glb', 6)])],
   footer='asset_gen.py:417 · rig_timeout_before_after.txt'),
  show='asset_gen.py:417 (charged = total_cost if "animate_rig_task_id" in sidecar else preset["cost_cents"]); the AFTER block: the JSON line with "cost_cents": 55 and the table row with tripo3d v3.1-20260211 + animate_rig biped at 55¢; "Rig timeout → cost + model recorded · same as glb"'),

 dict(id='B11', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=['The next step', 'The tests used', 'Each ledger record', 'A two-cent'],
  props=board('NEXT', 'Next · live check', 'Next: a 2¢ live check.',
   pages=[dict(at=-1, center=True, blocks=[code('RECORD.md:159-160', LIVE, at=3, start=159, lineAt=[3, dt(3, 0.5)]),
                                           box('Tests ran offline · 0 paid credits used', 1)])],
   footer='RECORD.md · section 6'),
  show='"Tests ran offline · 0 paid credits used"; the two commands of the 2¢ live check, RECORD.md:159-160'),

 dict(id='B12', act='BODY', pattern='WalkerBoard', tail=3.0,
  cues=['Next, it goes', 'The evidence for all', 'the record', 'the test scripts', 'their saved outputs', 'and the patch'],
  props=board('NEXT', 'Next · pull request', 'Next: the pull request.',
   pages=[dict(at=-1, blocks=[dict(k='flow', items=[dict(t='Record', at=0), dict(t='Test', at=dt(0, 0.4)), dict(t='PR', hot=True, at=dt(0, 0.8))]),
                              dict(k='list', marks='none', items=[dict(t='Issue #3 · nikbearbrown/walker', logo='github', at=0)]),
                              code('fellows/yeshwanth-b/2026-12-11-walker-asset-ledger/', TREE_P, at=1, lineAt=TREE_AT)])],
   footer='fellows/yeshwanth-b/2026-12-11-walker-asset-ledger'),
  show='Record → Test → PR; Issue #3 with the GitHub mark; the evidence folder: RECORD.md, script.md, slides.html, the test scripts, their saved outputs, the patch'),

 dict(id='B13', act='VERDICT', pattern='ClaudeVerdictArtifact', tail=1.4,
  props=dict(artifactTitle='Recap', artifactHeading='The asset ledger, built and tested', brandLabel=HANDLE,
             artifactLines=['Receipt per asset', 'Credits + spend in one command', '19/19 · 6/6 · end-to-end ✓',
                            '1 improvement (rig cost)', 'Next: 2¢ live check + PR']),
  show='recap page: receipt per asset; credits + spend in one command; 19/19 · 6/6 · end-to-end ✓; 1 improvement (rig cost); next: 2¢ live check + PR'),

 dict(id='B14', act='HANDOFF', pattern='ClaudeComposerAsk', tail=1.0,
  props=dict(greeting='Your turn.', topic=KICKER, segment='Check Your Ledger',
             command=("Here is my project's asset ledger. Build the credits table from it: one row per file, with source, "
                      "model, provider, license and cost. Write unknown for any license the ledger doesn't confirm, and total "
                      "the cost only from recorded numbers."),
             runningText='paste this into Claude…',
             output=['Every license comes from a confirmed source.', 'Every cent points back to a ledger line.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Your Turn composer types the ledger prompt; two "look for" lines'),

 dict(id='B15', act='OUTRO', pattern='ChannelTitleOutro', tail=1.0,
  props=dict(title='Walker: The Asset Ledger,\nBuilt and Tested', handle=HANDLE, handleStyle='serif', gap=280, gapP=700),
  show='title-restate outro with @HumanitariansAI in the Claude serif'),
]


# ── 9:16 layouts ─────────────────────────────────────────────────────────────
# Portrait mono runs at the 68 px floor, so a code row holds ~22 characters: long excerpts sit in a fixed viewport
# that scrolls while the narration covers them (whole text, verbatim), and every heading fits one line.
LH_P = 68 * 1.3
VP = lambda rows: dict(vh=400, vhP=rows * LH_P)
scroll = lambda rows, a, b: dict(VP(rows), a=a, b=b)
GRID_P = lambda at, rowAt: dict(k='table', head=['', '@logo:claude claude', '@logo:codex codex'], at=at, mono=[1, 2], pGrid=True,
                               weights=[0.28, 1, 1], rowAt=rowAt,
                               rows=[[f'@logo:{lg} ', CELL_P, CELL_P] for lg in ('godot', 'bevy', 'babylonjs')])
PORTRAIT = {
 'B02': ('asset-gen has details.', 'SKILL.md:92 · w4.md:27-29', [
   dict(at=-1, blocks=[code('asset-gen/SKILL.md:92', [COSTS], at=0, scroll=scroll(9, dt(0, 2.5), 2))]),
   dict(at=2, blocks=[code('gdd/commands/w4.md:27-29', W4_SRC, at=2, start=27, scroll=scroll(9, dt(2, 1.5), 3))]),
   dict(at=4, blocks=[box('asset-gen has the details → now saved.', 4)])]),
 'B03': ('One line per asset.', 'asset-ledger.jsonl', [
   dict(at=-1, blocks=[code('asset-gen/tools/asset_gen.py:75-76', HOOK, at=0, start=75, lineAt=[1, dt(1, 0.4)])]),
   dict(at=2, blocks=[code('asset-gen/tools/ledger.py:14', [LPATH], at=2, start=14, mk=[dict(s='"asset-ledger.jsonl"', at=2)])]),
   dict(at=3, blocks=[code('asset-ledger.jsonl · line 1', [FIELDS[KEY(k)] for k in ('time', 'path', 'provider')], at=3,
                           mk=[dict(s=f'"{k}"', line=i, at=c) for i, (k, c) in enumerate((('time', 4), ('path', 5), ('provider', 6)))])]),
   dict(at=7, blocks=[code('asset-ledger.jsonl · line 1', [FIELDS[KEY(k)] for k in ('model', 'prompt', 'refs')], at=7,
                           mk=[dict(s=f'"{k}"', line=i, at=c) for i, (k, c) in enumerate((('model', 7), ('prompt', 8), ('refs', 9)))])]),
   dict(at=10, blocks=[code('asset-ledger.jsonl · line 1', [FIELDS[KEY(k)] for k in ('params', 'cost_cents')], at=10,
                            mk=[dict(s=f'"{k}"', line=i, at=c) for i, (k, c) in enumerate((('params', 10), ('cost_cents', 11)))])]),
   dict(at=12, blocks=[code('asset-ledger.jsonl:1-3', SLICE_P[:3], at=12, nums=[1, 2, 3], lineAt=[dt(12, 0.5 * i) for i in range(3)])]),
   dict(at=dt(12, 2.2), blocks=[code('asset-ledger.jsonl:4-6', SLICE_P[3:], at=dt(12, 2.2), nums=[4, 5, 6],
                                     lineAt=[dt(12, 2.2 + 0.5 * i) for i in range(3)])])]),
 'B04': ('Credits + spend.', 'e2e-gdd/ledger_command_output.md', [
   dict(at=-1, blocks=[dict(k='term', title='ledger_command_output.md', at=0, lines=[dict(t='$ python3 asset_gen.py ledger', kind='cmd', at=0)]),
                       TABLE5(OUT_ROWS[:2], 1, [1, dt(1, 0.4)])]),
   dict(at=2, blocks=[TABLE5(OUT_ROWS[2:], 2, [2, dt(2, 0.4)])]),
   dict(at=3, blocks=[dict(k='stats', items=[dict(n='51¢', label='Total spend', at=3)]),
                      code('ledger_command_output.md:8', [TOTAL], at=3, start=8, mk=[dict(s='51¢', at=3)])]),
   dict(at=4, blocks=[code('ledger_command_output.md:9', [DELETED], at=4, start=9)])]),
 'B05': ('The GDD reads it.', 'w4.md · g1.md · SKILL.md', [
   dict(at=-1, blocks=[code('gdd/commands/w4.md:31-34', W4_LEDGER, at=1, start=31, mk=[dict(s='asset_gen.py ledger', line=1, at=1)],
                            scroll=scroll(10, dt(1, 1.5), 2))]),
   dict(at=2, blocks=[code('gdd/commands/g1.md:12-16', G1_LINES, at=2, start=12, mk=[dict(s='total spend from the ledger', line=4, at=3)],
                           scroll=scroll(10, dt(2, 1.0), 3))]),
   dict(at=4, blocks=[code('asset-gen/SKILL.md:113', [LICENSE], at=4, mk=[dict(s='a person confirms', at=4)]),
                      box('License: confirmed by a person.', 5)])]),
 'B06': ('Small by design.', 'diffstat.txt · a596b23', [
   dict(at=-1, blocks=[dict(k='stats', items=[dict(n='1', label='new file · `ledger.py` · 106 lines', at=0),
                                              dict(n='6', label='files edited · +80 −9', at=1),
                                              dict(n='0', label='new dependencies', at=2)])]),
   dict(at=3, blocks=[code('RECORD.md:78', [UNCHANGED], at=3, start=78, scroll=scroll(10, dt(3, 0.8), dt(3, 3.6)))])]),
 'B07': ('19 of 19 edge cases.', 'tests/edge_cases.txt', [
   dict(at=-1, blocks=[code('tests/edge_cases.txt', EDGE_SHOWN, at=0, nums=EDGE_NUMS, scroll=scroll(10, 1, dt(5, 1.0)),
                            mk=[dict(s='regenerated file', line=EDGE_NUMS.index(3), at=2),
                                dict(s='pipe in path', line=EDGE_NUMS.index(5), at=3),
                                dict(s='malformed line', line=EDGE_NUMS.index(14), at=4),
                                dict(s='unwritable ledger', line=EDGE_NUMS.index(15), at=5),
                                dict(s='19 checks passed', line=EDGE_NUMS.index(24), at=dt(5, 1.0))])]),
   dict(at=6, blocks=[dict(k='stats', items=[dict(n='19', label=EDGEL[23], at=6), dict(n='60', label=PARL[1], at=dt(6, 0.8))])])]),
 'B08': ('Publish + Mac.', 'publish_matrix.txt · mac_install.txt', [
   dict(at=-1, blocks=[GRID_P(0, [1, 2, 3]), code('publish_matrix.txt:2-7 · each line continues', [MAT_REST], at=3)]),
   dict(at=4, blocks=[GRID_P(-1, [-1, -1, -1]), box('6 / 6 published', 4)]),
   dict(at=5, blocks=[code('tests/mac_install.txt', MACL, at=5, nums=MAC_NUMS, lineAt=[6, dt(6, 0.6), 7, 8])]),
   dict(at=dt(8, 0.8), blocks=[dict(k='img', src=IMG_IN, label='rembg_in.png', hP=420, at=dt(8, 0.8)),
                               dict(k='img', src=IMG_OUT, label='rembg_out.png', hP=420, checker=True, at=dt(8, 1.2))])]),
 'B09': ('End to end.', '11b-art.md · decisions.md', [
   dict(at=-1, blocks=[dict(k='flow', items=[dict(t='published test game', at=1), dict(t='/gdd w4 silent', at=2),
                                             dict(t="fresh agent, Walker's instructions only", at=3),
                                             dict(t='the section it wrote', at=4)])]),
   dict(at=5, blocks=[TABLE5(ART_ROWS[:2], 5, [5, dt(5, 0.4)])]),
   dict(at=dt(5, 1.6), blocks=[TABLE5(ART_ROWS[2:], dt(5, 1.6), [dt(5, 1.6), dt(5, 2.0)])]),
   dict(at=6, blocks=[code('11b-art.md:106', [ART_TOTAL], at=6, start=106, mk=[dict(s='51¢', at=6)])]),
   dict(at=7, blocks=[dict(k='table', head=DEC_HEAD, rows=DEC_ROWS[:2], at=7, rowAt=[7, dt(7, 0.5)], mono=[0], pTitle=0, pCols=[1], pJoin=True)]),
   dict(at=dt(7, 1.4), blocks=[dict(k='table', head=DEC_HEAD, rows=DEC_ROWS[2:], at=dt(7, 1.4), mono=[0], pTitle=0, pCols=[1], pJoin=True),
                               box('4 rows · 51¢ · 3 license decisions logged', dt(7, 2.6))])]),
 'B10': ('Rig timeout.', 'tests/rig_timeout_before_after.txt', [
   dict(at=-1, blocks=[code('asset-gen/tools/asset_gen.py:417', [RIG417], at=2, start=417, mk=[dict(s='charged', at=2)])]),
   dict(at=3, blocks=[code('rig_timeout_before_after.txt:11', [AFTER[11]], at=3, start=11, mk=[dict(s='"cost_cents": 55', at=3)],
                           scroll=scroll(9, dt(3, 1.2), 4))]),
   dict(at=5, blocks=[code('rig_timeout_before_after.txt:15', [AFTER[15]], at=5, start=15,
                           mk=[dict(s='tripo3d v3.1-20260211 + animate_rig biped', at=5), dict(s='55¢', at=dt(5, 1.6))],
                           scroll=scroll(9, dt(5, 0.6), 6))]),
   dict(at=dt(6, 0.4), blocks=[box('Rig timeout → cost + model recorded · same as glb', dt(6, 0.4))])]),
 'B11': ('Next: a 2¢ live check.', 'RECORD.md:159-160', [
   dict(at=-1, blocks=[box('Tests ran offline · 0 paid credits used', 1)]),
   dict(at=3, blocks=[code('RECORD.md:159-160', LIVE, at=3, start=159, scroll=scroll(10, dt(3, 1.0), dt(3, 3.6)))])]),
 'B12': ('Next: the PR.', 'fellows/yeshwanth-b/2026-12-11-walker-asset-ledger', [
   dict(at=-1, blocks=[dict(k='flow', items=[dict(t='Record', at=0), dict(t='Test', at=dt(0, 0.4)), dict(t='PR', at=dt(0, 0.8))]),
                       dict(k='list', marks='none', items=[dict(t='Issue #3 · nikbearbrown/walker', logo='github', at=0)])]),
   dict(at=1, blocks=[code('fellows/yeshwanth-b/2026-12-11-walker-asset-ledger/', TREE_P, at=1, lineAt=TREE_AT)])]),
}

PORTRAIT_EYEBROW = {'B02': 'Where it started', 'B03': 'Built', 'B04': 'Built', 'B05': 'Built', 'B06': 'Built',
                    'B07': 'Tested', 'B08': 'Tested', 'B09': 'Tested', 'B10': 'Tested', 'B11': 'Next', 'B12': 'Next'}

QC_WRITER = {'sparse_by_design': True, 'sparse_reason': ('Hesitant writer: the overview is typed over the narration, so '
             'mid-beat samples legitimately show a partial page. The finished text holds for the last 1.5 s.')}
BANNED = ['fake', 'mock', 'failed', 'bug', 'broken', 'untested', 'gap', 'problem', 'forgot']


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)],
                         capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def visible_strings(obj):
    if isinstance(obj, str):
        if not obj.startswith('data:'):
            yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k not in ('logos', 'src'):
                yield from visible_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from visible_strings(v)


def author():
    beats = []
    for spec in BEATS:
        props = copy.deepcopy(spec['props'])
        if spec['pattern'] == 'WalkerBoard':
            props['eyebrowP'] = PORTRAIT_EYEBROW[spec['id']]
            props['headingP'], props['footerP'], props['pagesP'] = PORTRAIT[spec['id']]
            assert len(props['headingP']) <= 22, props['headingP']
            for key in ('pages', 'pagesP'):
                for page in props.get(key, []):
                    page.setdefault('center', True)
        # rule 2: no banned word on screen, except Walker's own spec text cited verbatim (g1.md:12 "listed as a gap")
        for s in visible_strings(props):
            for w in BANNED:
                if re.search(rf'\b{w}', s, flags=re.I) and s not in G1_LINES:
                    raise SystemExit(f'{spec["id"]}: banned word {w!r} on screen: {s[:90]!r}')
        b = {'beat_id': spec['id'], 'act': spec['act'], 'narration_text': NARR[spec['id']],
             'voice': 'am_onyx', 'engine': 'kokoro',
             'estimated_duration_s': round(len(NARR[spec['id']].split()) / 2.5, 1),
             'shot': {'type': 'GRAPHIC', 'source': 'remotion',
                      'remotion': {'pattern': spec['pattern'], 'props': props},
                      'show': [{'at': 0.0, 'event': spec['show']}]}}
        if spec['pattern'] == 'WalkerBoard':
            b['status_tag'] = props['tag']
        if spec['pattern'] == 'BrutalistHesitantWriter':
            b['qc'] = QC_WRITER
        if spec['act'] == 'OUTRO':
            b['kind'] = 'outro_voice'
            b['tail_silence_s'] = spec['tail']
        if spec.get('lead'):
            b['lead_silence_s'] = spec['lead']
        beats.append(b)
    sheet = {'metadata': {
        'slug': SLUG, 'title': LONG_TITLE, 'topic': KICKER, 'skill': 'ai-explainer',
        'channel': 'claude-hai', 'brand': 'claude-hai', 'persona': 'Yeshwanth', 'in_for_bear': False,
        'voice': 'am_onyx', 'voice_kokoro': 'am_onyx', 'speed': 0.9, 'engine': 'kokoro', 'palette': 'claude',
        'register': 'Plain', 'fps': FPS, 'width': 3840, 'height': 2160, 'aspect_ratio': '16:9', 'fit': 'crop',
        'captions': False, 'caption_policy': 'none', 'greeting_language': 'Italian (Ciao)',
        'pronounce': {'Yeshwanth': 'jˈɛʃwənθ', 'Ciao': 'ʧˈaʊ'},
        'audience': 'Walker maintainers, Humanitarians AI fellows and students: a contribution update, evidence first',
        'source': ('F/script.md (narration), F/RECORD.md, F/evidence/ (fellows/yeshwanth-b/2026-12-11-walker-asset-ledger); '
                   'Walker working tree, branch feat/asset-ledger, base upstream/main a596b23'),
        'format_reference': 'same spine as claude-hai-walker-weekly',
        'note': ('Every on-screen record is read from F/evidence or the Walker working tree by make_sheet.py and asserted. '
                 'Provider calls were simulated offline; 0 paid credits used. No paid calls, no upload.'),
        'tags': ['Walker', 'asset ledger', 'provenance', 'GDD', 'JSON Lines', 'testing', 'Kokoro'],
    }, 'beats': beats}
    (REEL / 'beat_sheet.json').write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
    words = sum(len(b['narration_text'].split()) for b in beats)
    print(f'authored {len(beats)} beats, {words} words')


def place(narration, phrase, lead, speech, total):
    if isinstance(phrase, (int, float)):
        return round(total + phrase if phrase < 0 else phrase, 2)
    pos = narration.find(phrase)
    if pos < 0:
        raise SystemExit(f'cue phrase not in narration: {phrase!r}')
    return round(lead + speech * pos / len(narration), 2)


def pad(src, out, lead, total):
    ms = int(round(lead * 1000))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-af',
                    f'adelay={ms}|{ms},apad,atrim=0:{total:.6f}', '-ar', '48000', '-ac', '2',
                    '-c:a', 'pcm_s16le', str(out)], check=True)


def finish():
    sheet_path = REEL / 'beat_sheet.json'
    sheet = json.loads(sheet_path.read_text())
    specs = {s['id']: s for s in BEATS}
    (REEL / 'audio').mkdir(exist_ok=True)
    for b in sheet['beats']:
        spec = specs[b['beat_id']]
        mp3 = REEL / f"mp3/beat-{b['beat_id']}.mp3"
        speech = probe(mp3)
        lead = spec.get('lead', 0.3)
        total = math.ceil((lead + speech + spec.get('tail', 1.0) + (0.4 if spec['act'] == 'VERDICT' else 0.3)) * FPS) / FPS
        pad(mp3, REEL / f"audio/beat-{b['beat_id']}.wav", lead, total)
        b['kokoro_audio_file'] = f"mp3/beat-{b['beat_id']}.mp3"
        b['kokoro_duration_s'] = round(speech, 3)
        b['audio_file'] = f"audio/beat-{b['beat_id']}.wav"
        b['actual_duration_s'] = total
        props = b['shot']['remotion']['props']
        props['durationSeconds'] = total
        if 'cues' in spec:
            props['cues'] = [place(b['narration_text'], ph, lead, speech, total) for ph in spec['cues']]
    sheet_path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
    for b in sheet['beats']:
        print(f"{b['beat_id']:4} {b['act']:8} {b['actual_duration_s']:7.2f}s  speech {b['kokoro_duration_s']:6.2f}s")
    print('total', round(sum(b['actual_duration_s'] for b in sheet['beats']), 1), 's')


if __name__ == '__main__':
    {'author': author, 'finish': finish}[sys.argv[1]]()
