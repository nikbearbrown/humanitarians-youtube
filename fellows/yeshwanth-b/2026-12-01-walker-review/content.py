"""Builds beat_sheet.json for hai-walker-review: "Walker: what it is, what's broken, how to fix it".

    python3 make_sheet.py author    # narration + shots (before Kokoro)
    python3 make_sheet.py finish    # after Kokoro: pad audio, set durations, place cues on the spoken phrases

Every beat is the WalkerBoard composition (runtime/remotion/src/scenes/WalkerReview.tsx): white, black, one red,
monospace, a status tag in the corner. Source of every excerpt and terminal line: Walker origin/main a596b23,
re-run by evidence/run_evidence.sh into evidence/repo.txt and evidence/pip.txt.

Narration follows the supplied prompt word for word, except where the TTS needs a spelling:
"publish dot S H" (publish.sh), "G D Script" (GDScript), "C sharp" (C#), "C I" (CI), "G P U" (GPU).
Beat 8 of the prompt is split into three beats (one per fix card) so each card holds long enough to read.
"""
import base64
import json
import math
import subprocess
import sys
from pathlib import Path

REEL = Path(__file__).resolve().parent  # content only: the boards below are imported by make_sheet.py
TOOLKIT = Path('/Users/yeshwanthbalaji/Documents/Brutalist_Updated')
SLUG = 'hai-walker-review'
TITLE = "Walker: what it does, what's broken, how to fix it"
FPS = 30
REV = 'a596b23'
FOOT_OBS = f'walker main @ {REV}'
FOOT_PROP = 'proposal · not merged · awaiting maintainer approval'
FOOT_PROP_P = 'proposal · not merged'


def logo(slug, n='01'):
    svg = (TOOLKIT / f'icons/logos/{slug}/{slug}-{n}.svg').read_bytes()
    return 'data:image/svg+xml;base64,' + base64.b64encode(svg).decode()


LOGOS = {k: logo(k) for k in ['godot', 'bevy', 'claude-code', 'codex', 'apple', 'github']}
LOGOS['babylonjs'] = logo('babylonjs', '02')   # monochrome mark for a light ground

P3_6 = 'ENGINE / TOOLCHAIN (default Godot 4, typed GDScript, 2D greybox first; pin exact'
P3_14 = 'Godot contract: scene responsibilities, collision layers, input action names,'
PER_112 = ['The engine is Godot unless the project pins another. Mechanics are written so',
           'they can be implemented and tested in Godot: scene owner, node types, input']
GODOT_3 = 'Stack: **Godot 4 (.NET / Mono build)**, **C#**. All Godot C# classes must be `partial`.'
REQS = ['xai-sdk', 'google-genai', 'requests', 'numpy', 'pillow', 'rembg', 'pymatting', 'onnxruntime-gpu',
        'nvidia-cudnn-cu12==9.*']
HI = ['Godot', 'GDScript']

code = lambda path, lines, at=None, **kw: dict(k='code', path=path, lines=lines, at=at, **kw)
text = lambda t, s='l', at=None, **kw: dict(k='text', t=t, s=s, at=at, **kw)

T_CMD1 = [dict(t='$ pip install --dry-run --no-deps onnxruntime-gpu', kind='cmd', at=2),
          dict(t='ERROR: No matching distribution found for onnxruntime-gpu', kind='err', at={'c': 2, 'dt': 0.7})]
T_CMD2 = [dict(t="$ pip install --dry-run --no-deps 'nvidia-cudnn-cu12==9.*'", kind='cmd', at=3),
          dict(t="RuntimeError: Didn't find wheel for nvidia-cudnn-cu12 9.0.0.312", kind='err', at={'c': 3, 'dt': 0.7})]
T_CMD3 = [dict(t='$ pip install --dry-run --no-deps onnxruntime', kind='cmd', at=5),
          dict(t='Would install onnxruntime-1.32.0', kind='ok', at={'c': 5, 'dt': 0.6})]
