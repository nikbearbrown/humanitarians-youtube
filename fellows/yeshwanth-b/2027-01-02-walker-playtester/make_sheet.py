"""Builds beat_sheet.json for claude-hai-walker-playtester — "Walker: The Playtester, Proposed"
(ai-explainer, claude-hai: Yeshwanth, @HumanitariansAI), on the spine of claude-hai-walker-spend-budget.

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
WM = EV / 'walker-8318d70'
WALKER = Path('/Users/yeshwanthbalaji/Documents/Walker/walker')
PIN = '8318d70'

SLUG = 'claude-hai-walker-playtester'
LONG_TITLE = 'Walker: The Playtester, Proposed'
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


LOGOS = {k: logo(k) for k in ['github']}

SNAP = ['README.md', 'prompts/runtime.md', 'gdd/commands/s4.md', 'gdd/persona.md']
if WALKER.exists():
    for p in SNAP:
        git = subprocess.run(['git', '-C', str(WALKER), 'show', f'{PIN}:{p}'], capture_output=True, text=True, check=True).stdout
        assert git == (WM / p).read_text(), f'snapshot differs from {PIN}: {p}'

# ── the narration: script.md, verbatim ─────────────────────────────────────
SCRIPT = (REEL / 'script.md').read_text()
NARR = {m.group(1): m.group(2).strip() for m in re.finditer(r'^## (B\d\d) · [^\n]+\n\n(.+?)\n', SCRIPT, flags=re.M)}
assert len(NARR) == 16, sorted(NARR)
YOUR_TURN = sub(NARR['B14'], 'Here is my game project')
assert NARR['B14'] == 'Your turn. Paste this into Claude: ' + YOUR_TURN

# ── verbatim sources ─────────────────────────────────────────────────────────
GAMES = EV / 'games'
RUNTIME = WM / 'prompts/runtime.md'
README = WM / 'README.md'
S4 = WM / 'gdd/commands/s4.md'
PERSONA = WM / 'gdd/persona.md'
ISSUE = EV / 'issue-7.md'
STATUS = EV / 'github_status.txt'
COUNT = EV / 'driver_count.txt'
BUILT = GAMES / '2026-09-22-what-an-ai-actually-built/script.md'
DELTA = GAMES / '2026-11-17-delta/README.md'
YARD = GAMES / '2026-11-22-night-yard/README.md'


def ex(line, s):
    assert s in line, (s, line)
    return s


def find(path, needle, n=0):
    """(1-based line number, line) of the n-th line holding `needle`."""
    return [(i + 1, l) for i, l in enumerate(lines_of(path)) if needle in l][n]


assert subprocess.run([sys.executable, str(EV / 'count_drivers.py')], capture_output=True, text=True, check=True).stdout == COUNT.read_text()
nl, LOOPL = find(README, 'working loop is')
STEPS = ['Game brief', 'Build', 'Playtest', 'Inspect', 'Revise', 'Export']
assert ' → '.join(STEPS) in LOOPL
nj, JUDGE = find(RUNTIME, 'Judge progress from')
JUDGE = sub(JUDGE, 'Judge progress from', 'never from a clean build')
n56, L56 = find(BUILT, 'Fifty-six checks were green')
CHECKS_Q = sub(L56, 'Then a person opened it', 'Nothing happened.')
NEVER_Q = sub(L56, 'not one of them', 'pressed a key.')
nd, DL = find(DELTA, 'the pause menu ignores mouse clicks')
DELTA_Q = sub(DL, 'the pause menu ignores', 'mouse clicks.')
ny, YL = find(YARD, 'the pause key stops pausing')
YARD_Q = sub(YL, 'after Options', 'stops pausing.')
ng, GL = find(COUNT, 'scripted players')
assert GL == '7 scripted players, 6,197 lines' and L(COUNT, ng + 1) == '11 shared functions'
SHARED = L(COUNT, ng + 2)
assert len(SHARED.split(', ')) == 11
nc, CMD = find(ISSUE, 'godot --path <copy>')
CMD = CMD.strip('`')
ns, S4L = find(S4, 'Each row gets a test ID')
S4L = sub(S4L, 'Each row gets', 'reference it.')
nt, T04 = find(ISSUE, '# T-04: the player')
T04 = LR(ISSUE, nt, nt + 3)
nr, RL = find(ISSUE, 'has one row per check')
NOTRUN = sub(RL, 'are listed as', 'never as passed.')
nsr, SRL = find(ISSUE, 'The report always says')
SRL = sub(SRL, 'The report always says', 'human playtest.')
ni, INPUTL = find(ISSUE, "It plays only through")
INPUTL = sub(INPUTL, 'It plays only', 'writes game state.')
ncp, COPYL = find(ISSUE, 'It runs on a temporary copy')
COPYL = sub(COPYL, 'It runs on', 'untouched.')
nn, NODEP = find(ISSUE, 'There are no new dependencies and no paid calls.')
ntg, TGT = find(ISSUE, 'Target: at least 6 of 7 found.')
TGT = ex(TGT, 'Target: at least 6 of 7 found.')
nfa, FAL = find(ISSUE, 'Misses and false alarms are published')
FAL = sub(FAL, 'Misses and false', 'results.')
ISSUE_T = ex(L(STATUS, 1), 'Issue #7: playtest: play the built Godot game with real input')
ISSUE_S = L(STATUS, 2)
assert ISSUE_S.startswith('state: open')

code = lambda path, lines, at=None, **kw: dict(k='code', path=path, lines=lines, at=at, **kw)
box = lambda t, at, **kw: dict(k='box', at=at, lines=[dict(t=t, bold=True, s='xl')], **kw)
dt = lambda c, d: {'c': c, 'dt': d}
gh = lambda t, at: dict(k='list', marks='none', items=[dict(t=t, logo='github', at=at)])
stats = lambda *items: dict(k='stats', items=[dict(n=n, label=l, at=a) for n, l, a in items])
flow = lambda *items: dict(k='flow', items=[dict(t=t, at=a, **({'hot': 'deep'} if h else {})) for t, a, h in items])
cards = lambda cols, *items: dict(k='cards', cols=cols, items=[dict(n=str(i), title=t, body=b, at=a) for i, (t, b, a) in enumerate(items, 1)])
# An invented page layout, labelled as an example on screen: the playtester is not built, so there is no real report yet.
EXAMPLE = [['Restart', 'needs a fix', 'script error', 'saved'], ['T-04', 'passed', 'no bullet while paused', '-'],
           ['T-05', 'not run', 'no script yet', '-']]
report = lambda at, rows, **kw: dict(k='table', at=at, head=['ID', 'Result', 'What happened', 'Screenshot'], rows=EXAMPLE, rowAt=rows,
                                     weights=[0.8, 1, 1.7, 1], example=True, **kw)


def board(tag, eyebrow, heading, pages, footer):
    return dict(skin='claude', tag=tag, eyebrow=eyebrow, heading=heading, bugText=HANDLE, pages=pages,
                footer=footer, footerMono=True, logos=LOGOS)


BEATS = [
 dict(id='B00', act='ASK', pattern='ClaudeComposerAsk', tail=1.0,
  props=dict(greeting='Bonjour, Yeshwanth', topic=KICKER, segment='Walker · Update',
             command='What if the agent could play the game it built?', runningText='reading the Walker record…',
             output=['Walker helps an AI agent build a game.', 'This week: a proposal.', 'Let the agent play it.'],
             folderLabel=HANDLE, modelLabel='Opus 5.6', effortLabel='High'),
  show='Claude composer: "Bonjour, Yeshwanth"; "What if the agent could play the game it built?"; "This week: a proposal."'),

 dict(id='B01', act='BLUF', pattern='BrutalistHesitantWriter', lead=0.8, tail=1.8,
  props=dict(text='Play the game.\nReport what to fix.\nFix it. Play again.',
             triggerWords='', replacementWords='', mistakeRate=0, fontSize=110, lineSpacing=1.3, charMs=34, hesitateWithin=1,
             hesitateBetween=8, seed='walker-playtester-2027-01-02', ink='#3D3929', accent='#D97757', bg='#FAF9F5', face='serif',
             align='center', brandLabel=HANDLE),
  show='the writer types three lines: "Play the game." "Report what to fix." "Fix it. Play again."'),

 dict(id='B02', act='BODY', pattern='WalkerBoard', tail=2.4,
  cues=["Walker's loop", 'brief', 'build', 'playtest', 'inspect', 'revise', 'export', 'Its own', 'The playtest step', "so that's the one"],
  props=board('OBSERVED', 'Context', 'Walker’s loop has six steps.',
   pages=[dict(at=-1, blocks=[dict(k='flow', items=[dict(t=s, at=i + 1, **({'hot': 'deep'} if s == 'Playtest' else {})) for i, s in enumerate(STEPS)]),
                              code(f'prompts/runtime.md:{nj}', [JUDGE], at=7, mk=[dict(s='the running game', at=7)]),
                              box('Playtest: still done by hand', 8)])],
   footer='README.md · prompts/runtime.md · 8318d70'),
  show="Walker's six steps with Playtest marked; its instruction to judge progress from the running game; \"Playtest: still done by hand\""),

 dict(id='B03', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=["Here's why", 'fifty-six', 'Then a person', 'and nothing', 'Not one'],
  props=board('OBSERVED', 'Why it matters', 'Every check passed. The keys did nothing.',
   pages=[dict(at=-1, blocks=[stats(('56', 'automatic checks passed', 1), ('1', 'key pressed by a person', 2), ('0', 'response from the game', 3)),
                              code(f'what-an-ai-actually-built/script.md:{n56}', [CHECKS_Q, NEVER_Q], at=2, nums=[n56, n56], lineAt=[2, 4],
                                   mk=[dict(s='Nothing happened.', line=0, at=3), dict(s='pressed a key', line=1, at=4)]),
                              dict(k='text', t='Tower Defense. The keyboard has since been fixed.', at=4, color='gray', center=True)])],
   footer='my game records · Tower Defense'),
  show='56 automatic checks passed, 1 key pressed, 0 response; the record\'s own words; "The keyboard has since been fixed."'),

 dict(id='B04', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['I saw the same', 'In Delta', "but it doesn't", 'In Night Yard', 'after you open', 'You only find'],
  props=board('OBSERVED', 'Why it matters', 'Two more, found by playing.',
   pages=[dict(at=-1, blocks=[flow(('Delta: pause menu', 1, 0), ('mouse click', 2, 0), ('no response', dt(2, 0.7), 1)),
                              code(f'2026-11-17-delta/README.md:{nd}', [DELTA_Q], at=2, mk=[dict(s='ignores mouse clicks', at=2)]),
                              box('The keyboard works. The mouse does not.', dt(2, 0.7))]),
          dict(at=3, blocks=[flow(('Night Yard: Options', 3, 0), ('Back', dt(3, 0.6), 0), ('pause key', dt(3, 1.2), 0), ('game keeps running', 4, 1)),
                             code(f'2026-11-22-night-yard/README.md:{ny}', [YARD_Q], at=4, mk=[dict(s='stops pausing', at=4)]),
                             box('You only find these by playing.', 5)])],
   footer='my game records · Delta, Night Yard'),
  show='Delta: pause menu → mouse click → no response; Night Yard: Options → Back → pause key → game keeps running; each with the line from its record'),

 dict(id='B05', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['To find them', 'seven games', 'about six', 'eleven core', 'So the idea', 'put it in Walker', 'every new game'],
  props=board('OBSERVED', 'Why it matters', 'Seven games, seven scripted players.',
   pages=[dict(at=-1, blocks=[stats(('7', 'games', 1), ('6,197', 'lines of script', 2), ('11', 'shared functions', 3)),
                              code(f'evidence/driver_count.txt:{ng + 2} · in all seven', [SHARED], at=3)]),
          dict(at=4, blocks=[flow(('7 scripted players', 4, 0), ('1 Walker skill', 5, 1), ('every new game', 6, 0)),
                             box('Build it once. Every new game gets it.', 6)])],
   footer='evidence/driver_count.txt'),
  show='7 games, 6,197 lines, 11 shared functions and their names; then 7 scripted players → 1 Walker skill → every new game'),

 dict(id='B06', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['It starts', 'One command', 'opens the game', 'clicks the', 'presses the', 'then pauses', 'and restarts', 'It works on'],
  props=board('PROPOSED', 'Part 1 · the sweep', 'One command plays the game.',
   pages=[dict(at=-1, blocks=[code(f'issue-7.md:{nc} · proposed command', [CMD], at=1, mk=[dict(s='sweep.gd', at=1)]),
                              flow(('Boot', 2, 0), ('Menus', 3, 0), ('Controls', 4, 0), ('Pause', 5, 0), ('Restart', 6, 1)),
                              box('Any Godot game. No setup.', 7)])],
   footer='Issue #7 · not built yet'),
  show='the proposed command; Boot → Menus → Controls → Pause → Restart; "Any Godot game. No setup."'),

 dict(id='B07', act='BODY', pattern='WalkerBoard', tail=3.0,
  cues=['Next come', "Walker's design document", 'like T-04', 'With this', 'into a short', 'and run it'],
  props=board('PROPOSED', 'Part 2 · design tests', 'A design rule becomes a test.',
   pages=[dict(at=-1, blocks=[code(f'gdd/commands/s4.md:{ns} · in Walker today', [S4L], at=1, mk=[dict(s='test ID (T-xx)', at=2)]),
                              code(f'issue-7.md:{nt}-{nt + 3} · proposed script', T04, at=3, start=nt, lineAt=[3, 4, dt(4, 0.6), 5],
                                   mk=[dict(s='== 0', line=3, at=dt(5, 0.5))]),
                              flow(('press pause', 4, 0), ('press fire', dt(4, 0.6), 0), ('expect 0 bullets', 5, 1))])],
   footer='gdd/commands/s4.md · Issue #7'),
  show='Walker\'s rule that each edge case gets a test ID; then the T-04 script from the issue: press pause → press fire → expect 0 bullets'),

 dict(id='B08', act='BODY', pattern='WalkerBoard', tail=3.0,
  cues=['Everything goes', 'with a screenshot', "If a test hasn't", 'the report says', 'And it always', 'not a person'],
  props=board('PROPOSED', 'The report', 'One report for every check.',
   pages=[dict(at=-1, blocks=[dict(k='text', t='`design/PLAYTEST.md` · example layout, not real results', at=0, center=True),
                              report(0, [dt(0, 0.6), dt(0, 1.0), 2], hot=[2]),
                              code(f'issue-7.md:{nr}, {nsr}', [NOTRUN, SRL], at=3, nums=[nr, nsr], lineAt=[3, 4],
                                   mk=[dict(s='never as passed', line=0, at=3), dict(s='a scripted run', line=1, at=4)])])],
   footer='Issue #7 · not built yet'),
  show='an example PLAYTEST.md page, labelled as an example: ID, Result, What happened, Screenshot; "not run" is never "passed"; it always says it was a scripted run'),

 dict(id='B09', act='BODY', pattern='WalkerBoard', tail=3.2,
  cues=['It plays fair', 'It uses only', 'the same as', 'And it works', 'so your project', 'stay untouched'],
  props=board('PROPOSED', 'Fair play', 'It plays the way a person does.',
   pages=[dict(at=-1, blocks=[cards(2, ('Real input only', 'key presses and mouse clicks', 1), ('Runs on a copy', 'your project and saves stay untouched', 3),
                                    ('No paid calls', 'nothing is charged', 5), ('No new dependencies', 'nothing extra to install', dt(5, 0.5))),
                              code(f'issue-7.md:{ni}', [INPUTL], at=2, mk=[dict(s='never calls game methods', at=2)])])],
   footer='Issue #7 · not built yet'),
  show='four cards: real input only, runs on a copy, no paid calls, no new dependencies; the rule from the issue'),

 dict(id='B10', act='BODY', pattern='WalkerBoard', tail=2.8,
  cues=['How will I', "I'll run the same", 'seven games', 'seven things', 'The target', "I'll share"],
  props=board('PROPOSED', 'The test plan', 'How will I know it works?',
   pages=[dict(at=-1, blocks=[stats(('7', 'games, same sweep', 2), ('7', 'known findings', 3), ('6 of 7', 'the target', 4)),
                              code(f'issue-7.md:{ntg}, {nfa}', [TGT, FAL], at=4, nums=[ntg, nfa], lineAt=[4, 5],
                                   mk=[dict(s='at least 6 of 7', line=0, at=4), dict(s='Misses and false alarms', line=1, at=5)])])],
   footer='Issue #7 · not run yet'),
  show='7 games, 7 known findings, target 6 of 7; misses and false alarms are published'),

 dict(id='B11', act='BODY', pattern='WalkerBoard', tail=2.6,
  cues=['Think of', 'or a small', 'They may not', 'This gives', 'and leaves people', 'is it any good'],
  props=board('CONTEXT', 'Who it helps', 'A first check for small teams.',
   pages=[dict(at=-1, blocks=[flow(('a classroom', 0, 0), ('a learning game', dt(1, 0.5), 0), ('no tester', 2, 1)),
                              cards(2, ('The script', 'checks that it works', 3), ('A person', 'decides if it’s good', 4)),
                              box('Is it any good to play?', 5)])],
   footer=''),
  show='a classroom → a learning game → no tester; the script checks that it works, a person decides if it\'s good'),

 dict(id='B12', act='BODY', pattern='WalkerBoard', tail=3.2,
  cues=['The proposal', 'as an issue', 'Next week', 'test it', 'and share'],
  props=board('NEXT', 'Next', 'Next week: build it.',
   pages=[dict(at=-1, blocks=[gh('Issue #7 · open · nikbearbrown/walker', 0),
                              code('evidence/github_status.txt:1-2', [ISSUE_T, ISSUE_S], at=1, start=1),
                              flow(('Issue ✓', 1, 0), ('Build', 2, 1), ('Test on 7 games', 3, 0), ('Results', 4, 0))])],
   footer='evidence/github_status.txt'),
  show='Issue #7, open on Walker; Issue ✓ → Build → Test on 7 games → Results'),

 dict(id='B13', act='VERDICT', pattern='ClaudeVerdictArtifact', tail=1.4,
  props=dict(artifactTitle='Recap', artifactHeading='The playtester, proposed', brandLabel=HANDLE,
             artifactLines=['One command plays the game', 'One report shows what to fix', 'A person still decides if it’s good',
                            'Next: build it, then test it on 7 games']),
  show="recap page: one command plays the game; one report shows what to fix; a person still decides if it's good; next: build it"),

 dict(id='B14', act='HANDOFF', pattern='ClaudeComposerAsk', tail=1.0,
  props=dict(greeting='Your turn.', topic=KICKER, segment='Check Your Game', command=YOUR_TURN, runningText='paste this into Claude…',
             output=['Every check uses a real click or key press.', 'Anything no test covers is marked.'],
             folderLabel=HANDLE, modelLabel='Opus 5.6', effortLabel='High'),
  show='Your Turn composer types the buttons-and-controls prompt; two "look for" lines'),

 dict(id='B15', act='OUTRO', pattern='ChannelTitleOutro', tail=1.0,
  props=dict(title='Walker:\nThe Playtester, Proposed', handle=HANDLE, handleStyle='serif', size=165, gap=260, gapP=850),
  show='title-restate outro with @HumanitariansAI in the Claude serif'),
]

# ── 9:16 layouts: 68 px mono (~22 characters a row), one or two blocks a page ─────────────────────────────────
PORTRAIT = {
 'B02': ('Six steps.', 'runtime.md · 8318d70', [
   dict(at=-1, blocks=[dict(k='flow', items=[dict(t=s, at=i + 1, **({'hot': 'deep'} if s == 'Playtest' else {})) for i, s in enumerate(STEPS)])]),
   dict(at=7, blocks=[code(f'prompts/runtime.md:{nj}', [JUDGE], at=7, mk=[dict(s='the running game', at=7)]),
                      box('Playtest: still done by hand', 8)])]),
 'B03': ('The keys did nothing.', 'Tower Defense', [
   dict(at=-1, blocks=[stats(('56', 'checks passed', 1), ('1', 'key pressed', 2), ('0', 'response', 3))]),
   dict(at=4, blocks=[code(f'script.md:{n56}', [NEVER_Q], at=4, mk=[dict(s='pressed a key', at=4)]),
                      box('The keyboard has since been fixed.', dt(4, 0.8))])]),
 'B04': ('Found by playing.', 'Delta · Night Yard', [
   dict(at=-1, blocks=[flow(('Delta: pause menu', 1, 0), ('mouse click', 2, 0), ('no response', dt(2, 0.7), 1)),
                       code(f'delta/README.md:{nd}', [DELTA_Q], at=2, mk=[dict(s='ignores mouse clicks', at=2)])]),
   dict(at=3, blocks=[flow(('Night Yard: Options', 3, 0), ('Back', dt(3, 0.6), 0), ('pause key', dt(3, 1.2), 0), ('game keeps running', 4, 1))]),
   dict(at=dt(4, 1.3), blocks=[code(f'night-yard/README.md:{ny}', [YARD_Q], at=dt(4, 1.3), mk=[dict(s='stops pausing', at=dt(4, 1.3))]),
                               box('You only find these by playing.', 5)])]),
 'B05': ('Seven players.', 'driver_count.txt', [
   dict(at=-1, blocks=[stats(('7', 'games', 1), ('6,197', 'lines', 2), ('11', 'shared functions', 3))]),
   dict(at=4, blocks=[flow(('7 scripted players', 4, 0), ('1 Walker skill', 5, 1), ('every new game', 6, 0)),
                      box('Build it once.', 6)])]),
 'B06': ('One command.', 'not built yet', [
   dict(at=-1, blocks=[flow(('Boot', 2, 0), ('Menus', 3, 0), ('Controls', 4, 0), ('Pause', 5, 0), ('Restart', 6, 1)),
                       box('No setup needed.', 7)])]),
 'B07': ('A rule, tested.', 's4.md · Issue #7', [
   dict(at=-1, blocks=[code(f'gdd/commands/s4.md:{ns}', [S4L], at=1, mk=[dict(s='test ID (T-xx)', at=2)])]),
   dict(at=3, blocks=[code(f'issue-7.md:{nt}-{nt + 2}', T04[:3], at=3, lineAt=[3, 4, dt(4, 0.6)]),
                      flow(('press pause', 4, 0), ('press fire', dt(4, 0.6), 0), ('expect 0 bullets', 5, 1))])]),
 'B08': ('One report.', 'not built yet', [
   dict(at=-1, blocks=[dict(k='text', t='Example, not real results', at=0, center=True),
                       report(0, [dt(0, 0.6), dt(0, 1.0), 2], hot=[2], pTitle=0, pCols=[1, 2], pJoin=True),
                       ]),
   dict(at=3, blocks=[code(f'issue-7.md:{nr}, {nsr}', [NOTRUN, SRL], at=3, nums=[nr, nsr], lineAt=[3, 4],
                           mk=[dict(s='never as passed', line=0, at=3), dict(s='a scripted run', line=1, at=4)])])]),
 'B09': ('It plays fair.', 'not built yet', [
   dict(at=-1, blocks=[cards(1, ('Real input only', 'key presses and clicks', 1), ('Runs on a copy', 'your saves stay untouched', 3),
                             ('No paid calls', 'nothing is charged', 5), ('No new dependencies', 'nothing to install', dt(5, 0.5)))])]),
 'B10': ('Will it work?', 'not run yet', [
   dict(at=-1, blocks=[stats(('7', 'games', 2), ('7', 'known findings', 3), ('6 of 7', 'the target', 4))]),
   dict(at=5, blocks=[code(f'issue-7.md:{nfa}', [FAL], at=5, mk=[dict(s='Misses and false', at=5)])])]),
 'B11': ('For small teams.', '', [
   dict(at=-1, blocks=[flow(('a classroom', 0, 0), ('a learning game', dt(1, 0.5), 0), ('no tester', 2, 1)),
                       cards(1, ('The script', 'checks that it works', 3), ('A person', 'decides if it’s good', 4))])]),
 'B12': ('Next: build it.', 'github_status.txt', [
   dict(at=-1, blocks=[gh('Issue #7 · open', 0),
                       flow(('Issue ✓', 1, 0), ('Build', 2, 1), ('Test on 7 games', 3, 0), ('Results', 4, 0))])]),
}
PORTRAIT_EYEBROW = {'B02': 'Context', 'B03': 'Why', 'B04': 'Why', 'B05': 'Why', 'B06': 'The sweep', 'B07': 'Design tests', 'B08': 'The report',
                    'B09': 'Fair play', 'B10': 'The plan', 'B11': 'Who it helps', 'B12': 'Next'}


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
        'captions': False, 'caption_policy': 'none', 'greeting_language': 'French (Bonjour)',
        'pronounce': {'Yeshwanth': 'jˈɛʃwənθ', 'Bonjour': 'bɔnʒˈʊɹ'},
        'audience': 'Walker maintainers, Humanitarians AI fellows and students: a proposal, evidence first',
        'source': ('script.md (narration); evidence/ (Issue #7 and its status, my seven game records, the driver count); '
                   'evidence/walker-8318d70/ (nikbearbrown/walker main, via git show)'),
        'format_reference': 'same spine as claude-hai-walker-spend-budget',
        'note': ('Every on-screen record is read from the evidence by make_sheet.py and asserted. The playtester is a proposal (Issue #7), '
                 'not built. The B08 report is an example layout, labelled on screen. No paid calls, no upload.'),
        'tags': ['Walker', 'playtest', 'Godot', 'AI agents', 'Kokoro'],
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
