"""Builds beat_sheet.json for claude-hai-walker-weekly — "Walker Weekly Update" (ai-explainer, claude-hai:
Yeshwanth Balaji, @HumanitariansAI), on the repo's ai-explainer spine (skills/make/ai-explainer/SKILL.md), the same
bookends as claude-hai-walker-review and claude-hai-llm-trust: cold open (ClaudeComposerAsk, "Ciao, Yeshwanth") →
hesitant-writer BLUF → Claude-palette body (WalkerBoard evidence beats, spark line, HAI bug, status tag) → verdict
artifact page → HANDOFF (Your Turn) → title-restate outro (ChannelTitleOutro).

    python3 make_sheet.py author    # narration + shots (before Kokoro)
    python3 make_sheet.py finish    # after Kokoro: pad audio, set durations, place cues on the spoken phrases

The supplied 17-slide brief is content only; the format is the repo's. Every excerpt, terminal line and image is
verbatim from evidence/ (run_evidence.sh: Walker main a596b23, PR #2 head 687356c, an arm64 Mac). The fix is an open
pull request, not merged; the ledger is a proposal; the record-only vs spend-cap choice is a maintainer decision.
Spoken spellings for the TTS: "mac O S" (macOS), "Core M L" (CoreML), "P N G", "I D", "three D", "W four" (/gdd w4).
"""
import base64
import copy
import json
import math
import subprocess
import sys
from pathlib import Path

REEL = Path(__file__).resolve().parent
TOOLKIT = Path('/Users/yeshwanthbalaji/Documents/Brutalist_Updated')
EV = REEL / 'evidence'

SLUG = 'claude-hai-walker-weekly'
LONG_TITLE = 'Walker Weekly Update: The Mac Fix and the Asset Ledger'
FPS = 30
HANDLE = '@HumanitariansAI'
LOGO = 'hai-wordmark-outlined.svg'
KICKER = 'Irreducibly Human'   # claude-hai fixed kicker (beat_lint branding-kicker)
REV, PR_HEAD = 'a596b23', '687356c'


def uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(Path(path).read_bytes()).decode()


def logo(slug, n='01'):
    return uri(TOOLKIT / f'icons/logos/{slug}/{slug}-{n}.svg', 'image/svg+xml')


LOGOS = {k: logo(k) for k in ['apple', 'github']}
IMG_IN = uri(EV / 'test-in.png', 'image/png')
IMG_OUT = uri(EV / 'test-out.png', 'image/png')

code = lambda path, lines, at=None, **kw: dict(k='code', path=path, lines=lines, at=at, **kw)
text = lambda t, s='l', at=None, **kw: dict(k='text', t=t, s=s, at=at, **kw)
term = lambda lines, at=None, title='recorded output · arm64 Mac': dict(k='term', title=title, logo='apple', lines=lines, at=at)
L = lambda t, kind, at: dict(t=t, kind=kind, at=at)
GAP = dict(t='', kind='gap')

# ── verbatim evidence (evidence/fix.txt, main-install.txt, mac-test.txt, ledger.txt) ──
REQS = ['xai-sdk', 'google-genai', 'requests', 'numpy', 'pillow', 'rembg', 'pymatting', 'onnxruntime-gpu',
        'nvidia-cudnn-cu12==9.*']
INSTALL = '$ pip install -r asset-gen/tools/requirements.txt'
ERR1 = 'ERROR: Could not find a version that satisfies the requirement onnxruntime-gpu (from versions: none)'
ERR2 = 'ERROR: No matching distribution found for onnxruntime-gpu'
MARKERS = ['onnxruntime-gpu; platform_system != "Darwin"', 'nvidia-cudnn-cu12==9.*; platform_system != "Darwin"',
           'onnxruntime; platform_system == "Darwin"']
IMPORTS = "$ python -c 'import onnxruntime, rembg, pymatting, google.genai, xai_sdk'"
PROVS = "$ python -c 'import onnxruntime; print(onnxruntime.get_available_providers())'"
PROVS_OUT = "['CoreMLExecutionProvider', 'AzureExecutionProvider', 'CPUExecutionProvider']"
W4 = ['SOURCES AND LICENSES: one row per asset that ships or appears in a pitch — asset /',
      'source (hand-made, generated, third-party pack, engine default) / tool or model and',
      'version / author or provider / license or terms / credit line / hand edits.',
      'Generated art is labelled as generated in the GDD, the pitch, and the credits.',
      'UNKNOWN license → `design/decisions.md` with a deadline; it does not ship.']