T_NOTE = [dict(t='Same result on Python 3.14 and 3.9.', kind='note', at={'c': 5, 'dt': 1.2})]
GAP = [dict(t='', kind='gap')]
# portrait: one install per page, so each command and its error land together
P_CMD1 = [dict(T_CMD1[0], at=2), dict(T_CMD1[1], at={'c': 2, 'dt': 0.3})]
P_CMD2 = [dict(T_CMD2[0], at={'c': 3, 'dt': 1.0}), dict(T_CMD2[1], at={'c': 3, 'dt': 1.3})]
term = lambda lines, at=None: dict(k='term', title='zsh · arm64 Mac', logo='apple', lines=lines, at=at)

FIX1 = dict(k='fix', n=1, title='Engine-aware design text', at=-1,
            problem='A Bevy or Babylon.js repo is told: Godot 4, typed GDScript.',
            items=[dict(t='`publish.sh` passes the engine name to the skills folder, not just the manifest.', at=1),
                   dict(t='`p3.md` and `persona.md` use `${ENGINE_NAME}` and an engine-specific contract instead of hardcoded Godot/GDScript.', at=2),
                   dict(chip='PENDING', t='Maintainers decide whether Godot’s default should be C# (matching the guide) or GDScript.', at=3)])
FIX2 = dict(k='fix', n=2, title='Platform-aware requirements', at=-1, leftFrac=0.24,
            problem='Two NVIDIA-only packages stop `pip install` on a Mac.',
            items=[dict(path='asset-gen/tools/requirements.txt', code=['onnxruntime-gpu; sys_platform == "linux"',
                                                                         'nvidia-cudnn-cu12==9.*; sys_platform == "linux"',
                                                                         'onnxruntime; sys_platform != "linux"'], at=0),
                   dict(t='`setup.md` gets a matching macOS note.', at=1)])
FIX3 = dict(k='fix', n=3, title='Publish smoke test + CI', at=-1,
            problem='No tests, no CI: nothing checks what a publish produces.',
            items=[dict(t='Publish all 6 engine × agent combinations into temp folders.', at=1),
                   dict(t='Check that the manifest, engine guide and both skills exist.', at=2),
                   dict(t='Fail on any unfilled `${...}` placeholder.', at=3),
                   dict(t='Run it as a GitHub Action on every PR.', at=4, logo='github')])


def pfix(f, show, problem=True, compact=False, label=True):
    g = dict(f, show=show, compact=compact, noFixLabel=not label)
    if not problem:
        g['problem'] = None
    return g


