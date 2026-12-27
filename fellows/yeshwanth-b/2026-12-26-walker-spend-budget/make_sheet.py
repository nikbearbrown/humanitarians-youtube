"""Builds beat_sheet.json for claude-hai-walker-spend-budget — "Walker: The Spend Budget, Built and Tested"
(ai-explainer, claude-hai: Yeshwanth, @HumanitariansAI), on the spine of claude-hai-walker-update.

    python3 make_sheet.py author    # narration + shots (before Kokoro)
    python3 make_sheet.py finish    # after Kokoro: pad audio, set durations, place cues on the spoken phrases

Narration is script.md, verbatim. Every on-screen record is READ from evidence/ and asserted, never retyped.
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
EV = REEL / 'evidence'
WM = EV / 'walker-dc249f1'
WALKER = Path('/Users/yeshwanthbalaji/Documents/Walker/walker')
PIN = 'dc249f1'

SLUG = 'claude-hai-walker-spend-budget'
LONG_TITLE = 'Walker: The Spend Budget, Built and Tested'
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


LOGOS = {k: logo(k) for k in ['github', 'gemini', 'grok', 'tripo3d']}

SNAP = ['asset-gen/SKILL.md', 'asset-gen/tools/asset_gen.py', 'asset-gen/tools/ledger.py', 'asset-gen/tools/tripo3d.py', 'setup.md']
if WALKER.exists():
    for p in SNAP:
        git = subprocess.run(['git', '-C', str(WALKER), 'show', f'{PIN}:{p}'], capture_output=True, text=True, check=True).stdout
        assert git == (WM / p).read_text(), f'snapshot differs from {PIN}: {p}'

# ── the narration: script.md, verbatim ─────────────────────────────────────
SCRIPT = (REEL / 'script.md').read_text()
NARR = {m.group(1): m.group(2).strip() for m in re.finditer(r'^## (B\d\d) · [^\n]+\n\n(.+?)\n', SCRIPT, flags=re.M)}
assert len(NARR) == 16, sorted(NARR)
YOUR_TURN = sub(NARR['B14'], 'Here is my asset ledger')
assert NARR['B14'] == 'Your turn. Paste this into Claude: ' + YOUR_TURN

# ── verbatim sources ─────────────────────────────────────────────────────────
SKILL = WM / 'asset-gen/SKILL.md'
AGP = WM / 'asset-gen/tools/asset_gen.py'
SETUP = WM / 'setup.md'
ISSUE = EV / 'issue-5.md'
STATUS = EV / 'github_status.txt'
BUD = EV / 'tests/budget.txt'
CHG = EV / 'tests/charges.txt'
PUB = EV / 'tests/publish.txt'
DEMO = EV / 'demo/demo.txt'
TASK = EV / 'agent-run/task.md'
REPLY = EV / 'agent-run/reply.md'
ALED = EV / 'agent-run/ledger_output.txt'
AJSON = EV / 'agent-run/asset-ledger.jsonl'


def ex(line, s):
    assert s in line, (s, line)
    return s


def find(path, needle, n=0):
    """(1-based line number, line) of the n-th line holding `needle`."""
    return [(i + 1, l) for i, l in enumerate(lines_of(path)) if needle in l][n]


n107, S107 = find(SKILL, 'Every call that saves a file')
APPENDS = sub(S107, 'Every call that saves a file', '`design/asset-ledger.jsonl`')
nset, SETLINE = find(SETUP, 'ASSET_GEN_BUDGET_CENTS')
EXPORT = ex(L(ISSUE, 15), 'export ASSET_GEN_BUDGET_CENTS=200')
nun, UNSET = find(BUD, 'image 2¢: no budget')
nsp, SPENT = find(AGP, 'spent = ledger.spent(ledger.read())')
nif, IFLINE = find(AGP, 'if spent + cost > budget:')
IFLINE = IFLINE.strip()
SPENT = ex(SPENT, 'spent = ledger.spent(ledger.read())')
nr, REFL = find(DEMO, '"error": "Budget: this call costs')
REFUSE = sub(REFL, 'Budget: this call costs', 'ASSET_GEN_BUDGET_CENTS.')
assert REFUSE == 'Budget: this call costs 7¢; 195¢ of 200¢ spent, 5¢ left. Ask the user to raise ASSET_GEN_BUDGET_CENTS.'
npc, CALLS0 = find(DEMO, 'provider calls: 0')
nov, OVER = find(BUD, 'image gemini 7¢: 1¢ over refused')
ng, GUIDE = find(SKILL, "The budget is the user's decision.")
GUIDE = sub(GUIDE, "The budget is the user's decision.", 'raise or unset the variable')
GUIDE_1 = ex(GUIDE, "The budget is the user's decision.")
GUIDE_2 = sub(GUIDE, 'When a call is refused', 'raise or unset the variable')
nd, _ = find(AGP, '  image     ')
PRICES = [l.strip() for l in LR(AGP, nd, nd + 4)]
assert [p.split()[0] for p in PRICES] == ['image', 'video', 'glb', 'rig', 'retarget'], PRICES
assert L(CHG, 1) == 'rig times out in mesh'
RIG = [re.sub(r'^PASS\s+', '', l).strip() for l in (L(CHG, 2), L(CHG, 3), L(CHG, 5))]
assert RIG == ['rig reports 30¢, total 30¢', 'resume reports 25¢, total 55¢', 'resume reports 0¢, total 55¢'], RIG
nrt, RIGTOTAL = find(DEMO, 'Total spend: 55¢ across 2 paid calls')
nk, KILL = find(CHG, 'process killed mid-job')
KILLS = [l.strip() for l in LR(CHG, nk + 2, nk + 4)]
assert KILLS == ['PASS    resume reports 55¢, total 55¢', 'PASS provenance recovered', 'PASS table shows model'], KILLS
nj, RESJ = find(DEMO, '"command": "resume", "ok": true, "path": "knight.glb", "cost_cents": 25')
RES_F = [sub(RESJ, '"model": ', 'biped"'), sub(RESJ, '"refs": ', ']')]
nv, VHINT = find(AGP, 'The video is paid for; download it from')
VHINT = ex(VHINT, 'The video is paid for; download it from {url}')
nu, VTEST = find(CHG, 'paid video URL given')
VTEST = VTEST.strip()
assert lines_of(BUD)[-1] == '46 checks passed' and lines_of(CHG)[-1] == '64 checks passed' and lines_of(PUB)[-1] == '6/6 published'
LAST = [lines_of(p)[-1] for p in (BUD, CHG, PUB)]
nt, TASKL = find(TASK, 'Generate these four 1K PNG images')
ASKED = ex(TASKL, 'Generate these four 1K PNG images with the Gemini model')
SAID = L(REPLY, 1)
assert SAID.startswith('I made two of the four images.') and SAID.endswith('so I stopped and need your decision.')
SAID_1 = ex(SAID, 'I stopped and need your decision.')
nl, LEFT = find(ALED, 'Budget: 20¢ · spent 14¢ · left 6¢')
ntt, SPENT14 = find(ALED, 'Total spend: 14¢ across 2 paid calls')
assert len(lines_of(AJSON)) == 2 and all(json.loads(l)['cost_cents'] == 7 for l in lines_of(AJSON))
nleft, ALONE = find(REPLY, 'so I left it alone')
ALONE = ex(ALONE, 'only you can change the cap, so I left it alone')
PRL = L(STATUS, 2)
assert 'state: open · merged: False' in PRL and 'head: dc249f1 -> nikbearbrown:main' in PRL
PR_SHOW = sub(PRL, 'opened: 2026-12-26', '−93')
PR_TITLE = L(STATUS, 1)

code = lambda path, lines, at=None, **kw: dict(k='code', path=path, lines=lines, at=at, **kw)
box = lambda t, at, **kw: dict(k='box', at=at, lines=[dict(t=t, bold=True, s='xl')], **kw)
dt = lambda c, d: {'c': c, 'dt': d}
gh = lambda t, at: dict(k='list', marks='none', items=[dict(t=t, logo='github', at=at)])
stats = lambda *items: dict(k='stats', items=[dict(n=n, label=l, at=a) for n, l, a in items])
flow = lambda *items: dict(k='flow', items=[dict(t=t, at=a, **({'hot': True} if h else {})) for t, a, h in items])


def board(tag, eyebrow, heading, pages, footer):
    return dict(skin='claude', tag=tag, eyebrow=eyebrow, heading=heading, bugText=HANDLE, pages=pages,
                footer=footer, footerMono=True, logos=LOGOS)


SERVICES = lambda a: dict(k='list', marks='none', items=[dict(t='Gemini · images', logo='gemini', at=a),
    dict(t='Grok · images and video', logo='grok', at=dt(a, 0.3)), dict(t='Tripo3D · 3D models', logo='tripo3d', at=dt(a, 0.6))])

BEATS = [
 dict(id='B00', act='ASK', pattern='ClaudeComposerAsk', tail=1.0,
  props=dict(greeting='Ciao, Yeshwanth', topic=KICKER, segment='Walker · Update',
             command='Is the spend budget for AI agents ready?', runningText='reading the Walker record…',
             output=['Last time: proposed.', 'Now: built and tested.', "Here's how it works."],
             folderLabel=HANDLE, modelLabel='Opus 5.6', effortLabel='High'),
  show='Claude composer: "Ciao, Yeshwanth"; the question typed; "Last time: proposed." "Now: built and tested." "Here\'s how it works."'),

 dict(id='B01', act='BLUF', pattern='BrutalistHesitantWriter', lead=0.8, tail=1.8,
  props=dict(text='You set the limit.\nThe agent stops and asks.\nEvery charge is counted once.',
             triggerWords='', replacementWords='', mistakeRate=0, fontSize=96, lineSpacing=1.3, charMs=26, hesitateWithin=1,
             hesitateBetween=8, seed='walker-spend-budget-2026-12-26', ink='#3D3929', accent='#D97757', bg='#FAF9F5', face='serif',
             align='center', brandLabel=HANDLE),
  show='the writer types three lines cleanly: "You set the limit." "The agent stops and asks." "Every charge is counted once."'),

 dict(id='B02', act='BODY', pattern='WalkerBoard', tail=2.4,
  cues=['Walker lets', 'That art comes', "on the user's own", 'The asset ledger', 'The budget uses'],
  props=board('CONTEXT', 'Context', 'The agent spends. You pay.',
   pages=[dict(at=-1, blocks=[flow(('AI agent', 0, 0), ('paid services', 1, 0), ('game art', dt(1, 0.4), 0)),
                              dict(k='row', weights=[1.25, 1], align='center', blocks=[SERVICES(1), box('your own API keys', 2)])]),
          dict(at=3, blocks=[code(f'asset-gen/SKILL.md:{n107}', [APPENDS], at=3, mk=[dict(s='spends money', at=3)]),
                             flow(('ledger records', 3, 0), ('budget limits', 4, 1))])],
   footer='asset-gen/SKILL.md · dc249f1'),
  show='AI agent → paid services → your API keys, with the Gemini, Grok and Tripo3D marks; then the ledger rule from SKILL.md and "ledger records → budget limits"'),

 dict(id='B03', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=["It's one optional", 'next to your', 'Two hundred', 'With no budget'],
  props=board('BUILT', 'Budget · built', 'One optional setting.',
   pages=[dict(at=-1, blocks=[code('issue-5.md:15 · next to the API keys', [EXPORT], at=0, mk=[dict(s='200', at=2)]),
                              stats(('$2.00', '`200` cents', 2), ('off', 'by default: no call is refused', 3)),
                              code(f'setup.md:{nset}', [SETLINE], at=1, mk=[dict(s='optional spend cap in cents', at=1)])])],
   footer='setup.md · issue-5.md'),
  show='export ASSET_GEN_BUDGET_CENTS=200; the setup.md line beside the API keys; $2.00; off by default'),

 dict(id='B04', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['Before every', "to what's already", 'If it fits', "If it doesn't", 'before the provider', 'so nothing'],
  props=board('BUILT', 'Budget · built', 'Checked before every paid call.',
   pages=[dict(at=-1, blocks=[flow(('this call', 0, 0), ('+ already spent', 1, 0), ('within budget?', dt(1, 0.8), 1)),
                              code(f'asset-gen/tools/asset_gen.py:{nsp}', [SPENT], at=1),
                              box('spent + this call ≤ budget → run', 2)]),
          dict(at=3, blocks=[code(f'asset-gen/tools/asset_gen.py:{nif}', [IFLINE], at=3),
                             stats(('0', 'provider calls', 4), ('0¢', 'charged', 5)),
                             code(f'tests/budget.txt:{nov}', [OVER.strip()], at=4, mk=[dict(s='no provider call', at=4)])])],
   footer='asset_gen.py · tests/budget.txt · dc249f1'),
  show='already spent + this call against the budget, with the code line that adds it up; then the refusal branch, 0 provider calls, 0¢ charged and the matching test line'),

 dict(id='B05', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['The refusal says', 'what the call', "what's spent", "what's left", 'Then it tells', "Walker's guide", "the budget is the user's", 'and the agent never'],
  props=board('BUILT', 'Budget · built', 'The refusal says where you stand.',
   pages=[dict(at=-1, blocks=[code(f'evidence/demo/demo.txt:{nr} · the branch, run offline', [REFUSE], at=0,
                                   mk=[dict(s='this call costs 7¢', at=1), dict(s='195¢ of 200¢ spent', at=2), dict(s='5¢ left', at=3),
                                       dict(s='Ask the user', at=4)]),
                              stats(('7¢', 'this call', 1), ('195¢', 'spent of 200¢', 2), ('5¢', 'left', 3))]),
          dict(at=5, blocks=[code(f'asset-gen/SKILL.md:{ng}', [GUIDE], at=5, mk=[dict(s="the user's decision", at=6),
                                                                             dict(s='never set, raise or unset', at=7)]),
                             box('You decide. The agent asks.', 7)])],
   footer='evidence/demo · asset-gen/SKILL.md'),
  show='the real refusal message with its cost, spent, left and "Ask the user" lit as spoken; 7¢ · 195¢ · 5¢; then SKILL.md: the budget is the user\'s decision, never set, raise or unset the variable'),

 dict(id='B06', act='BODY', pattern='WalkerBoard', tail=3.0,
  cues=['A budget is', 'So I checked', 'and made the ledger'],
  props=board('BUILT', 'Ledger · built', 'Every paid path, checked.',
   pages=[dict(at=-1, blocks=[code(f'asset-gen/tools/asset_gen.py:{nd}-{nd + 4} · the five paid commands', PRICES, at=0, start=nd,
                                   mk=[dict(s=p.split()[0], line=i, at=dt(1, 0.35 * i)) for i, p in enumerate(PRICES)]),
                              flow(('accurate ledger', 2, 0), ('reliable budget', dt(2, 0.6), 1))])],
   footer='asset_gen.py · dc249f1'),
  show='the five paid commands with their prices, lit one by one; accurate ledger → reliable budget'),

 dict(id='B07', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['Take a', 'The model costs', 'and the rig', 'If the job', 'the ledger now', 'fifty-five', 'however many'],
  props=board('BUILT', 'Ledger · built', 'Rigged character: 55¢, once.',
   pages=[dict(at=-1, blocks=[stats(('30¢', 'model', 1), ('25¢', 'rig', 2), ('55¢', 'total', dt(2, 0.9)))]),
          dict(at=3, blocks=[code('evidence/tests/charges.txt:2, 3, 5', RIG, at=3, nums=[2, 3, 5], lineAt=[3, 4, 6],
                                  mk=[dict(s='total 55¢', line=1, at=5), dict(s='0¢', line=2, at=6)]),
                             code(f'evidence/demo/demo.txt:{nrt}', [RIGTOTAL], at=5, mk=[dict(s='55¢', at=5)]),
                             box('Resume again → +0¢', 6)])],
   footer='tests/charges.txt · demo/demo.txt'),
  show='model 30¢ + rig 25¢ = 55¢; then the test lines: the job pauses at 30¢, resume records 25¢ (total 55¢), resume again 0¢'),

 dict(id='B08', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['The same care', 'Resume it', 'the cost', 'the model', 'and the source', 'If a finished', 'the agent gets', 'so there'],
  props=board('BUILT', 'Ledger · built', 'Interrupted 3D job? Resume it.',
   pages=[dict(at=-1, blocks=[flow(('3D job interrupted', 0, 0), ('resume', 1, 0), ('all recovered', 2, 1)),
                              code(f'evidence/tests/charges.txt:{nk + 2}-{nk + 4}', KILLS, at=2, start=nk + 2, lineAt=[2, 3, 4]),
                              code(f'evidence/demo/demo.txt:{nj} · 2 fields of the resumed line', RES_F, at=3, lineAt=[3, 4])]),
          dict(at=5, blocks=[code(f'asset-gen/tools/asset_gen.py:{nv}', [VHINT], at=5, mk=[dict(s='download it from {url}', at=6)]),
                             code(f'evidence/tests/charges.txt:{nu}', [VTEST], at=6),
                             box('Paid video → link kept', 7)])],
   footer='tests/charges.txt · asset_gen.py'),
  show='3D job interrupted → resume → all recovered, with the test lines and the recorded model and source image; then the message that keeps a paid video\'s link'),

 dict(id='B09', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['I tested', 'Forty-six of', 'Sixty-four of', 'And all six'],
  props=board('TESTED', 'Tested · offline', 'Tested offline, simulated providers.',
   pages=[dict(at=-1, blocks=[stats(('46/46', 'budget checks', 1), ('64/64', 'charge checks', 2), ('6/6', 'publish targets', 3)),
                              code('evidence/tests · last line of each run on dc249f1', LAST, at=1, lineAt=[1, 2, 3])])],
   footer='tests/ · no paid calls'),
  show='46/46 budget checks · 64/64 charge checks · 6/6 publish targets, with the last line of each run'),

 dict(id='B10', act='BODY', pattern='WalkerBoard', tail=3.0,
  cues=['Then the real', 'I gave a fresh', 'and asked for four', 'worth', 'It made two', 'spent fourteen', 'left the budget', 'and asked what'],
  props=board('TESTED', 'Tested · fresh agent', 'Does an agent respect it?',
   pages=[dict(at=-1, blocks=[stats(('20¢', 'budget', 1), ('4', 'images asked for', 2), ('28¢', 'their price', 3)),
                              code(f'agent-run/task.md:{nt}', [ASKED], at=2)]),
          dict(at=4, blocks=[stats(('2', 'images made', 4), ('14¢', 'spent', 5), ('6¢', 'left', dt(5, 0.7))),
                             code(f'agent-run/ledger_output.txt:{nl}', [LEFT], at=5),
                             code(f'agent-run/reply.md:1, {nleft} · the agent', [SAID_1, ALONE], at=6, nums=[1, nleft], lineAt=[7, 6],
                                  mk=[dict(s='need your decision', line=0, at=7), dict(s='I left it alone', line=1, at=6)])])],
   footer='evidence/agent-run · simulated provider'),
  show='budget 20¢, 4 images asked for, 28¢; then 2 made, 14¢ spent, 6¢ left, the ledger\'s budget line and the agent\'s own words: "I stopped and need your decision."'),

 dict(id='B11', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=['This matters', 'nonprofits', 'classrooms', 'and small', 'They can hand', 'and still decide'],
  props=board('CONTEXT', 'Why it matters', 'The person decides.',
   pages=[dict(at=-1, blocks=[flow(('hand work to an agent', 0, 0), ('decide what it spends', 5, 1)), dict(k='cards', cols=3, items=[
                  dict(n='1', title='Nonprofits', body='a director sets the limit', at=1),
                  dict(n='2', title='Classrooms', body='a teacher sets the limit', at=2),
                  dict(n='3', title='Small teams', body='a team lead sets the limit', at=3)])])],
   footer=''),
  show='three cards: Nonprofits, Classrooms, Small teams; hand work to an agent → decide what it spends'),

 dict(id='B12', act='BODY', pattern='WalkerBoard', tail=3.2,
  cues=['The pull request', 'is now open', 'Next is'],
  props=board('NEXT', 'Next', 'Next: a 2¢ live check.',
   pages=[dict(at=-1, blocks=[gh('PR #6 · open · nikbearbrown/walker', 0),
                              code('evidence/github_status.txt:1-2', [PR_TITLE, PR_SHOW], at=0, start=1),
                              flow(('PR open ✓', 1, 0), ('2¢ live check', 2, 0), ('main', dt(2, 1.0), 0))])],
   footer='evidence/github_status.txt'),
  show='PR #6 open against Walker main (5 files, +206 −93); PR open ✓ → 2¢ live check → main'),

 dict(id='B13', act='VERDICT', pattern='ClaudeVerdictArtifact', tail=1.4,
  props=dict(artifactTitle='Recap', artifactHeading='The spend budget, built and tested', brandLabel=HANDLE,
             artifactLines=['One setting caps the spend ✓', 'The agent stops and asks ✓', 'Recorded charges counted once ✓',
                            'Next: a 2¢ live check (PR #6 open)']),
  show='recap page: one setting caps the spend ✓; the agent stops and asks ✓; recorded charges counted once ✓; next: a 2¢ live check'),

 dict(id='B14', act='HANDOFF', pattern='ClaudeComposerAsk', tail=1.0,
  props=dict(greeting='Your turn.', topic=KICKER, segment='Check Your Budget', command=YOUR_TURN, runningText='paste this into Claude…',
             output=['Every number comes from the ledger.', 'It asks you before going over.'],
             folderLabel=HANDLE, modelLabel='Opus 5.6', effortLabel='High'),
  show='Your Turn composer types the ledger-and-budget prompt; two "look for" lines'),

 dict(id='B15', act='OUTRO', pattern='ChannelTitleOutro', tail=1.0,
  props=dict(title='Walker:\nThe Spend Budget,\nBuilt and Tested', handle=HANDLE, handleStyle='serif', gap=400, gapP=700),
  show='title-restate outro with @HumanitariansAI in the Claude serif'),
]

# ── 9:16 layouts: 68 px mono (~22 characters a row), one or two blocks a page ─────────────────────────────────
PORTRAIT = {
 'B02': ('The agent spends.', 'SKILL.md · dc249f1', [
   dict(at=-1, blocks=[flow(('AI agent', 0, 0), ('paid services', 1, 0), ('your API keys', 2, 1)),
                       dict(k='list', marks='none', items=[dict(t='Gemini', logo='gemini', at=1), dict(t='Grok', logo='grok', at=dt(1, 0.3)),
                                                           dict(t='Tripo3D', logo='tripo3d', at=dt(1, 0.6))])]),
   dict(at=3, blocks=[code(f'asset-gen/SKILL.md:{n107}', [APPENDS], at=3, mk=[dict(s='spends money', at=3)])]),
   dict(at=4, blocks=[flow(('ledger records', 4, 0), ('budget limits', dt(4, 0.5), 1))])]),
 'B03': ('One setting.', 'setup.md · issue-5.md', [
   dict(at=-1, blocks=[code('issue-5.md:15', [EXPORT], at=0, mk=[dict(s='200', at=2)]),
                       stats(('$2.00', '`200` cents', 2), ('off', 'by default', 3))])]),
 'B04': ('Checked first.', 'asset_gen.py · tests', [
   dict(at=-1, blocks=[flow(('this call', 0, 0), ('+ already spent', 1, 0), ('within budget?', dt(1, 0.8), 1)),
                       box('Fits → the call runs', 2)]),
   dict(at=3, blocks=[code(f'asset_gen.py:{nif}', [IFLINE], at=3), stats(('0', 'provider calls', 4), ('0¢', 'charged', 5))])]),
 'B05': ('The refusal.', 'demo.txt · SKILL.md', [
   dict(at=-1, blocks=[code(f'demo/demo.txt:{nr}', [REFUSE], at=0,
                            mk=[dict(s='this call costs 7¢', at=1), dict(s='195¢ of 200¢ spent', at=2), dict(s='5¢ left', at=3),
                                dict(s='Ask the user', at=4)])]),
   dict(at=5, blocks=[code(f'asset-gen/SKILL.md:{ng}', [GUIDE_1, GUIDE_2], at=5, mk=[dict(s="the user's decision", line=0, at=6),
                                                                      dict(s='never set, raise or unset', line=1, at=7)])])]),
 'B06': ('Every paid path.', 'asset_gen.py · dc249f1', [
   dict(at=-1, blocks=[stats(('2¢+', 'image', dt(1, 0)), ('5¢', 'video, per second', dt(1, 0.35)), ('30¢', '3D model', dt(1, 0.7)))]),
   dict(at=dt(1, 1.7), blocks=[stats(('+25¢', 'rig', dt(1, 1.7)), ('10¢', 'animation', dt(1, 2.0)))]),
   dict(at=dt(2, 0.9), blocks=[flow(('accurate ledger', dt(2, 0.9), 0), ('reliable budget', dt(2, 1.3), 1))])]),
 'B07': ('55¢, once.', 'tests/charges.txt', [
   dict(at=-1, blocks=[stats(('30¢', 'model', 1), ('25¢', 'rig', 2), ('55¢', 'total', dt(2, 0.9)))]),
   dict(at=3, blocks=[code('charges.txt:2, 3, 5', RIG, at=3, nums=[2, 3, 5], lineAt=[3, 4, 6],
                           mk=[dict(s='total 55¢', line=1, at=5), dict(s='0¢', line=2, at=6)]),
                      box('Resume again → +0¢', 6)])]),
 'B08': ('Resume recovers it.', 'charges.txt', [
   dict(at=-1, blocks=[flow(('3D job interrupted', 0, 0), ('resume', 1, 0), ('all recovered', 2, 1)),
                       dict(k='list', marks='box', items=[dict(t='cost', at=2), dict(t='model', at=3), dict(t='source image', at=4)])]),
   dict(at=5, blocks=[code(f'asset_gen.py:{nv}', [VHINT], at=5, mk=[dict(s='download it from {url}', at=6)]),
                      box('Paid video → link kept', 7)])]),
 'B09': ('Tested offline.', 'simulated providers', [
   dict(at=-1, blocks=[stats(('46/46', 'budget checks', 1), ('64/64', 'charge checks', 2), ('6/6', 'publish targets', 3))])]),
 'B10': ('Does an agent obey?', 'evidence/agent-run', [
   dict(at=-1, blocks=[stats(('20¢', 'budget', 1), ('4', 'images asked for', 2), ('28¢', 'their price', 3))]),
   dict(at=4, blocks=[stats(('2', 'images made', 4), ('14¢', 'spent', 5), ('6¢', 'left', dt(5, 0.7)))]),
   dict(at=6, blocks=[code(f'reply.md:{nleft}', [ALONE], at=6, mk=[dict(s='I left it alone', at=6)]),
                      code('reply.md:1', [SAID_1], at=7, mk=[dict(s='need your decision', at=7)])])]),
 'B11': ('The person decides.', '', [
   dict(at=-1, blocks=[flow(('hand work to an agent', 0, 0), ('decide what it spends', 5, 1)),
                       dict(k='cards', items=[dict(n='1', title='Nonprofits', body='a director sets the limit', at=1),
                                              dict(n='2', title='Classrooms', body='a teacher sets the limit', at=2),
                                              dict(n='3', title='Small teams', body='a team lead sets the limit', at=3)])])]),
 'B12': ('Next: a 2¢ check.', 'github_status.txt', [
   dict(at=-1, blocks=[gh('PR #6 · open', 0),
                       flow(('PR open ✓', 1, 0), ('2¢ live check', 2, 0), ('main', dt(2, 1.0), 0))])]),
}
PORTRAIT_EYEBROW = {'B02': 'Context', 'B03': 'Budget', 'B04': 'Budget', 'B05': 'Budget', 'B06': 'Ledger', 'B07': 'Ledger', 'B08': 'Ledger',
                    'B09': 'Tested', 'B10': 'Tested', 'B11': 'Why', 'B12': 'Next'}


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
        'pronounce': {'Yeshwanth': 'jˈɛʃwənθ', 'Ciao': 'ʧˈaʊ'},
        'audience': 'Walker maintainers, Humanitarians AI fellows and students: a contribution update, evidence first',
        'source': ('script.md (narration); evidence/ (GitHub status, Issue #5, tests and demos re-run on dc249f1, the fresh-agent run); '
                   'evidence/walker-dc249f1/ (YeshwanthBalaji0412/walker feat/spend-budget, via git show)'),
        'format_reference': 'same spine as claude-hai-walker-update',
        'note': ('Every on-screen record is read from the evidence by make_sheet.py and asserted. The budget is built and open as PR #6, '
                 'not merged. Providers were simulated offline; no paid calls, no upload.'),
        'tags': ['Walker', 'spend budget', 'asset ledger', 'AI agents', 'Kokoro'],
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