KNOWS = ['72   GEMINI_MODEL = "gemini-3.1-flash-image-preview"', '80   GROK_MODEL = "grok-imagine-image"  # 2¢ flat',
         '123      contents.append(args.prompt)', '118      ref_path = Path(args.image)',
         '74   GEMINI_COSTS = {"512": 5, "1K": 7, "2K": 10, "4K": 15}']
PRINTS = '{"ok": true, "path": "...", "cost_cents": 7}'
SPEND = 'Each generation costs real money, so confirm with the user before generating.'
GREP = ['ledger        0 hits', 'budget        0 hits', 'total spend   0 hits', 'license       0 hits']

FIX = dict(k='fix', n='', title='macOS gets the CPU build', at=-1, leftFrac=0.24, fixLabel='THE FIX · PR #2 · NOT MERGED',
           problem='Two NVIDIA-only packages stop `pip install` on a Mac.',
           items=[dict(path='asset-gen/tools/requirements.txt', code=MARKERS, at=1),
                  dict(t='Linux and Windows install exactly what they did before.', at=2),
                  dict(t='`setup.md`: a one-line macOS note.', at={'c': 3, 'dt': 1.2}),
                  dict(t='2 files: 3 requirement lines + 1 setup note.', at={'c': 3, 'dt': 0.2})])


def pfix(show, problem=True, compact=False, label=True):
    g = dict(FIX, show=show, compact=compact, noFixLabel=not label)
    if not problem:
        g['problem'] = None
    return g


def board(eyebrow, heading, spark, pages, pagesP=None, headingP=None, center=False):
    b = dict(skin='claude', eyebrow=eyebrow, heading=heading, spark=spark, bugText=HANDLE, pages=pages)
    if pagesP:
        b['pagesP'] = pagesP
    if headingP:
        b['headingP'] = headingP
    if center:
        b['center'] = True
    return b