BEATS = [
 dict(id='B01', act='TITLE', tag='OBSERVED', tail=2.0, lead=0.4,
  narration=("This is a review of Walker, Humanitarians AI's framework for building games with AI agents. "
             "What it does today, three problems I found and reproduced, and the fixes I'm proposing."),
  cues=['This is a review', 'What it does today', 'three problems'],
  board=dict(heading='', center=True, footer='narration: AI voice (Kokoro, local)', pages=[dict(at=-1, blocks=[
      text('WALKER', 'hero', at=0),
      dict(k='space', h=30),
      text("What it does · what's broken · how to fix it", 'xl', at=1, bold=True),
      dict(k='space', h=10),
      text('A contribution review — Humanitarians AI', 'l', at=2, color='gray'),
      dict(k='space', h=24),
      dict(k='logo', public='hai-wordmark-outlined.svg', h=1.1, at=2)])]),
  show='WALKER in heavy mono; the subtitle and the review line land on their phrases; the Humanitarians AI wordmark in black'),

 dict(id='B02', act='WHAT', tag='OBSERVED', tail=2.2,
  narration=("Walker isn't a game. It's a publisher. One script, publish dot S H, copies a set of instructions into a new, "
             "empty game folder. An AI agent like Claude Code or Codex then builds the game there, and it has to prove the "
             "result with a recording of the game actually running, not just code that compiles."),
  cues=["Walker isn't a game", 'One script', 'copies a set', 'An AI agent', 'Claude Code or Codex', 'it has to prove'],
  board=dict(heading='WHAT WALKER IS', footer=FOOT_OBS,
   pages=[dict(at=-1, center=True, blocks=[
       dict(k='flow', items=[dict(t=s, at={'c': 0, 'dt': 0.25 * i}) for i, s in
                             enumerate(['Game brief', 'Build', 'Playtest', 'Inspect', 'Revise', 'Export'])]),
       dict(k='space', h=40),
       text('the loop every published game repo runs', 'l', at={'c': 0, 'dt': 1.6}, color='gray', center=True)]),
          dict(at=1, center=True, blocks=[
       dict(k='flow', wrap=True, items=[dict(t='walker (source repo)', at=1, w=1.15),
                                        dict(t='publish.sh --engine … --agent …', at=2, hot=True, w=1.6),
                                        dict(t='new game repo', at={'c': 2, 'dt': 0.8}, w=1)]),
       dict(k='space', h=20),
       dict(k='row', weights=[1, 1], blocks=[
           dict(k='list', title='Engines', at=3, items=[dict(t='Godot (C#)', logo='godot', at=3),
                                                        dict(t='Bevy (Rust)', logo='bevy', at={'c': 3, 'dt': 0.3}),
                                                        dict(t='Babylon.js (TypeScript)', logo='babylonjs', at={'c': 3, 'dt': 0.6})]),
           dict(k='list', title='Agents', at=4, items=[dict(t='Claude Code', logo='claude-code', at=4),
                                                       dict(t='Codex', logo='codex', at={'c': 4, 'dt': 0.5})])])])],
   pagesP=[dict(at=-1, center=True, blocks=[
       dict(k='flow', items=[dict(t=s, at={'c': 0, 'dt': 0.2 * i}) for i, s in
                             enumerate(['Game brief', 'Build', 'Playtest', 'Inspect', 'Revise', 'Export'])])]),
           dict(at=1, blocks=[
       dict(k='flow', items=[dict(t='walker (source repo)', at=1),
                             dict(t='publish.sh --engine … --agent …', at=2, hot=True),
                             dict(t='new game repo', at={'c': 2, 'dt': 0.8})])]),
           dict(at=3, blocks=[
       dict(k='list', title='Engines', at=3, items=[dict(t='Godot (C#)', logo='godot', at=3),
                                                    dict(t='Bevy (Rust)', logo='bevy', at={'c': 3, 'dt': 0.3}),
                                                    dict(t='Babylon.js (TypeScript)', logo='babylonjs', at={'c': 3, 'dt': 0.6})]),
       dict(k='space', h=30),
       dict(k='list', title='Agents', at=4, items=[dict(t='Claude Code', logo='claude-code', at=4),
                                                   dict(t='Codex', logo='codex', at={'c': 4, 'dt': 0.5})])])]),
  show='the six-step loop as boxes; then walker → publish.sh --engine … --agent … → new game repo, with the three engines and two agents (logos in grey)'),

 dict(id='B03', act='WHAT', tag='OBSERVED', tail=2.8,
  narration=("Each game repo gets four things: the agent's working rules, a guide for the chosen engine, a tool for "
             "generating art with AI, and Zelda, a design assistant that writes the game design document the agent builds from."),
  cues=["the agent's working rules", 'a guide for', 'a tool for generating', 'and Zelda'],
  board=dict(heading='WHAT GETS PUBLISHED', footer=FOOT_OBS,
   pages=[dict(at=-1, blocks=[dict(k='cards', cols=2, items=[
       dict(n='1', title='Runtime manifest', path='prompts/runtime.md', body='the agent’s working rules', at=0),
       dict(n='2', title='Engine guide', path='engines/<engine>.md', body='the stack, how to run and capture, runtime traps', at=1),
       dict(n='3', title='asset-gen skill', body='AI-generated images, video and 3D models through paid APIs', at=2),
       dict(n='4', title='gdd skill (“Zelda”)', body='about 40 `/gdd` commands that write the game design document, with phase gates from vision to build', at=3)])])],
   pagesP=[dict(at=-1, blocks=[dict(k='cards', items=[
       dict(n='1', title='Runtime manifest', path='prompts/runtime.md', body='the agent’s working rules', at=0),
       dict(n='2', title='Engine guide', path='engines/<engine>.md', body='the stack, how to run and capture, runtime traps', at=1)])]),
           dict(at=2, blocks=[dict(k='cards', items=[
       dict(n='3', title='asset-gen skill', body='AI-generated images, video and 3D models through paid APIs', at=2),
       dict(n='4', title='gdd skill (“Zelda”)', body='about 40 `/gdd` commands that write the game design document, with phase gates from vision to build', at=3)])])]),
  show='four numbered blocks land on their phrases: runtime manifest, engine guide, asset-gen skill, gdd skill (Zelda)'),

 dict(id='B04', act='METHOD', tag='OBSERVED', tail=2.2,
  narration=("Walker requires an approved issue before any code change, so the first job was evidence. I published every "
             "engine and agent combination, scanned the output, and tested the setup on a real machine."),
  cues=['Walker requires', 'so the first job', 'I published', 'scanned the output', 'and tested'],
  board=dict(heading='HOW THE REVIEW WAS DONE', footer=FOOT_OBS,
   pages=[dict(at=-1, blocks=[
       dict(k='quote', t='All contributions start with an issue. Do not open a PR without an approved issue.', src='CONTRIBUTING.md:13', at=0),
       dict(k='space', h=16),
       dict(k='list', marks='box', items=[dict(t='Read the source: publisher, skills, engine guides', at=1),
                                          dict(t='Published all 6 engine × agent combinations', at=2),
                                          dict(t='Scanned every published file', at=3),
                                          dict(t='Tested the install on a real Mac (Apple Silicon)', at=4)])])],
   pagesP=[dict(at=-1, blocks=[
       dict(k='quote', t='All contributions start with an issue. Do not open a PR without an approved issue.', src='CONTRIBUTING.md:13', at=0)]),
           dict(at=1, blocks=[
       dict(k='list', marks='box', items=[dict(t='Read the source: publisher, skills, engine guides', at=1),
                                          dict(t='Published all 6 engine × agent combinations', at=2),
                                          dict(t='Scanned every published file', at=3),
                                          dict(t='Tested the install on a real Mac (Apple Silicon)', at=4)])])]),
  show='the CONTRIBUTING.md rule as a quote; four checklist rows land on "read / published / scanned / tested"'),

 dict(id='B05', act='ISSUE', tag='OBSERVED', tail=3.2,
  narration=("I published a Bevy game, and its design assistant still says the engine is Godot and the language is G D Script. "
             "Even for actual Godot games, the design text says G D Script while the engine guide says C sharp. The design "
             "document and the code the agent writes can disagree from the very first step."),
  cues=['I published a Bevy', 'its design assistant', 'the engine is Godot', 'and the language', 'Even for actual',
        'while the engine guide', 'The design document'],
  board=dict(heading='ISSUE 1 · EVERY ENGINE IS TOLD TO USE GODOT', headingP='ISSUE 1 · EVERY ENGINE IS TOLD TO USE GODOT',
   footer=FOOT_OBS,
   pages=[dict(at=-1, blocks=[
       text('Published with `--engine bevy`', 'l', at=0, bold=True),
       code('gdd/commands/p3.md:6', [P3_6], at=1, hi=HI),
       code('gdd/commands/p3.md:14', [P3_14], at=2, hi=HI),
       code('gdd/persona.md:112', PER_112, at=3, hi=HI)]),
          dict(at=4, center=True, blocks=[
       dict(k='compare', sepAt=5, items=[dict(path='p3.md', value='typed GDScript', at=4),
                                         dict(path='engines/godot.md:3', value='Stack: Godot 4 (.NET / Mono build), C#', at=5)])])],
   pagesP=[dict(at=-1, blocks=[text('Published with `--engine bevy`', 'l', at=0, bold=True),
                               code('gdd/commands/p3.md:6', [P3_6], at=1, hi=HI)]),
           dict(at=2, blocks=[code('gdd/commands/p3.md:14', [P3_14], at=2, hi=HI)]),
           dict(at=3, blocks=[code('gdd/persona.md:112', PER_112, at=3, hi=HI)]),
           dict(at=4, center=True, blocks=[dict(k='compare', sepAt=5, items=[dict(path='p3.md', value='typed GDScript', at=4),
                                                                dict(path='engines/godot.md:3', value='Stack: Godot 4 (.NET / Mono build), C#', at=5)])])]),
  show='three verbatim excerpts from the Bevy repo with Godot / GDScript in red; then p3.md "typed GDScript" ≠ godot.md:3 "C#"'),

 dict(id='B06', act='ISSUE', tag='OBSERVED', tail=4.2,
  narration=("The asset tool lists two packages that only exist for NVIDIA GPUs. On a Mac they can't be installed, yet the "
             "setup guide tells Mac users to install them. The CPU version of the same library installs fine, and the code "
             "already falls back to the CPU on its own. Only the dependency list is wrong. Students and nonprofit teams on "
             "ordinary laptops are blocked at step one."),
  cues=['The asset tool', 'two packages', 'On a Mac', "they can't be installed", 'yet the setup guide', 'The CPU version',
        'and the code already', 'Only the dependency', 'Students and nonprofit'],
  # cue indices: 0 tool, 1 packages, 2 on a mac, 3 can't, 4 setup guide, 5 cpu, 6 fallback, 7 only, 8 students
  board=dict(heading='ISSUE 2 · INSTALL FAILS ON MAC', footer=FOOT_OBS,
   pages=[dict(at=-1, blocks=[
       dict(k='code', path='asset-gen/tools/requirements.txt', lines=REQS, start=1, at=0, hiLines=[7, 8], hiAt=1)]),
          dict(at=2, blocks=[
       dict(k='term', title='zsh · arm64 Mac', logo='apple', at=2, lines=T_CMD1 + GAP + T_CMD2 + GAP + T_CMD3 + GAP + T_NOTE),
       code('setup.md:81  (every platform, macOS included)', ['pip install -r asset-gen/tools/requirements.txt'], at=4)]),
          dict(at=6, blocks=[
       code('asset-gen/tools/rembg_matting.py:87  (the CPU fallback)', ['return new_session(model, providers=["CPUExecutionProvider"])'], at=6),
       dict(k='space', h=20),
       text('Only the dependency list is wrong.', 'xl', at=7, bold=True),
       dict(k='space', h=6),
       text('Students and nonprofit teams on ordinary laptops are blocked at step one.', 'l', at=8)])],
   pagesP=[dict(at=-1, blocks=[dict(k='code', path='asset-gen/tools/requirements.txt', lines=REQS, at=0, hiLines=[7, 8], hiAt=1)]),
           dict(at=2, blocks=[term(P_CMD1, at=2)]),
           dict(at={'c': 3, 'dt': 1.0}, blocks=[term(P_CMD2, at={'c': 3, 'dt': 1.0})]),
           dict(at={'c': 4, 'dt': 1.3}, blocks=[code('setup.md:81', ['pip install -r asset-gen/tools/requirements.txt'], at={'c': 4, 'dt': 1.3}),
                              text('given to every platform, macOS included', 'l', at={'c': 4, 'dt': 1.3}, color='gray')]),
           dict(at=5, blocks=[term(T_CMD3 + GAP + T_NOTE, at=5)]),
           dict(at=6, blocks=[code('rembg_matting.py:87', ['return new_session(model, providers=["CPUExecutionProvider"])'], at=6),
                              text('Only the dependency list is wrong.', 'xl', at=7, bold=True)])]),
  show='requirements.txt with the two GPU lines in red bands; the captured arm64 terminal (two errors in red, then onnxruntime installs); setup.md:81; the CPU fallback line'),

 dict(id='B07', act='ISSUE', tag='OBSERVED', tail=2.8,
  narration=("Walker has no tests and no C I. I also checked whether unfilled template placeholders slip into published repos. "
             "Today none do. That isn't a bug, so I'm not reporting it as one. But nothing would catch it if it happened, "
             "which is the case for a test."),
  cues=['Walker has no tests', 'and no C I', 'I also checked', 'Today none do', 'But nothing would'],
  board=dict(heading='ISSUE 3 · NO SAFETY NET', footer=FOOT_OBS,
   pages=[dict(at=-1, blocks=[
       dict(k='code', path='walker/', lines=['tests/     → not found', '.github/   → not found'], hi=['not found'], at=0),
       dict(k='space', h=10),
       dict(k='box', label='Checked and ruled out', at=2, lines=[
           dict(t='Leftover `${TOKEN}` placeholders in published files: 0 across all 6 combinations.', bold=True, at=3),
           dict(t='Not a bug today, but nothing would catch one tomorrow.', at=4)])])],
   pagesP=[dict(at=-1, blocks=[dict(k='code', path='walker/', lines=['tests/     → not found', '.github/   → not found'], hi=['not found'], at=0)]),
           dict(at=2, blocks=[dict(k='box', label='Checked and ruled out', at=2, lines=[
               dict(t='Leftover `${TOKEN}` placeholders in published files: 0 across all 6 combinations.', bold=True, at=3),
               dict(t='Not a bug today, but nothing would catch one tomorrow.', at=4)])])]),
  show='tests/ and .github/ → not found (red); the "checked and ruled out" block: 0 placeholders across all 6 combinations'),

 dict(id='B08', act='FIX', tag='PROPOSED', tail=5.5,
  narration="Three small, focused fixes. Make the design text follow the engine you chose.",
  cues=['Three small', 'Make the design text', 'follow the engine', -3.5],
  board=dict(heading='THE PROPOSED FIXES', footer=FOOT_PROP, footerP=FOOT_PROP_P, pages=[dict(at=-1, blocks=[FIX1])],
             pagesP=[dict(at=-1, blocks=[pfix(FIX1, [], label=False)]), dict(at=1, blocks=[pfix(FIX1, [0], problem=False, compact=True)]),
                     dict(at=2, blocks=[pfix(FIX1, [1], problem=False, compact=True)]),
                     dict(at=3, blocks=[pfix(FIX1, [2], problem=False, compact=True)])]),
  show='fix card 1: problem on the left (red border), the proposed fix on the right; the maintainer decision carries a PENDING tag'),

 dict(id='B09', act='FIX', tag='PROPOSED', tail=4.5,
  narration="Install G P U packages only where they can work.",
  cues=['Install', 'only where'],
  board=dict(heading='THE PROPOSED FIXES', footer=FOOT_PROP, footerP=FOOT_PROP_P, pages=[dict(at=-1, blocks=[FIX2])],
             pagesP=[dict(at=-1, blocks=[dict(pfix(FIX2, [1]), items=[FIX2['items'][0], dict(FIX2['items'][1], at=0)])]),
                     dict(at=1, blocks=[code('requirements.txt', FIX2['items'][0]['code'], at=1)])]),
  show='fix card 2: the platform-marked requirements lines, and the setup.md note'),

 dict(id='B10', act='FIX', tag='PROPOSED', tail=4.5,
  narration=("And add a smoke test that publishes every combination on every change, so problems like these get caught "
             "before anyone hits them."),
  cues=['And add a smoke test', 'publishes every combination', 'on every change', 'so problems', 'before anyone'],
  board=dict(heading='THE PROPOSED FIXES', footer=FOOT_PROP, footerP=FOOT_PROP_P, pages=[dict(at=-1, blocks=[FIX3])],
             pagesP=[dict(at=-1, blocks=[pfix(FIX3, [0])]), dict(at=2, blocks=[pfix(FIX3, [1, 2], problem=False, compact=True)]),
                     dict(at=4, blocks=[pfix(FIX3, [3], problem=False, compact=True)])]),
  show='fix card 3: the publish smoke test, four steps, run as a GitHub Action on every PR'),

 dict(id='B11', act='NEXT', tag='PENDING', tail=4.0,
  narration=("Next, each finding becomes its own issue with this evidence attached. Once a maintainer approves, each fix "
             "ships as a small pull request with before-and-after proof. Evidence first, approval second, code third."),
  cues=['each finding becomes', 'with this evidence', 'Once a maintainer', 'Evidence first'],
  board=dict(heading='NEXT STEPS', footer=FOOT_PROP, footerP=FOOT_PROP_P,
   pages=[dict(at=-1, center=True, blocks=[
       dict(k='list', marks='num', items=[dict(t='Open Issue: Engine-aware design text', at=0),
                                          dict(t='Open Issue: Mac install failure', at={'c': 0, 'dt': 0.5}),
                                          dict(t='Open Issue: Publish smoke test + CI', at={'c': 0, 'dt': 1.0}),
                                          dict(t='After approval → focused PR per issue, with before/after evidence', at=2)]),
       dict(k='space', h=24),
       dict(k='box', invert=True, at=3, lines=[dict(t='Status: issues drafted · fixes proposed · nothing merged yet', bold=True)])])],
   pagesP=[dict(at=-1, blocks=[
       dict(k='list', marks='num', items=[dict(t='Open Issue: Engine-aware design text', at=0),
                                          dict(t='Open Issue: Mac install failure', at={'c': 0, 'dt': 0.5}),
                                          dict(t='Open Issue: Publish smoke test + CI', at={'c': 0, 'dt': 1.0}),
                                          dict(t='After approval → focused PR per issue, with before/after evidence', at=2)])]),
           dict(at=3, blocks=[dict(k='box', invert=True, at=3, lines=[
               dict(t='Status: issues drafted · fixes proposed · nothing merged yet', bold=True, s='xl')])])]),
  show='four numbered next steps; the closing status block in black: issues drafted · fixes proposed · nothing merged yet'),
]


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)],
                         capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def board_props(spec):
    b = dict(spec['board'])
    b['tag'] = spec['tag']
    b['logos'] = LOGOS
    return b


