"""Builds beat_sheet.json for claude-hai-walker-update — "Walker Update: Two Updates Live, a Third Proposed"
(ai-explainer, claude-hai: Yeshwanth, @HumanitariansAI), on the spine of claude-hai-walker-asset-ledger:
cold open (ClaudeComposerAsk, "Ciao, Yeshwanth") → hesitant writer (clean) → WalkerBoard evidence beats (claude skin,
status chip LIVE / PROPOSED / NEXT, serif handle, file:line footer) → recap page → Your Turn → title outro.

    python3 make_sheet.py author    # narration + shots (before Kokoro)
    python3 make_sheet.py finish    # after Kokoro: pad audio, set durations, place cues on the spoken phrases

Narration is F/script.md, verbatim. Every record, number, file name and code line on screen is READ here from the
reel's evidence snapshot (evidence/: the GitHub status, merge log, post-merge check, Mac-fix diff and Issue #5 text;
evidence/walker-1468f11/: Walker files exactly as on nikbearbrown/walker main 1468f11; evidence/ledger-run/: main's
ledger code re-run on the saved test ledger) and asserted, never retyped. Excerpts are whole lines or contiguous
substrings of one line.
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
F = Path('/Users/yeshwanthbalaji/Documents/AI_Content_submission/github/yeshwanth-b/2026-12-18-walker-update')
EV = REEL / 'evidence'
WM = EV / 'walker-1468f11'
WALKER = Path('/Users/yeshwanthbalaji/Documents/Walker/walker')
PIN = '1468f11'

SLUG = 'claude-hai-walker-update'
LONG_TITLE = 'Walker Update: Two Updates Live, a Third Proposed'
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


LOGOS = {k: logo(k) for k in ['github', 'gemini', 'grok', 'tripo3d', 'apple', 'nvidia', 'onnxruntime']}

# ── the snapshot is Walker main as merged: every file matches `git show 1468f11:<path>` (when the repo is here) ──
SNAP = ['asset-gen/SKILL.md', 'asset-gen/tools/asset_gen.py', 'asset-gen/tools/ledger.py',
        'asset-gen/tools/requirements.txt', 'gdd/commands/w4.md', 'setup.md']
if WALKER.exists():
    for p in SNAP:
        git = subprocess.run(['git', '-C', str(WALKER), 'show', f'{PIN}:{p}'], capture_output=True, text=True, check=True).stdout
        assert git == (WM / p).read_text(), f'snapshot differs from {PIN}: {p}'

# ── the narration: F/script.md, verbatim ─────────────────────────────────────
SCRIPT = (F / 'script.md').read_text()
NARR = {m.group(1): m.group(2).strip() for m in re.finditer(r'^## (B\d\d) · [^\n]+\n\n(.+?)\n', SCRIPT, flags=re.M)}
assert len(NARR) == 16, sorted(NARR)
YOUR_TURN = sub(NARR['B14'], 'Here is my project')
assert NARR['B14'] == 'Your turn. Paste this into Claude: ' + YOUR_TURN

# ── verbatim sources ─────────────────────────────────────────────────────────
SKILL = WM / 'asset-gen/SKILL.md'
AGP = WM / 'asset-gen/tools/asset_gen.py'
REQ = WM / 'asset-gen/tools/requirements.txt'
W4 = WM / 'gdd/commands/w4.md'
STATUS = EV / 'github_status.txt'
MAINLOG = EV / 'main_log.txt'
POST = EV / 'post_merge_check.txt'
MACDIFF = EV / 'macfix_diff.txt'
ISSUE = EV / 'issue-5.md'
PR4 = EV / 'pr4_files.txt'
LOUT = EV / 'ledger-run/ledger_output_main_1468f11.md'
LJSONL = EV / 'ledger-run/asset-ledger.jsonl'

# B02
S13 = L(SKILL, 13)
MAKES = sub(S13, 'Generate PNG images', 'from text prompts.')
PAID = sub(S13, 'These are paid APIs', 'real money.')
assert MAKES == 'Generate PNG images (Gemini or xAI Grok) and GLB 3D models (Tripo3D) from text prompts.'
assert PAID == 'These are paid APIs — every call costs real money.'
# B03 / B04
OLD_REQ = [l[1:] for l in lines_of(MACDIFF) if l.startswith('-') and not l.startswith('---') and 'requirements' not in l]
assert OLD_REQ == ['onnxruntime-gpu', 'nvidia-cudnn-cu12==9.*'], OLD_REQ
NEW_REQ = LR(REQ, 8, 10)
assert NEW_REQ == ['onnxruntime-gpu; platform_system != "Darwin"', 'nvidia-cudnn-cu12==9.*; platform_system != "Darwin"',
                   'onnxruntime; platform_system == "Darwin"']
SETUP_MAC = next(l for l in lines_of(WM / 'setup.md') if l.startswith('On macOS the requirements file'))
assert '(CoreML-capable)' in SETUP_MAC
PR2 = L(STATUS, 6)
assert 'merged: True' in PR2 and 'merged_at: 2026-12-17' in PR2 and 'files: 2 · +5 −2' in PR2
PR2_SHOW = sub(PR2, 'merged_at', '+5 −2')
POSTL = lines_of(POST)
assert POSTL[4].endswith('-> exit 0') and 'CoreMLExecutionProvider' in POSTL[6]
assert POSTL[8].endswith('6/6 published') and POSTL[9].startswith('4. evidence/tests/test_edge_cases.py') and '19 checks passed' in POSTL[9]
assert POSTL[11] == 'Provider calls were simulated offline, as in the original tests; no paid credits used.'
# B05
W4_SRC = LR(W4, 27, 29)
assert W4_SRC[0].startswith('SOURCES AND LICENSES')
S107 = L(SKILL, 107)
APPENDS = sub(S107, 'Every call that saves a file', '`design/asset-ledger.jsonl`')
RECORD = sub(S107, "It is the project's only record", 'what was spent')
REC1 = lines_of(LJSONL)[0]
FIELDS = re.split(r'(?<=,) (?=")', REC1)
assert ' '.join(FIELDS) == REC1
KEY = lambda k: next(f for f in FIELDS if f.lstrip('{').startswith(f'"{k}"'))
FIELDS_SHOWN = [KEY(k) for k in ('time', 'path', 'provider', 'model', 'prompt', 'cost_cents')]
# B06
OUTL = lines_of(LOUT)
assert OUTL == lines_of(REEL.parent.parent / 'github/yeshwanth-b/2026-12-11-walker-asset-ledger/evidence/e2e-gdd/ledger_command_output.md')
TOTAL = OUTL[7]
assert TOTAL == 'Total spend: 51¢ across 5 paid calls'


def md_row(line):
    return [c.strip().strip('`') for c in line.strip().strip('|').split('|')]


HEAD = md_row(OUTL[0])
CROP = [HEAD.index(h) for h in ['Asset', 'Tool or model', 'Provider', 'License', 'Cost']]
OUT_ROWS = [[md_row(x)[i] for i in CROP] for x in OUTL[2:6]]
W4_LEDGER = LR(W4, 31, 32)
assert W4_LEDGER[0] == 'Rows for generated assets come from' and W4_LEDGER[1].endswith('never from memory;')
W4_SHIP = LR(W4, 33, 34)
assert W4_SHIP[0].endswith('UNKNOWN license →') and W4_SHIP[1] == '`design/decisions.md` with a deadline; it does not ship.'
LICENSE = sub(L(SKILL, 113), 'License reads', 'not the ledger.')
CMD_LEDGER = LR(AGP, 562, 567)
assert CMD_LEDGER[0] == 'def cmd_ledger(args):' and CMD_LEDGER[5] == '    print(ledger.render(ledger.read(path)))'
# B07
PR4L = lines_of(PR4)
PR4_STAT = PR4L[-1]
assert PR4_STAT == ' 7 files changed, 186 insertions(+), 9 deletions(-)'
PR4_NEW = [l for l in PR4L if l.startswith('A\t')]
assert PR4_NEW == ['A\tasset-gen/tools/ledger.py'] and not any('requirements' in l for l in PR4L)
PR4_GH = L(STATUS, 10)
assert 'merged_at: 2026-12-18' in PR4_GH and 'files: 7 · +186 −9' in PR4_GH and 'merge commit: 1468f11' in PR4_GH
PR4_SHOW = sub(PR4_GH, 'merged_at', '+186 −9')
assert L(MAINLOG, 2).startswith('1468f11 Merge pull request #4') and L(MAINLOG, 3).startswith('1f12c5c Merge pull request #2')
POST_NUMS = [2, 5, 9, 10]
POST_SHOWN = [POSTL[n - 1] for n in POST_NUMS]
# B09 - B12 (Issue #5, a proposal: not built)
IL = lines_of(ISSUE)
assert IL[0] == '# Issue #5: asset-gen: optional spend budget for paid generation calls'
assert 'state: open' in L(STATUS, 12)
DECIDES = sub(IL[8], 'the agent decides how many calls to make')
DECIDES = sub(DECIDES, 'the agent decides', 'how often to retry')
NOLIMIT = sub(IL[8], 'Since #4, every charge is recorded', 'nothing limits it.')
EXPORT = sub(IL[14], 'export ASSET_GEN_BUDGET_CENTS=200')
CHECK = sub(IL[16], 'Before each paid call', 'against the budget.')
REFUSED = sub(IL[17], 'If not, it is refused before any network call', 'nothing is written to the ledger')
REFUSE_MSG = sub(IL[18], 'Budget: this call costs', 'ASSET_GEN_BUDGET_CENTS.')
STOPS = sub(IL[20], 'when the budget is reached', 'works around the budget.')
BUDGET_LINE = sub(IL[19], 'Budget: 200¢', 'left 149¢')
CASE_HEAD = md_row(IL[22])
CASES = [md_row(IL[n]) for n in range(24, 30)]
assert CASE_HEAD == ['Case', 'Behaviour'] and CASES[0] == ['No budget set', 'Unchanged'] and CASES[1][0] == 'resume'
E2E = sub(IL[39], 'an end-to-end run where a fresh agent', 'stops and asks the user.')
OFFLINE = sub(IL[39], 'Offline with simulated providers, as for #4')
OFFLINE = sub(OFFLINE, 'Offline with simulated providers', 'as for #4')

code = lambda path, lines, at=None, **kw: dict(k='code', path=path, lines=lines, at=at, **kw)
text = lambda t, s='l', at=None, **kw: dict(k='text', t=t, s=s, at=at, **kw)
box = lambda t, at, **kw: dict(k='box', at=at, lines=[dict(t=t, bold=True, s='xl')], **kw)
dt = lambda c, d: {'c': c, 'dt': d}
gh = lambda t, at: dict(k='list', marks='none', items=[dict(t=t, logo='github', at=at)])


def board(tag, eyebrow, heading, pages, footer):
    return dict(skin='claude', tag=tag, eyebrow=eyebrow, heading=heading, bugText=HANDLE, pages=pages,
                footer=footer, footerMono=True, logos=LOGOS)


TABLE5 = lambda rows, at, rowAt, **kw: dict(k='table', head=[HEAD[i] for i in CROP], rows=rows, at=at, rowAt=rowAt,
                                           mono=[0, 1], weights=[0.25, 0.38, 0.13, 0.14, 0.10], fs=32, pTitle=0, pCols=[1, 2, 3, 4],
                                           pJoin=True, **kw)
CASE_T = lambda rows, at, rowAt: dict(k='table', head=CASE_HEAD, rows=rows, at=at, rowAt=rowAt, mono=[0], weights=[0.32, 0.68],
                                      pTitle=0, pCols=[1], pJoin=True)
THREE = lambda at: dict(k='cards', cols=3, items=[
    dict(n='1', title='Mac fix', body='easier to install', at=at[0]),
    dict(n='2', title='Asset ledger', body='easier to account for', at=at[1]),
    dict(n='3', title='Spend budget', body='safer to run', at=at[2])])

BEATS = [
 dict(id='B00', act='ASK', pattern='ClaudeComposerAsk', tail=1.0,
  props=dict(greeting='Ciao, Yeshwanth', topic=KICKER, segment='Walker · Update',
             command='What changed in Walker this week?',
             runningText='reading the Walker record…',
             output=['2 updates live.', '1 proposed.', "Here's what each one does."],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Claude composer: "Ciao, Yeshwanth"; the question typed; answer lines "2 updates live." "1 proposed." "Here\'s what each one does."'),

 dict(id='B01', act='BLUF', pattern='BrutalistHesitantWriter', lead=0.8, tail=1.5,
  props=dict(text='Mac fix → live.\nAsset ledger → live.\nSpend budget → proposed.',
             triggerWords='', replacementWords='', mistakeRate=0,
             fontSize=96, lineSpacing=1.3, charMs=26, hesitateWithin=1, hesitateBetween=8,
             seed='walker-update-2026-12-18', ink='#3D3929', accent='#D97757', bg='#FAF9F5', face='serif',
             align='center', brandLabel=HANDLE),
  show='the writer types three lines cleanly: "Mac fix → live." "Asset ledger → live." "Spend budget → proposed."'),

 dict(id='B02', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=['Walker lets', 'it writes the design', 'and generates the art', 'That art comes', 'Gemini', 'Grok and', 'Tripo three',
        "on the user's own", 'All three updates', 'easier to install', 'easier to account', 'and safer to run'],
  props=board('CONTEXT', 'Context', 'The AI agent builds the game.',
   pages=[dict(at=-1, blocks=[dict(k='flow', items=[dict(t='Walker', at=0), dict(t='AI agent', at=0),
                                                    dict(t='design document', at=1), dict(t='art', hot=True, at=2)])]),
          dict(at=3, blocks=[code('asset-gen/SKILL.md:13', [MAKES], at=3),
                             dict(k='row', weights=[1.25, 1], align='center', blocks=[
                                 dict(k='list', marks='none', items=[dict(t='Gemini · images', logo='gemini', at=4),
                                                                     dict(t='Grok · images', logo='grok', at=5),
                                                                     dict(t='Tripo3D · 3D models', logo='tripo3d', at=6)]),
                                 box("your own API keys", 7)])]),
          dict(at=8, blocks=[THREE([9, 10, 11])])],
   footer='asset-gen/SKILL.md · main 1468f11'),
  show='flow Walker → AI agent → design document → art; SKILL.md:13 (images from Gemini or xAI Grok, GLB from Tripo3D) with the three logos and "your own API keys"; then three cards: Mac fix · easier to install, Asset ledger · easier to account for, Spend budget · safer to run'),

 dict(id='B03', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=['Update one', 'requirements asked for', 'which a Mac', 'Now the requirements', 'Macs get', 'which runs on Apple',
        'and other machines'],
  props=board('LIVE', 'Update 1 · live', 'Update 1: the Mac install fix.',
   pages=[dict(at=-1, blocks=[dict(k='row', weights=[1.2, 1], align='center', blocks=[
              code('requirements.txt · before', OLD_REQ, at=1, hi=OLD_REQ, hiAt=2),
              dict(k='list', marks='none', items=[dict(t='NVIDIA GPU packages', logo='nvidia', at=1),
                                                  dict(t="a Mac can't install them", logo='apple', at=2)])])]),
          dict(at=3, blocks=[code('asset-gen/tools/requirements.txt:8-10 · main 1468f11', NEW_REQ, at=3, start=8,
                                  mk=[dict(s='platform_system == "Darwin"', line=2, at=4)]),
                             dict(k='list', marks='none', items=[dict(t='Mac → standard `onnxruntime`', logo='onnxruntime', at=4),
                                                                 dict(t='runs on Apple Core ML', logo='apple', at=5),
                                                                 dict(t='others → GPU packages', logo='nvidia', at=6)])])],
   footer='macfix_diff.txt · requirements.txt · main 1468f11'),
  show='before: onnxruntime-gpu and nvidia-cudnn-cu12==9.* (red) beside the NVIDIA and Apple marks; after: requirements.txt:8-10 on main with the Darwin line lit; Mac → onnxruntime (Core ML), others → GPU packages'),

 dict(id='B04', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=['two files', 'It was merged', 'on a fresh Mac', 'install complete', 'Core M L available'],
  props=board('LIVE', 'Update 1 · live', 'Merged 17 Dec. Installs on a Mac.',
   pages=[dict(at=-1, blocks=[dict(k='stats', items=[dict(n='2', label='files', at=0), dict(n='+5 −2', label='lines', at=0)]),
                              gh('PR #2 · merged into main · 17 Dec', 1),
                              code('evidence/github_status.txt:6', [PR2_SHOW], at=1, start=6)]),
          dict(at=2, blocks=[code('evidence/post_merge_check.txt', [POSTL[2], POSTL[4], POSTL[6]], at=2, nums=[3, 5, 7],
                                  lineAt=[2, 3, 4], mk=[dict(s='exit 0', line=1, at=3), dict(s='CoreMLExecutionProvider', line=2, at=4)]),
                             box('Mac install ✓ · Core ML available', 4)])],
   footer='evidence/github_status.txt · post_merge_check.txt'),
  show='2 files, +5 −2; PR #2 merged 17 Dec (github_status.txt:6); post_merge_check.txt lines 3, 5, 7: fresh venv, install exit 0, CoreMLExecutionProvider; "Mac install ✓ · Core ML available"'),

 dict(id='B05', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['Update two', "Walker's design document", 'where it came from', 'the model', 'the provider', 'the license', 'and the cost',
        'The generator knew', 'but kept none', 'Now every call', 'writes one line', 'in the design folder'],
  props=board('LIVE', 'Update 2 · live', 'Update 2: the asset ledger.',
   pages=[dict(at=-1, blocks=[code('gdd/commands/w4.md:27-29', W4_SRC, at=1, start=27,
                                   mk=[dict(s='source', line=1, at=2), dict(s='tool or model', line=1, at=3),
                                       dict(s='author or provider', line=2, at=4), dict(s='license or terms', line=2, at=5)]),
                              box('asset-gen knew all of it · and kept none', 7)]),
          dict(at=9, blocks=[code('asset-gen/SKILL.md:107', [APPENDS], at=9, mk=[dict(s='one JSON line', at=10),
                                                                              dict(s='design/asset-ledger.jsonl', at=11)]),
                             code('design/asset-ledger.jsonl · line 1 (test ledger) · 6 of its fields', FIELDS_SHOWN, at=10,
                                  lineAt=[dt(10, 0.25 * i) for i in range(6)], mk=[dict(s='"cost_cents"', line=5, at=dt(10, 1.5))])])],
   footer='gdd/commands/w4.md · asset-gen/SKILL.md · main 1468f11'),
  show='w4.md:27-29, the GDD\'s sources-and-licenses row (source, tool or model, provider, license lit as named); "asset-gen knew all of it · and kept none"; then SKILL.md:107 (every call that saves a file or spends money appends one JSON line to design/asset-ledger.jsonl) and six fields of a real ledger line'),

 dict(id='B06', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['One free command', 'turns that file', 'and the total spend', 'The art step', 'instead of from memory', 'and every license',
        'until a person'],
  props=board('LIVE', 'Update 2 · live', 'One free command: sources + spend.',
   pages=[dict(at=-1, blocks=[dict(k='term', title='evidence/ledger-run · main 1468f11', at=0,
                                   lines=[dict(t='$ python3 asset_gen.py ledger', kind='cmd', at=0)]),
                              TABLE5(OUT_ROWS, 1, [dt(1, 0.3 * i) for i in range(4)])]),
          dict(at=2, blocks=[dict(k='stats', items=[dict(n='51¢', label='total spend', at=2)]),
                             code('evidence/ledger-run/ledger_output_main_1468f11.md:8', [TOTAL], at=2, start=8, mk=[dict(s='51¢', at=2)])]),
          dict(at=3, blocks=[code('gdd/commands/w4.md:31-32', W4_LEDGER, at=3, start=31, mk=[dict(s='never from memory', line=1, at=4)]),
                             code('asset-gen/SKILL.md:113', [LICENSE], at=5, mk=[dict(s='a person confirms', at=6)]),
                             box('License: confirmed by a person.', 6)])],
   footer='evidence/ledger-run · w4.md · SKILL.md'),
  show='$ python3 asset_gen.py ledger on main: the 4 table rows (Asset · Tool or model · Provider · License · Cost) and "Total spend: 51¢ across 5 paid calls"; then w4.md:31-32 (rows come from asset_gen.py ledger, never from memory), SKILL.md:113 (License reads UNKNOWN until a person confirms); "License: confirmed by a person."'),

 dict(id='B07', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['It was merged', 'seven files', 'one of them new', 'and no new', 'After the merge', 'nineteen of', 'six of six', 'and a clean Mac'],
  props=board('LIVE', 'Update 2 · live', 'Merged 18 Dec. Checked again on main.',
   pages=[dict(at=-1, blocks=[gh('PR #4 · merged into main · 18 Dec', 0),
                              dict(k='stats', items=[dict(n='7', label='files · +186 −9', at=1),
                                                     dict(n='1', label='new · `ledger.py`', at=2),
                                                     dict(n='0', label='new dependencies', at=3)]),
                              code('evidence/github_status.txt:10', [PR4_SHOW], at=1, start=10)]),
          dict(at=4, blocks=[code('evidence/post_merge_check.txt:2', [POSTL[1]], at=4, start=2),
                             dict(k='stats', items=[dict(n='19/19', label='edge cases · `19 checks passed`', at=5),
                                                    dict(n='6/6', label='publish targets · `6/6 published`', at=6),
                                                    dict(n='✓', label='Mac install · `exit 0`', at=7)])])],
   footer='github_status · pr4_files · post_merge_check'),
  show='PR #4 merged 18 Dec; 7 files (+186 −9), 1 new (ledger.py), 0 new dependencies; then post_merge_check.txt lines 2, 5, 9, 10 with 19 checks passed, 6/6 published and exit 0 lit; 19/19 · 6/6 · ✓'),

 dict(id='B08', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['Why it matters', 'permanent record', 'The design document copies', 'And before anything ships'],
  props=board('LIVE', 'Update 2 · why it matters', 'This is why it matters.',
   pages=[dict(at=-1, blocks=[dict(k='cards', cols=3, items=[
       dict(n='1', title='Every asset → a receipt', path='SKILL.md:107', body=RECORD, at=1),
       dict(n='2', title='Real sources', path='w4.md:31-32', body='Rows for generated assets come from … `asset_gen.py ledger`, never from memory', at=2),
       dict(n='3', title='License checked before shipping', path='w4.md:33-34',
            body='UNKNOWN license → `design/decisions.md` with a deadline; it does not ship.', at=3)])])],
   footer='asset-gen/SKILL.md · gdd/commands/w4.md · main 1468f11'),
  show='three cards: Every asset → a receipt (SKILL.md:107, "the project\'s only record of where each generated asset came from and what was spent"); Real sources (w4.md:31-32); License checked before shipping (w4.md:33-34, "UNKNOWN license → design/decisions.md with a deadline; it does not ship.")'),

 dict(id='B09', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['Update three', "Walker's own guide", 'and the agent decides', 'The ledger now records', 'but nothing set', 'This update adds'],
  props=board('PROPOSED', 'Update 3 · proposed', 'Update 3: a spend budget.',
   pages=[dict(at=-1, blocks=[gh('Issue #5 · opened 18 Dec · open', 0),
                              code('asset-gen/SKILL.md:13', [PAID], at=1, mk=[dict(s='every call costs real money', at=1)]),
                              code('issue-5.md:9', [DECIDES], at=2)]),
          dict(at=3, blocks=[code('issue-5.md:9', [NOLIMIT], at=3, mk=[dict(s='nothing limits it.', at=4)]),
                             dict(k='flow', items=[dict(t='recorded', at=3), dict(t='now limited', hot=True, at=5)])])],
   footer='evidence/issue-5.md · asset-gen/SKILL.md:13'),
  show='Issue #5 (open); SKILL.md:13 "These are paid APIs — every call costs real money."; issue line 9: the agent decides how many calls to make and how often to retry; then "Since #4, every charge is recorded in design/asset-ledger.jsonl, but nothing limits it."; recorded → now limited'),

 dict(id='B10', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=["Here's how", 'The person sets', 'Before every paid', 'the money already spent', 'plus the price', 'If it fits', "If it doesn't",
        'and the agent stops'],
  props=board('PROPOSED', 'Update 3 · proposed', 'A check before every paid call.',
   pages=[dict(at=-1, blocks=[code('issue-5.md:15 · next to the API keys', [EXPORT], at=1),
                              code('issue-5.md:17', [CHECK], at=2, mk=[dict(s="spent-so-far (the ledger's total)", at=3),
                                                                     dict(s="plus this call's price", at=4)]),
                              box('spent + this call ≤ budget → run', 5)]),
          dict(at=6, blocks=[code('issue-5.md:18-19', [REFUSED, REFUSE_MSG], at=6, lineAt=[6, dt(6, 1.2)]),
                             code('issue-5.md:21', [STOPS], at=7, mk=[dict(s='the agent stops and asks the user', at=7)]),
                             box('else → refused · stop and ask', 7)])],
   footer='evidence/issue-5.md · a proposal: not built yet'),
  show='export ASSET_GEN_BUDGET_CENTS=200; issue line 17 (spent-so-far plus this call\'s price against the budget); "spent + this call ≤ budget → run"; then the refusal and its message, line 21 (the agent stops and asks the user); "else → refused · stop and ask"'),

 dict(id='B11', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=["It's optional", 'With no budget', 'Resuming a job', 'And the ledger command'],
  props=board('PROPOSED', 'Update 3 · proposed', 'Optional. Resume stays free.',
   pages=[dict(at=-1, blocks=[CASE_T(CASES, 1, [1, 2, dt(2, 1.0), dt(2, 1.3), dt(2, 1.6), dt(2, 1.9)]),
                              code('issue-5.md:20 · the ledger command, proposed', [BUDGET_LINE], at=3)])],
   footer='evidence/issue-5.md:23-30'),
  show='the issue\'s case table: No budget set → Unchanged; resume → Always allowed (free; completes work already paid for); rig, video, exactly at the limit, invalid value; then the proposed ledger line "Budget: 200¢ · spent 51¢ · left 149¢"'),

 dict(id='B12', act='BODY', pattern='WalkerBoard', tail=3.0,
  cues=['Next, I build', 'and test it offline', 'That includes', 'which passes'],
  props=board('NEXT', 'Next', 'Next: build it, test it offline.',
   pages=[dict(at=-1, blocks=[dict(k='flow', items=[dict(t='Build', at=0), dict(t='Test offline', at=1),
                                                    dict(t='Fresh agent stops and asks', at=2), dict(t='PR', at=3)]),
                              code('issue-5.md:40', [OFFLINE], at=1),
                              code('issue-5.md:40', [E2E], at=2, mk=[dict(s='stops and asks the user', at=3)]),
                              gh('Issue #5 · nikbearbrown/walker', 0)])],
   footer='evidence/issue-5.md · Testing'),
  show='Build → Test offline → Fresh agent stops and asks → PR; issue line 40: "Offline with simulated providers, as for #4" and the end-to-end run that passes if the agent stops and asks the user; Issue #5 with the GitHub mark'),

 dict(id='B13', act='VERDICT', pattern='ClaudeVerdictArtifact', tail=1.4,
  props=dict(artifactTitle='Recap', artifactHeading='Two updates live, a third proposed', brandLabel=HANDLE,
             artifactLines=['Installs on a Mac ✓', 'Receipt per asset ✓', 'Total spend in one command ✓',
                            'Spend budget → proposed (Issue #5)']),
  show='recap page: installs on a Mac ✓; receipt per asset ✓; total spend in one command ✓; spend budget → proposed (Issue #5)'),

 dict(id='B14', act='HANDOFF', pattern='ClaudeComposerAsk', tail=1.0,
  props=dict(greeting='Your turn.', topic=KICKER, segment='Check Your Spend',
             command=YOUR_TURN,
             runningText='paste this into Claude…',
             output=['Every number points back to a ledger line.', 'Nothing is generated past the budget.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Your Turn composer types the ledger-and-budget prompt; two "look for" lines'),

 dict(id='B15', act='OUTRO', pattern='ChannelTitleOutro', tail=1.0,
  props=dict(title='Walker Update:\nTwo Updates Live,\na Third Proposed', handle=HANDLE, handleStyle='serif', gap=400, gapP=700),
  show='title-restate outro with @HumanitariansAI in the Claude serif'),
]


# ── 9:16 layouts ─────────────────────────────────────────────────────────────
# Portrait mono runs at the 68 px floor (~22 characters a row), so each page holds one or two blocks.
LH_P = 68 * 1.3
scroll = lambda rows, a, b: dict(vh=400, vhP=rows * LH_P, a=a, b=b)
PORTRAIT = {
 'B02': ('The agent builds it.', 'SKILL.md · main 1468f11', [
   dict(at=-1, blocks=[dict(k='flow', items=[dict(t='Walker', at=0), dict(t='AI agent', at=0),
                                             dict(t='design document', at=1), dict(t='art', hot=True, at=2)])]),
   dict(at=3, blocks=[code('asset-gen/SKILL.md:13', [MAKES], at=3)]),
   dict(at=4, blocks=[dict(k='list', marks='none', items=[dict(t='Gemini', logo='gemini', at=4), dict(t='Grok', logo='grok', at=5),
                                                          dict(t='Tripo3D', logo='tripo3d', at=6)]),
                      box('your own API keys', 7)]),
   dict(at=8, blocks=[THREE([8, 10, 11])])]),
 'B03': ('Update 1: Mac fix.', 'requirements.txt', [
   dict(at=-1, blocks=[code('requirements.txt · before', OLD_REQ, at=1, hi=OLD_REQ, hiAt=2),
                       dict(k='list', marks='none', items=[dict(t='NVIDIA GPU packages', logo='nvidia', at=1),
                                                           dict(t="a Mac can't install them", logo='apple', at=2)])]),
   dict(at=3, blocks=[code('requirements.txt:8-10 · main', NEW_REQ, at=3, start=8,
                           mk=[dict(s='platform_system == "Darwin"', line=2, at=4)])]),
   dict(at=4, blocks=[dict(k='list', marks='none', items=[dict(t='Mac → `onnxruntime`', logo='onnxruntime', at=4),
                                                          dict(t='runs on Core ML', logo='apple', at=5),
                                                          dict(t='others → GPU packages', logo='nvidia', at=6)])])]),
 'B04': ('Merged 17 Dec.', 'github_status · post_merge', [
   dict(at=-1, blocks=[dict(k='stats', items=[dict(n='2', label='files', at=0), dict(n='+5 −2', label='lines', at=0)]),
                       gh('PR #2 · merged 17 Dec', 1)]),
   dict(at=2, blocks=[code('post_merge_check.txt:5', [POSTL[4]], at=2, start=5, mk=[dict(s='exit 0', at=3)])]),
   dict(at=4, blocks=[code('post_merge_check.txt:7', [POSTL[6]], at=4, start=7, mk=[dict(s='CoreMLExecutionProvider', at=4)]),
                      box('Mac install ✓', dt(4, 0.6))])]),
 'B05': ('Update 2: the ledger.', 'w4.md · SKILL.md', [
   dict(at=-1, blocks=[code('gdd/commands/w4.md:27-29', W4_SRC, at=1, start=27, scroll=scroll(9, 1, 5),
                            mk=[dict(s='source', line=1, at=2), dict(s='tool or model', line=1, at=3),
                                dict(s='author or provider', line=2, at=4), dict(s='license or terms', line=2, at=5)])]),
   dict(at=7, blocks=[box('asset-gen knew it all · kept none', 7)]),
   dict(at=9, blocks=[code('asset-gen/SKILL.md:107', [APPENDS], at=9, mk=[dict(s='one JSON line', at=10),
                                                                       dict(s='design/asset-ledger.jsonl', at=11)])]),
   dict(at=dt(11, 0.8), blocks=[code('asset-ledger.jsonl · line 1', FIELDS_SHOWN[:3], at=dt(11, 0.8))])]),
 'B06': ('One free command.', 'ledger-run · main 1468f11', [
   dict(at=-1, blocks=[dict(k='term', title='ledger-run · main', at=0, lines=[dict(t='$ python3 asset_gen.py ledger', kind='cmd', at=0)]),
                       TABLE5(OUT_ROWS[:2], 1, [1, dt(1, 0.4)])]),
   dict(at=dt(1, 1.6), blocks=[TABLE5(OUT_ROWS[2:], dt(1, 1.6), [dt(1, 1.6), dt(1, 2.0)])]),
   dict(at=2, blocks=[code('ledger output:8', [TOTAL], at=2, start=8, mk=[dict(s='51¢', at=2)])]),
   dict(at=3, blocks=[code('gdd/commands/w4.md:31-32', W4_LEDGER, at=3, start=31, mk=[dict(s='never from memory', line=1, at=4)])]),
   dict(at=5, blocks=[code('asset-gen/SKILL.md:113', [LICENSE], at=5, mk=[dict(s='a person confirms', at=6)])])]),
 'B07': ('Merged 18 Dec.', 'pr4_files · post_merge', [
   dict(at=-1, blocks=[gh('PR #4 · merged 18 Dec', 0),
                       dict(k='stats', items=[dict(n='7', label='files · +186 −9', at=1), dict(n='1', label='new · `ledger.py`', at=2),
                                              dict(n='0', label='new dependencies', at=3)])]),
   dict(at=5, blocks=[dict(k='stats', items=[dict(n='19/19', label='edge cases', at=5), dict(n='6/6', label='publish targets', at=6),
                                             dict(n='✓', label='Mac install', at=7)])])]),
 'B08': ('This is why.', 'SKILL.md · w4.md', [
   dict(at=-1, blocks=[dict(k='cards', items=[
       dict(n='1', title='Every asset: a receipt', body='where it came from, what it cost', at=1),
       dict(n='2', title='Real sources', body='never from memory', at=2),
       dict(n='3', title='License before shipping', body='UNKNOWN license: it does not ship', at=3)])])]),
 'B09': ('Update 3: a budget.', 'issue-5.md · SKILL.md:13', [
   dict(at=-1, blocks=[gh('Issue #5 · open', 0), code('asset-gen/SKILL.md:13', [PAID], at=1, mk=[dict(s='every call costs real money', at=1)])]),
   dict(at=2, blocks=[code('issue-5.md:9', [DECIDES], at=2)]),
   dict(at=3, blocks=[code('issue-5.md:9', [NOLIMIT], at=3, mk=[dict(s='nothing limits it.', at=4)])]),
   dict(at=5, blocks=[dict(k='flow', items=[dict(t='recorded', at=5), dict(t='now limited', hot=True, at=5)])])]),
 'B10': ('Check before paying.', 'issue-5.md · not built yet', [
   dict(at=-1, blocks=[code('issue-5.md:15', [EXPORT], at=1)]),
   dict(at=2, blocks=[code('issue-5.md:17', [CHECK], at=2, mk=[dict(s="spent-so-far (the ledger's total)", at=3),
                                                              dict(s="plus this call's price", at=4)])]),
   dict(at=5, blocks=[box('spent + this call ≤ budget → run', 5)]),
   dict(at=6, blocks=[code('issue-5.md:19', [REFUSE_MSG], at=6)]),
   dict(at=7, blocks=[code('issue-5.md:21', [STOPS], at=7, mk=[dict(s='the agent stops and asks the user', at=7)])])]),
 'B11': ('Optional.', 'issue-5.md:20-30', [
   dict(at=-1, blocks=[CASE_T(CASES[:2], 1, [1, 2])]),
   dict(at=3, blocks=[code('issue-5.md:20 · proposed', [BUDGET_LINE], at=3)])]),
 'B12': ('Next: build + test.', 'issue-5.md · Testing', [
   dict(at=-1, blocks=[dict(k='flow', items=[dict(t='Build', at=0), dict(t='Test offline', at=1),
                                             dict(t='Fresh agent stops and asks', at=dt(1, 0.8)), dict(t='PR', at=dt(1, 1.6))])]),
   dict(at=2, blocks=[code('issue-5.md:40', [E2E], at=2, mk=[dict(s='stops and asks the user', at=3)])])]),
}

PORTRAIT_EYEBROW = {'B02': 'Context', 'B03': 'Live', 'B04': 'Live', 'B05': 'Live', 'B06': 'Live', 'B07': 'Live', 'B08': 'Live',
                    'B09': 'Proposed', 'B10': 'Proposed', 'B11': 'Proposed', 'B12': 'Next'}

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
        for s in visible_strings(props):
            for w in BANNED:
                if re.search(rf'\b{w}', s, flags=re.I):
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
        'pronounce': {'Yeshwanth': 'jˈɛʃwənθ', 'Ciao': 'ʧˈaʊ', 'onnxruntime': 'ˈɒnɪks ɹˈʌntaɪm'},
        'audience': 'Walker maintainers, Humanitarians AI fellows and students: a contribution update, evidence first',
        'source': ('F/script.md (narration); evidence/ (GitHub status, merge log, post-merge check, Mac-fix diff, Issue #5); '
                   'evidence/walker-1468f11/ (nikbearbrown/walker main 1468f11, via git show); evidence/ledger-run/'),
        'format_reference': 'same spine as claude-hai-walker-asset-ledger',
        'note': ('Every on-screen record is read from the evidence snapshot by make_sheet.py and asserted. Updates 1 and 2 '
                 'are merged into Walker main; update 3 is an open issue (a proposal, not built). Provider calls in the tests '
                 'were simulated offline; no paid credits used. No paid calls, no upload.'),
        'tags': ['Walker', 'asset ledger', 'spend budget', 'macOS', 'onnxruntime', 'provenance', 'Kokoro'],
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