BEATS = [
 dict(id='B00', act='ASK', pattern='ClaudeComposerAsk', tail=1.0,
  narration=("Ciao, this is Yeshwanth Balaji with the Walker weekly update from Humanitarians AI: one fix shipped for "
             "review this week, and one proposal for what comes next."),
  props=dict(greeting='Ciao, Yeshwanth', topic=KICKER, segment='Walker · Weekly Update',
             command='What shipped in Walker this week, and what comes next?',
             runningText='reading the Walker repo…',
             output=['Shipped for review: the Mac install fix, PR #2.',
                     'Next: one ledger record for every generated asset.',
                     'Open question: record only, or record plus a spend cap?'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Claude composer types the weekly-update question; three answer lines summarize the film'),

 dict(id='B01', act='BLUF', pattern='BrutalistHesitantWriter', lead=0.8, tail=1.5,
  narration=("The Mac fix isn't merged. It's in review, waiting for a maintainer's approval. The ledger is a proposal. "
             "And one question is open for the team."),
  props=dict(text="The Mac fix: merged.\nThe ledger: proposed.\nOne question: open.",
             triggerWords='merged', replacementWords='in review',
             fontSize=92, lineSpacing=1.3, charMs=22, mistakeRate=3, hesitateWithin=1, hesitateBetween=6,
             seed='walker-weekly-2026-12-07', ink='#3D3929', accent='#D97757', bg='#FAF9F5', face='serif',
             align='center', brandLabel=HANDLE),
  show='the hesitant writer types "The Mac fix: merged.", strikes "merged" and corrects it to "in review"; then "The ledger: proposed." and "One question: open."'),

 # ── this week: the Mac fix ──
 dict(id='B02', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.6,
  narration=("First, what shipped this week. Walker's asset generator didn't install on Macs. Its requirements list two "
             "packages built only for NVIDIA graphics cards, and neither has a mac O S build. So pip install stops with an error."),
  cues=['First, what shipped', 'two packages', 'So pip install'],
  props=board('Shipped this week · the problem', "Asset-gen didn't install on Macs.", 'No macOS builds.',
   headingP="It didn't install on Macs.",
   pages=[dict(at=-1, blocks=[code('asset-gen/tools/requirements.txt  (main)', REQS, at=0, start=1, hiLines=[7, 8], hiAt=1)]),
          dict(at=2, blocks=[term([L(INSTALL, 'cmd', 2), L(ERR1, 'err', {'c': 2, 'dt': 0.8}), L(ERR2, 'err', {'c': 2, 'dt': 1.0}),
                                   L('[exit 1]   main · fresh venv · Python 3.14.4', 'note', {'c': 2, 'dt': 1.4})], at=2)])],
   pagesP=[dict(at=-1, blocks=[code('requirements.txt · main', REQS[4:], at=0, start=5, hiLines=[3, 4], hiAt=1)]),
           dict(at=2, blocks=[term([L(INSTALL, 'cmd', 2), L(ERR1, 'err', {'c': 2, 'dt': 0.8})], at=2)]),
           dict(at={'c': 2, 'dt': 2.2}, blocks=[term([L(ERR2, 'err', {'c': 2, 'dt': 2.2}),
                                                      L('[exit 1]', 'note', {'c': 2, 'dt': 2.6})], at={'c': 2, 'dt': 2.2})])]),
  show='requirements.txt on main with the two NVIDIA lines marked; then the recorded install on the Mac: two ERROR lines, exit 1'),

 dict(id='B03', act='BODY', pattern='WalkerBoard', tag='PROPOSED', tail=3.0,
  narration=("The fix gives the two NVIDIA packages a platform marker, so only Linux and Windows install them, and a Mac "
             "gets the regular CPU build instead. Linux and Windows install exactly what they did before. It's two files: "
             "three lines in the requirements, and a one-line note in the setup guide."),
  cues=['The fix gives', 'a platform marker', 'Linux and Windows install exactly', "It's two files", 'and a Mac gets'],
  props=board('Shipped this week · the fix', 'The fix: platform markers.', 'GPU only where it works.',
   headingP='The fix: platform markers.',
   pages=[dict(at=-1, blocks=[FIX])],
   pagesP=[dict(at=-1, blocks=[pfix([])]),
           dict(at=1, blocks=[code('requirements.txt · PR #2', MARKERS[:2], at=1)]),
           dict(at=4, blocks=[code('requirements.txt · PR #2', MARKERS[2:], at=-1),
                              text('macOS gets the CPU build.', 'l', at=4, bold=True)]),
           dict(at=2, blocks=[pfix([1, 3, 2], problem=False, compact=True)])]),
  show='fix card: the problem on the left; the three platform-marked requirement lines, "Linux and Windows unchanged", the setup.md note and "2 files" on the right'),

 dict(id='B04', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=3.2,
  narration=("I tested it on an Apple Silicon Mac, in a fresh environment. The install exits with zero, and no NVIDIA "
             "package is pulled in. Every import works, and Core M L is available. Then background removal, end to end: "
             "a test image goes in, and a real cut-out P N G comes out, with a transparent background."),
  cues=['I tested it', 'The install exits', 'Every import', 'and Core M L', 'Then background removal', 'a test image',
        'and a real cut-out'],
  props=board('Shipped this week · tested on a Mac', 'Tested on a real Mac.', 'Install, import, cut out.',
   pages=[dict(at=-1, blocks=[term([L(INSTALL, 'cmd', 0), L('[exit 0]', 'ok', {'c': 1, 'dt': 0.4}),
                                    L("$ pip list | grep -iE 'onnxruntime|nvidia'", 'cmd', {'c': 1, 'dt': 1.0}),
                                    L('onnxruntime   1.32.0', 'ok', {'c': 1, 'dt': 1.4}), GAP,
                                    L(IMPORTS, 'cmd', 2), L('imports OK', 'ok', {'c': 2, 'dt': 0.4}), GAP,
                                    L(PROVS, 'cmd', 3), L(PROVS_OUT, 'ok', {'c': 3, 'dt': 0.4})],
                                   at=0, title='recorded output · arm64 Mac · PR #2 · fresh venv')]),
          dict(at=4, blocks=[dict(k='row', weights=[1, 1], align='flex-start', blocks=[
              dict(k='img', src=IMG_IN, label='in: test-in.png', caption='512×512 · red circle on green', h=400, at=5),
              dict(k='img', src=IMG_OUT, label='out: test-out.png', caption='RGBA · corner alpha 0 · centre 254', h=400,
                   checker=True, at=6)]),
              text('`rembg_matting.py test-in.png -o test-out.png` → exit 0', 'l', at=4, center=True)])],
   pagesP=[dict(at=-1, blocks=[term([L(INSTALL, 'cmd', 0), L('[exit 0]', 'ok', {'c': 1, 'dt': 0.4}),
                                     L("$ pip list | grep -iE 'onnxruntime|nvidia'", 'cmd', {'c': 1, 'dt': 1.0}),
                                     L('onnxruntime   1.32.0', 'ok', {'c': 1, 'dt': 1.4})], at=0)]),
           dict(at=2, blocks=[term([L(IMPORTS, 'cmd', 2), L('imports OK', 'ok', {'c': 2, 'dt': 0.4})], at=2)]),
           dict(at=3, blocks=[term([L(PROVS, 'cmd', 3), L(PROVS_OUT, 'ok', {'c': 3, 'dt': 0.4})], at=3)]),
           dict(at=4, blocks=[text('`rembg_matting.py`: exit 0', 'l', at=4),
                              dict(k='img', src=IMG_IN, label='in: test-in.png', caption='red circle on green', hP=640, at=5)]),
           dict(at=6, blocks=[dict(k='img', src=IMG_OUT, label='out: test-out.png', caption='RGBA · corner alpha 0', hP=640,
                                   checker=True, at=6)])]),
  show='the recorded Mac run: install exit 0, only onnxruntime installed, imports OK, CoreML in the providers; then the real test image and its RGBA cut-out on a checkerboard'),

 dict(id='B05', act='BODY', pattern='WalkerBoard', tag='PENDING', tail=3.0,
  narration=("It's on the branch fix slash mac O S requirements. The problem is filed as issue number one, and the fix is "
             "pull request number two. The pull request now waits for a maintainer's approval. Nothing is merged yet."),
  cues=["It's on the branch", 'The problem is filed', 'and the fix is', 'The pull request now', 'Nothing is merged'],
  props=board('Shipped this week · status', 'Waiting for approval.', 'Nothing merged yet.',
   pages=[dict(at=-1, center=True, blocks=[
       dict(k='list', marks='none', items=[dict(t='Branch: `fix/macos-requirements`', logo='github', at=0),
                                           dict(t='Issue #1: asset-gen requirements fail to install on macOS · open', logo='github', at=1),
                                           dict(t='PR #2: asset-gen: install CPU onnxruntime on macOS · open · fixes #1', logo='github', at=2)]),
       dict(k='space', h=24),
       dict(k='box', invert=True, at=3, lines=[dict(t='Status: PR #2 waits for maintainer approval · nothing merged yet', bold=True)])])],
   pagesP=[dict(at=-1, blocks=[
       dict(k='list', marks='none', items=[dict(t='Branch: `fix/macos-requirements`', logo='github', at=0),
                                           dict(t='Issue #1: requirements fail on macOS · open', logo='github', at=1),
                                           dict(t='PR #2: CPU onnxruntime on macOS · open · fixes #1', logo='github', at=2)])]),
           dict(at=3, blocks=[dict(k='box', invert=True, at=3, lines=[
               dict(t='Status: PR #2 waits for maintainer approval · nothing merged yet', bold=True, s='xl')])])]),
  show='the branch, Issue #1 and PR #2 (both open) with the GitHub mark; the status card: PR #2 waits for approval, nothing merged yet'),

 # ── next: the asset ledger ──
 dict(id='B06', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.6,
  narration=("Next, the proposal. Walker's game design document asks for one row per asset: where it came from, the model, "
             "the provider, the license, and the credit line. And an asset with an unknown license does not ship."),
  cues=['Next, the proposal', "Walker's game design", 'where it came from', 'the model', 'the provider', 'the license',
        'and the credit', 'And an asset'],
  props=board('Next · the GDD rule', 'The GDD asks for one row per asset.', 'No license, no ship.',
   headingP='One row per asset.',
   pages=[dict(at=-1, blocks=[code('gdd/commands/w4.md:27-31', W4, at=1),
                              text('The same rule for sound and music: `gdd/commands/w5.md:25-29`.', 'l', at=1, color='gray')]),
          dict(at=2, blocks=[
              dict(k='cards', cols=5, items=[dict(n='1', title='Source', body='hand-made, generated, pack', at=2),
                                             dict(n='2', title='Model', body='tool or model + version', at=3),
                                             dict(n='3', title='Provider', body='author or provider', at=4),
                                             dict(n='4', title='License', body='license or terms', at=5),
                                             dict(n='5', title='Credit', body='the credit line', at=6)]),
              dict(k='space', h=30),
              dict(k='box', at=7, lines=[dict(t='UNKNOWN license → `design/decisions.md`; it does not ship.', bold=True, s='xl')])])],
   pagesP=[dict(at=-1, blocks=[code('gdd/commands/w4.md:27, 31', [W4[0], W4[4]], at=1)]),
           dict(at=2, blocks=[dict(k='cards', items=[dict(n='1', title='Source', body='hand-made, generated, pack', at=2),
                                                     dict(n='2', title='Model', body='tool or model + version', at=3),
                                                     dict(n='3', title='Provider', body='author or provider', at=4)])]),
           dict(at=5, blocks=[dict(k='cards', items=[dict(n='4', title='License', body='license or terms', at=5),
                                                     dict(n='5', title='Credit', body='the credit line', at=6)]),
                              dict(k='box', at=7, lines=[dict(t='UNKNOWN license: it does not ship.', bold=True)])])]),
  show='gdd/commands/w4.md:27-31 verbatim; then five columns land on their words: source, model, provider, license, credit; "UNKNOWN license → it does not ship"'),

 dict(id='B07', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.8,
  narration=("The asset generator knows all of it at the moment it runs: the model I D, the prompt, the reference image, "
             "and the cost. Then it forgets. It prints a path and a cost, and apart from a resume file for three D jobs, "
             "nothing is written down. The skill asks the agent to keep a table by hand, so the agent rebuilds provenance "
             "from memory. On a long run, once the context is compacted, that memory is gone."),
  cues=['The asset generator knows', 'the model I D', 'the prompt', 'the reference image', 'and the cost',
        'Then it forgets', 'It prints a path', 'The skill asks', 'On a long run', 'that memory is gone'],
  props=board('Next · what asset-gen knows', 'It knows everything. Then it forgets.', 'Nothing is written down.',
   headingP='It knows, then it forgets.',
   pages=[dict(at=-1, blocks=[code('asset-gen/tools/asset_gen.py  (line numbers on the left)', KNOWS, at=0,
                                   lineAt=[1, {'c': 1, 'dt': 0.3}, 2, 3, 4])]),
          dict(at=5, blocks=[code('what it prints  (asset-gen/SKILL.md:96)', [PRINTS], at=6),
                             dict(k='box', label='Not recorded anywhere', at={'c': 6, 'dt': 1.0},
                                  lines=[dict(t='model · prompt · reference image · license', bold=True),
                                         dict(t='Only 3D jobs write a `.tripo.json` resume file: preset, status, task IDs.')])]),
          dict(at=7, blocks=[code('asset-gen/SKILL.md:122  (a README table the agent keeps by hand)',
                                  ['| Name | Description | Size | Path | Cost |'], at=7),
                             text('No model, prompt or license column.', 'l', at={'c': 7, 'dt': 1.0}, color='gray'),
                             dict(k='space', h=20),
                             dict(k='flow', items=[dict(t='Long run', at=8), dict(t='Compaction', at={'c': 8, 'dt': 1.0}),
                                                   dict(t='Provenance: gone', hot=True, at=9)])])],
   pagesP=[dict(at=-1, blocks=[code('asset_gen.py', KNOWS[:2], at=0, lineAt=[1, {'c': 1, 'dt': 0.3}])]),
           dict(at=2, blocks=[code('asset_gen.py', KNOWS[2:], at=2, lineAt=[2, 3, 4])]),
           dict(at=5, blocks=[code('what it prints', [PRINTS], at=6),
                              dict(k='box', label='Not recorded', at={'c': 6, 'dt': 1.0},
                                   lines=[dict(t='model · prompt · reference image · license', bold=True)])]),
           dict(at=7, blocks=[code('SKILL.md:122 · kept by hand', ['| Name | Description | Size | Path | Cost |'], at=7),
                              text('No model, prompt or license column.', 'l', at={'c': 7, 'dt': 1.0}, color='gray')]),
           dict(at=8, blocks=[dict(k='flow', items=[dict(t='Long run', at=8), dict(t='Compaction', at={'c': 8, 'dt': 1.0}),
                                                    dict(t='Provenance: gone', hot=True, at=9)])])]),
  show='asset_gen.py lines for the model IDs, the prompt, the reference image and the costs; then what it prints ({ok, path, cost_cents}) and "not recorded"; the hand-kept README table; long run → compaction → provenance gone'),

 dict(id='B08', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.6,
  narration=("Spend has the same gap. The skill says every generation costs real money, so confirm with the user first. "
             "But nothing adds the costs up. Search the asset tool for a ledger, a budget, or a total, and there is nothing."),
  cues=['Spend has the same', 'The skill says', 'But nothing adds', 'Search the asset tool'],
  props=board('Next · spend', 'Spend: confirmed, never totalled.', 'No running total.', headingP='Confirmed, never totalled.',
   pages=[dict(at=-1, blocks=[code('asset-gen/SKILL.md:92', [SPEND], at=1),
                              dict(k='box', label='Running total', at=2,
                                   lines=[dict(t='None. Each call reports its own `cost_cents`; nothing sums them.', bold=True)]),
                              code('grep -rni  asset-gen/   (main)', GREP, at=3, hi=['0 hits'])])],
   pagesP=[dict(at=-1, blocks=[code('asset-gen/SKILL.md:92', [SPEND], at=1),
                               dict(k='box', label='Running total', at=2,
                                    lines=[dict(t='None. Nothing sums the costs.', bold=True)])]),
           dict(at=3, blocks=[code('grep -rni asset-gen/', GREP, at=3, hi=['0 hits'])])]),
  show='asset-gen/SKILL.md:92 "confirm with the user before generating"; "Running total: none"; the search: ledger, budget, total spend, license: 0 hits'),

 dict(id='B09', act='BODY', pattern='WalkerBoard', tag='PROPOSED', tail=3.4,
  narration=("So here is the proposal: every generation writes one ledger record. Each asset gen call appends the path, the "
             "model, the prompt, the cost and the time. A new ledger command reads those records back as the sources "
             "table and the total spend. And the design commands W four, W five and G one fill their rows from it, not from memory."),
  cues=['So here is the proposal', 'Each asset gen call', 'appends the path', 'A new ledger command', 'as the sources table',
        'And the design commands'],
  props=board('Proposal · not built yet', 'Every generation, one ledger record.', 'Write it down once.',
   headingP='One record each.',
   pages=[dict(at=-1, blocks=[dict(k='flow', vertical=True, colFrac=0.64, items=[
       dict(t='asset_gen.py image · video · glb', at=1),
       dict(t='ledger: path · model · prompt · cost · time', hot=True, at=2),
       dict(t='asset_gen.py ledger', at=3),
       dict(t='Sources table + total spend', at=4),
       dict(t='/gdd w4 · /gdd w5 · /gdd g1', at=5)])])],
   pagesP=[dict(at=-1, blocks=[dict(k='flow', items=[dict(t='asset_gen.py call', at=1),
                                                     dict(t='ledger: path · model · prompt · cost · time', hot=True, at=2),
                                                     dict(t='asset_gen.py ledger', at=3)])]),
           dict(at=4, blocks=[dict(k='flow', items=[dict(t='asset_gen.py ledger', at=-1),
                                                    dict(t='Sources table + total spend', at=4),
                                                    dict(t='/gdd w4 · w5 · g1', at=5)])])]),
  show='the proposed flow, top to bottom: asset_gen.py call → ledger record (path · model · prompt · cost · time) → asset_gen.py ledger → sources table + total spend → /gdd w4 · w5 · g1'),

 dict(id='B10', act='BODY', pattern='WalkerBoard', tag='PROPOSED', tail=2.6,
  narration=("Why it matters: generated content gets labelled, as the design document already requires, and budgets become "
             "visible. That matters most to the people Walker is for: nonprofits, classrooms, and small teams."),
  cues=['Why it matters', 'generated content', 'and budgets', 'That matters most', 'nonprofits', 'classrooms', 'and small teams'],
  props=board('Proposal · why it matters', 'Labels and budgets, in the open.', 'Labelled and visible.',
   headingP='Labels and budgets.',
   pages=[dict(at=-1, blocks=[
       dict(k='cards', cols=2, items=[dict(n='1', title='Generated content, labelled', body='each asset carries its model, provider and license into the credits', at=1),
                                      dict(n='2', title='Budgets, visible', body='the total spend is one command away, not a guess', at=2)]),
       dict(k='space', h=20),
       dict(k='list', title='Who it is for', marks='box', items=[dict(t='Nonprofits (NGOs)', at=4), dict(t='Classrooms', at=5),
                                                                dict(t='Small teams', at=6)])])],
   pagesP=[dict(at=-1, blocks=[
       dict(k='cards', items=[dict(n='1', title='Generated content, labelled', body='model, provider and license reach the credits', at=1),
                              dict(n='2', title='Budgets, visible', body='the total spend is one command away', at=2)])]),
           dict(at=3, blocks=[dict(k='list', title='Who it is for', marks='box', items=[
               dict(t='Nonprofits (NGOs)', at=4), dict(t='Classrooms', at=5), dict(t='Small teams', at=6)])])]),
  show='two cards: generated content labelled, budgets visible; then who it is for: nonprofits, classrooms, small teams'),

 dict(id='B11', act='BODY', pattern='WalkerBoard', tag='PROPOSED', tail=3.4,
  narration="And it's small: one tool, three spec files, and no new dependencies.",
  cues=['one tool', 'three spec files', 'and no new'],
  props=board('Proposal · the size of it', 'Small.', 'Nothing new to install.',
   pages=[dict(at=-1, center=True, blocks=[dict(k='cards', cols=3, items=[
       dict(n='1', title='tool', body='`asset_gen.py`: append a record; add a `ledger` command', at=0),
       dict(n='3', title='spec files', body='`gdd/commands/w4.md`, `w5.md`, `g1.md`', at=1),
       dict(n='0', title='new dependencies', body='Python’s own `json`, nothing to install', at=2)])])],
   pagesP=[dict(at=-1, blocks=[dict(k='cards', items=[
       dict(n='1', title='tool', body='`asset_gen.py`: append a record; add `ledger`', at=0),
       dict(n='3', title='spec files', body='`w4.md`, `w5.md`, `g1.md`', at=1)])]),
           dict(at=2, blocks=[dict(k='cards', items=[dict(n='0', title='new dependencies', body='Python’s own `json`', at=2)])])]),
  show='three cards land on their words: 1 tool (asset_gen.py), 3 spec files (w4, w5, g1), 0 new dependencies'),

 dict(id='B12', act='BODY', pattern='WalkerBoard', tag='PENDING', tail=3.2,
  narration=("One question for the maintainers: should the ledger only record, or record and also enforce a spend cap? "
             "Once that's decided and approved, I build it and open a pull request."),
  cues=['One question', 'should the ledger only record', 'or record and also', "Once that's decided", 'I build it',
        'and open a pull'],
  props=board('Next · waiting on maintainers', 'One question for the maintainers.', 'Approve, build, PR.',
   headingP='One question.',
   pages=[dict(at=-1, blocks=[
       dict(k='cards', cols=2, items=[dict(n='A', title='Record only', body='every generation goes in the ledger; the total is reported', at=1),
                                      dict(n='B', title='Record + spend cap', body='the same ledger, and a generation that would pass the cap stops', at=2)]),
       dict(k='space', h=40),
       dict(k='flow', items=[dict(t='Approve', at=3), dict(t='Build', at=4), dict(t='PR', hot=True, at=5)])])],
   pagesP=[dict(at=-1, blocks=[
       dict(k='cards', items=[dict(n='A', title='Record only', body='every generation in the ledger; the total reported', at=1),
                              dict(n='B', title='Record + spend cap', body='the same, and a run past the cap stops', at=2)])]),
           dict(at=3, blocks=[dict(k='flow', items=[dict(t='Approve', at=3), dict(t='Build', at=4), dict(t='PR', hot=True, at=5)])])]),
  show='two option cards: A record only, B record + spend cap; then Approve → Build → PR'),

 dict(id='B13', act='VERDICT', pattern='ClaudeVerdictArtifact', tail=1.4,
  narration=("Recap. The Mac install fix is pull request number two, tested on a Mac and waiting for approval. Next, one "
             "ledger record for every generated asset, so the sources table and the spend come from a record, not from "
             "memory. One question is open: record only, or record plus a spend cap."),
  props=dict(artifactTitle='Recap', artifactHeading='Fix in review, ledger proposed', brandLabel=HANDLE,
             artifactLines=['Shipped for review: the Mac install fix, PR #2.',
                            'Tested on a Mac: install, imports, CoreML, a real cut-out.',
                            'Proposed: one ledger record for every generated asset.',
                            'Open: record only, or record plus a spend cap?']),
  show='recap artifact page: the fix and its status, the test, the proposal, the open question'),

 dict(id='B14', act='HANDOFF', pattern='ClaudeComposerAsk', tail=1.0,
  narration=("Your turn. Paste this into Claude: Here is the list of AI-generated assets in my project. For each one, help "
             "me fill in the row the credits need: source, model, provider, license and credit line. Write unknown wherever "
             "the record doesn't say, instead of guessing, and total the cost only from recorded numbers. Watch two things "
             "in the answer: whether it writes unknown instead of inventing a license, and whether every number in the "
             "total comes from a record you can point to. That's provenance, not memory."),
  props=dict(greeting='Your turn.', topic=KICKER, segment='Check Your Assets',
             command=("Here is the list of AI-generated assets in my project: [paste the list]. For each one, help me fill in "
                      "the row the credits need: source, model, provider, license and credit line. Write UNKNOWN wherever the "
                      "record doesn't say, instead of guessing, and total the cost only from recorded numbers."),
             runningText='paste this into Claude…',
             output=['Look for: UNKNOWN where the record is missing, not a guess.',
                     'Look for: a total built only from recorded costs.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Your Turn composer types the suggested prompt; two "look for" lines'),

 dict(id='B15', act='OUTRO', pattern='ChannelTitleOutro', tail=1.0,
  narration=f'{LONG_TITLE}. Humanitarians AI.',
  props=dict(title=LONG_TITLE, handle=HANDLE, handleStyle='serif'),
  show='title-restate outro with the @HumanitariansAI handle in the Claude serif'),
]

PORTRAIT_SHORT = {'B02': ('This week', 'No macOS builds.'), 'B03': ('This week', 'GPU where it works.'),
                  'B04': ('This week', 'Install, import, cut.'), 'B05': ('This week', 'Nothing merged yet.'),
                  'B06': ('Next', 'No license, no ship.'), 'B07': ('Next', 'Nothing written down.'),
                  'B08': ('Next', 'No running total.'), 'B09': ('Proposal', 'Write it down once.'),
                  'B10': ('Proposal', 'Labelled, visible.'), 'B11': ('Proposal', 'Nothing to install.'),
                  'B12': ('Next', 'Approve, build, PR.')}   # one line each on the 9:16 frame

QC_WRITER = {'sparse_by_design': True, 'sparse_reason': ('Hesitant writer: the overview is typed over the narration, so '
             'mid-beat samples legitimately show a partial page. The finished text holds for the last 1.5 s.')}


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)],
                         capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def author():
    beats = []
    for spec in BEATS:
        props = copy.deepcopy(spec['props'])
        if spec['pattern'] == 'WalkerBoard':
            props['tag'] = spec['tag']
            props['logos'] = LOGOS
            props['eyebrowP'], props['sparkP'] = PORTRAIT_SHORT[spec['id']]
            for key in ('pages', 'pagesP'):            # every page sits centred in the content area
                for page in props.get(key, []):
                    page.setdefault('center', True)
                    if key == 'pagesP':                 # a one-line terminal title on the narrow frame
                        for blk in page['blocks']:
                            if blk.get('k') == 'term':
                                blk['title'] = 'recorded · arm64 Mac'
        b = {'beat_id': spec['id'], 'act': spec['act'], 'narration_text': spec['narration'],
             'voice': 'am_onyx', 'engine': 'kokoro',
             'estimated_duration_s': round(len(spec['narration'].split()) / 2.5, 1),
             'shot': {'type': 'GRAPHIC', 'source': 'remotion',
                      'remotion': {'pattern': spec['pattern'], 'props': props},
                      'show': [{'at': 0.0, 'event': spec['show']}]}}
        if spec.get('tag'):
            b['status_tag'] = spec['tag']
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
        'channel': 'claude-hai', 'brand': 'claude-hai', 'persona': 'Yeshwanth Balaji', 'in_for_bear': False,
        'voice': 'am_onyx', 'voice_kokoro': 'am_onyx', 'speed': 0.9, 'engine': 'kokoro', 'palette': 'claude',
        'register': 'Plain', 'fps': FPS, 'width': 3840, 'height': 2160, 'aspect_ratio': '16:9', 'fit': 'crop',
        'captions': False, 'caption_policy': 'none', 'greeting_language': 'Italian (Ciao)',
        'pronounce': {'Yeshwanth': 'jˈɛʃwənθ', 'Balaji': 'bəlˈɑːʤi', 'Ciao': 'ʧˈaʊ'},
        'audience': 'students, faculty and Walker maintainers: a weekly contribution update, evidence first',
        'source': (f'Walker (github.com/nikbearbrown/walker) main {REV}; PR #2 head {PR_HEAD} '
                   '(YeshwanthBalaji0412:fix/macos-requirements); evidence/run_evidence.sh'),
        'format_reference': 'skills/make/ai-explainer/SKILL.md spine; same bookends as claude-hai-walker-review',
        'note': ('Supplied brief used as content only. Every excerpt, terminal line and image is verbatim from evidence/; '
                 'PR #2 is open, not merged; the ledger is a proposal. No paid calls, no upload.'),
        'tags': ['Walker', 'weekly update', 'macOS', 'onnxruntime', 'pip', 'provenance', 'asset ledger', 'Kokoro'],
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
            props['cues'] = [place(spec['narration'], ph, lead, speech, total) for ph in spec['cues']]
    sheet_path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
    for b in sheet['beats']:
        print(f"{b['beat_id']:4} {b['act']:8} {b['actual_duration_s']:7.2f}s  speech {b['kokoro_duration_s']:6.2f}s")
    print('total', round(sum(b['actual_duration_s'] for b in sheet['beats']), 1), 's')


if __name__ == '__main__':
    {'author': author, 'finish': finish}[sys.argv[1]]()