def author():
    beats = []
    for spec in BEATS:
        b = {'beat_id': spec['id'], 'act': spec['act'], 'narration_text': spec['narration'],
             'voice': 'am_onyx', 'engine': 'kokoro', 'status_tag': spec['tag'],
             'estimated_duration_s': round(len(spec['narration'].split()) / 2.6, 1),
             'shot': {'type': 'GRAPHIC', 'source': 'remotion',
                      'remotion': {'pattern': 'WalkerBoard', 'props': board_props(spec)},
                      'show': [{'at': 0.0, 'event': spec['show']}]}}
        if spec.get('lead'):
            b['lead_silence_s'] = spec['lead']
        beats.append(b)
    sheet = {'metadata': {
        'slug': SLUG, 'title': TITLE, 'topic': 'Walker contribution review', 'skill': 'ai-explainer',
        'channel': 'hai', 'brand': 'hai', 'persona': 'narrator (AI voice)', 'in_for_bear': False,
        'voice': 'am_onyx', 'voice_kokoro': 'am_onyx', 'speed': 0.9, 'engine': 'kokoro', 'palette': 'teardown',
        'register': 'Plain', 'fps': FPS, 'width': 3840, 'height': 2160, 'aspect_ratio': '16:9', 'fit': 'crop',
        'captions': False, 'caption_policy': 'none',
        'pronounce': {'Bevy': 'bˈɛvi', 'Codex': 'kˈoʊdɛks'},
        'audience': 'a university professor reviewing an AI engineer’s contribution review',
        'source': f'Walker (github.com/nikbearbrown/walker) origin/main {REV}; evidence/run_evidence.sh',
        'note': ('Supplied brief, built as nine prompt beats (beat 8 split into three cards). Every excerpt and terminal '
                 'line is verbatim from evidence/repo.txt and evidence/pip.txt; nothing is merged. No paid calls, no upload.'),
        'tags': ['Walker', 'contribution review', 'Godot', 'Bevy', 'Babylon.js', 'pip', 'CI', 'Kokoro'],
    }, 'beats': beats}
    (REEL / 'beat_sheet.json').write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
    words = sum(len(b['narration_text'].split()) for b in beats)
    print(f'authored {len(beats)} beats, {words} words (~{words / 2.5:.0f} s of speech)')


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
        total = math.ceil((lead + speech + spec.get('tail', 1.0)) * FPS) / FPS
        pad(mp3, REEL / f"audio/beat-{b['beat_id']}.wav", lead, total)
        b['kokoro_audio_file'] = f"mp3/beat-{b['beat_id']}.mp3"
        b['kokoro_duration_s'] = round(speech, 3)
        b['audio_file'] = f"audio/beat-{b['beat_id']}.wav"
        b['actual_duration_s'] = total
        props = b['shot']['remotion']['props']
        props['durationSeconds'] = total
        props['cues'] = [place(spec['narration'], ph, lead, speech, total) for ph in spec['cues']]
    sheet_path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
    for b in sheet['beats']:
        print(f"{b['beat_id']:4} {b['act']:7} {b['actual_duration_s']:7.2f}s  speech {b['kokoro_duration_s']:6.2f}s")
    print('total', round(sum(b['actual_duration_s'] for b in sheet['beats']), 1), 's')


if __name__ == '__main__':
    {'author': author, 'finish': finish}[sys.argv[1]]()
