"""Builds beat_sheet.json for claude-hai-walker-review — "Walker, Reviewed." (ai-explainer, claude-hai:
Yeshwanth Balaji, @HumanitariansAI), on the repo's ai-explainer spine (skills/make/ai-explainer/SKILL.md), the same
as claude-hai-llm-trust: cold open (ClaudeComposerAsk, "Hej, Yeshwanth") → hesitant-writer BLUF → Claude-palette
body (illustration / evidence beats, spark line, HAI bug) → verdict artifact page → HANDOFF (Your Turn) →
title-restate outro (ChannelTitleOutro).

    python3 make_sheet.py author    # narration + shots (before Kokoro)
    python3 make_sheet.py finish    # after Kokoro: pad audio, set durations, place cues on the spoken phrases

Content (every excerpt, terminal line and fix card) comes from content.py, verified against Walker origin/main
a596b23 by evidence/run_evidence.sh (FACTCHECK.md). The supplied brief is content only; the format is the
repo's ai-explainer format, not the brief's own visual style.
"""
import copy
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path

REEL = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('walker_content', REEL / 'content.py')
WC = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(WC)

SLUG = 'claude-hai-walker-review'
TITLE = 'Walker, Reviewed.'
LONG_TITLE = "Walker, Reviewed: What It Does, What's Broken, How to Fix It"
FPS = 30
HANDLE = '@HumanitariansAI'
LOGO = 'hai-wordmark-outlined.svg'
KICKER = 'Irreducibly Human'   # claude-hai fixed kicker (beat_lint branding-kicker)

OLD = {b['id']: b for b in WC.BEATS}


def board(old_id, *, eyebrow, heading, spark, headingP=None, drop_first_text=False):
    """Re-skin one verified evidence board from content.py into the Claude card language."""
    b = copy.deepcopy(OLD[old_id]['board'])
    for k in ('footer', 'footerP'):
        b.pop(k, None)
    b.update(skin='claude', eyebrow=eyebrow, heading=heading, spark=spark, bug=LOGO)
    if headingP:
        b['headingP'] = headingP
    else:
        b.pop('headingP', None)
    if drop_first_text:   # the eyebrow carries "Published with --engine bevy"
        for key in ('pages', 'pagesP'):
            for page in b.get(key, []):
                page['blocks'] = [x for x in page['blocks'] if not (x.get('k') == 'text' and 'Published with' in x.get('t', ''))]
    return b


BEATS = [
 dict(id='B00', act='ASK', pattern='ClaudeComposerAsk', tail=1.0,
  narration=("Hej, this is Yeshwanth Balaji. This is a review of Walker, Humanitarians AI's framework for building games "
             "with AI agents: what it does today, three problems I found and reproduced, and the fixes I'm proposing."),
  props=dict(greeting='Hej, Yeshwanth', topic=KICKER, segment='Walker, Reviewed',
             command="Review Walker: what does it do, what's broken, and how would you fix it?",
             runningText='reviewing the Walker repo…',
             output=['What it does: publishes an AI agent’s game-building instructions.',
                     "What's broken: three problems, each reproduced.",
                     'How to fix it: three proposals, none merged yet.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Claude composer types the review question; three answer lines summarize the film'),

 dict(id='B01', act='BLUF', pattern='BrutalistHesitantWriter', lead=0.8, tail=1.5,
  narration=("Walker is a publisher, not a game engine. Three problems, reproduced. Three fixes, proposed, and none of "
             "them merged yet. Here is the evidence for each one."),
  props=dict(text="Walker is a game engine.\nThree problems, reproduced.\nThree fixes, proposed.",
             triggerWords='a game engine', replacementWords='a publisher',
             fontSize=92, lineSpacing=1.3, charMs=22, mistakeRate=3, hesitateWithin=1, hesitateBetween=6,
             seed='walker-review-2026-12', ink='#3D3929', accent='#D97757', bg='#FAF9F5', face='serif',
             align='center', brandLabel=HANDLE),
  show='the hesitant writer types "Walker is a game engine", strikes "a game engine" and corrects it to "a publisher"; two more lines: three problems reproduced, three fixes proposed'),

 dict(id='B02', src='B01', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.2,
  narration=OLD['B02']['narration'], cues=OLD['B02']['cues'],
  props=board('B02', eyebrow='Walker · What it is', heading='A publisher, not a game.', spark='One script, any engine.'),
  _flow_w=[1.05, 1.9, 0.95],
  show='the six-step loop as cards; then walker → publish.sh --engine … --agent … → new game repo, the three engines and two agents with their logos'),

 dict(id='B03', src='B02', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.8,
  narration=OLD['B03']['narration'], cues=OLD['B03']['cues'],
  props=board('B03', eyebrow='Walker · What gets published', heading='Four things in every repo.', spark='Rules, guide, two skills.'),
  show='four numbered cards land on their phrases: runtime manifest, engine guide, asset-gen skill, gdd skill (Zelda)'),

 dict(id='B04', src='B03', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.4,
  narration="Walker requires an approved issue before any code change, so the first job was evidence.",
  cues=['Walker requires'],
  props=dict(skin='claude', eyebrow='Walker · the contribution rule', heading='', spark='Evidence first.', bug=LOGO,
             center=True, pages=[dict(at=-1, blocks=[dict(k='quote', at=0,
                 t='All contributions start with an issue. Do not open a PR without an approved issue.',
                 src='Walker · CONTRIBUTING.md:13')])]),
  show="Walker's own contribution rule as a verbatim quote card, cited to CONTRIBUTING.md:13"),

 dict(id='B05', src='B04', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.2,
  narration="So I read the source, published every engine and agent combination, scanned the output, and tested the setup on a real machine.",
  cues=['So I read', 'published every', 'scanned the output', 'and tested'],
  props=dict(skin='claude', eyebrow='Walker · How the review was done', heading='Evidence before code.',
             spark='Six repos, one Mac.', bug=LOGO, pages=[dict(at=-1, center=True, blocks=[
                 dict(k='list', marks='num', items=[dict(t='Read the source: publisher, skills, engine guides', at=0),
                                                    dict(t='Published all 6 engine × agent combinations', at=1),
                                                    dict(t='Scanned every published file', at=2),
                                                    dict(t='Tested the install on a real Mac (Apple Silicon)', at=3)])])]),
  show='four numbered method steps land on "read / published / scanned / tested"'),

 dict(id='B06', src='B05', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=3.2,
  narration=OLD['B05']['narration'], cues=OLD['B05']['cues'],
  props=board('B05', eyebrow='Issue 1 · published with --engine bevy', heading='Every engine is told: Godot.', headingP='Every engine: Godot.',
              spark='Wrong engine, wrong language.', drop_first_text=True),
  show='three verbatim excerpts from the Bevy repo with Godot / GDScript in the warning colour; then p3.md "typed GDScript" ≠ godot.md:3 "C#"'),

 dict(id='B07', src='B06', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=4.2,
  narration=OLD['B06']['narration'], cues=OLD['B06']['cues'],
  props=board('B06', eyebrow='Issue 2 · arm64 Mac', heading='The install fails on a Mac.', headingP='Fails on a Mac.', spark='Only the list is wrong.'),
  show='requirements.txt with the two GPU lines marked; the captured arm64 terminal (two errors, then onnxruntime installs); setup.md:81; the CPU fallback line'),

 dict(id='B08', src='B07', act='BODY', pattern='WalkerBoard', tag='OBSERVED', tail=2.8,
  narration=OLD['B07']['narration'], cues=OLD['B07']['cues'],
  props=board('B07', eyebrow='Issue 3 · tests and CI', heading='No safety net.', spark='Nothing would catch it.'),
  show='tests/ and .github/ → not found; the "checked and ruled out" card: 0 placeholders across all 6 combinations'),

 dict(id='B09', src='B08', act='BODY', pattern='WalkerBoard', tag='PROPOSED', tail=5.5,
  narration=OLD['B08']['narration'], cues=OLD['B08']['cues'],
  props=board('B08', eyebrow='Proposal · not merged', heading='Three small fixes.', spark='Follow the engine.'),
  show='fix card 1: problem on the left, the proposed fix on the right; the maintainer decision carries a PENDING tag'),

 dict(id='B10', src='B09', act='BODY', pattern='WalkerBoard', tag='PROPOSED', tail=4.5,
  narration=OLD['B09']['narration'], cues=OLD['B09']['cues'],
  props=board('B09', eyebrow='Proposal · not merged', heading='Three small fixes.', spark='GPU only where it works.'),
  show='fix card 2: the platform-marked requirements lines and the setup.md note'),

 dict(id='B11', src='B10', act='BODY', pattern='WalkerBoard', tag='PROPOSED', tail=4.5,
  narration=OLD['B10']['narration'], cues=OLD['B10']['cues'],
  props=board('B10', eyebrow='Proposal · not merged', heading='Three small fixes.', spark='Test every publish.'),
  show='fix card 3: the publish smoke test, four steps, run as a GitHub Action on every PR'),

 dict(id='B12', src='B11', act='BODY', pattern='WalkerBoard', tag='PENDING', tail=3.0,
  narration=OLD['B11']['narration'], cues=OLD['B11']['cues'],
  props=board('B11', eyebrow='Next · waiting on maintainers', heading='Evidence, approval, code.', spark='Nothing merged yet.'),
  show='four numbered next steps; the closing status card: issues drafted · fixes proposed · nothing merged yet'),

 dict(id='B13', act='VERDICT', pattern='ClaudeVerdictArtifact', tail=1.4,
  narration=("Recap. Walker publishes the instructions an AI agent builds a game from. The design text names Godot for "
             "every engine, the install fails on a Mac, and nothing tests a publish. Three fixes are proposed, and none "
             "of them is merged."),
  props=dict(artifactTitle='Recap', artifactHeading='Evidence first, then approval', brandLabel=HANDLE,
             artifactLines=['Issue 1: the design text names Godot for every engine.',
                            'Issue 2: GPU-only packages block a Mac install.',
                            'Issue 3: no tests or CI to catch a bad publish.',
                            'Three fixes proposed; nothing merged yet.']),
  show='recap artifact page: the three issues and the status of the fixes'),

 dict(id='B14', act='HANDOFF', pattern='ClaudeComposerAsk', tail=1.0,
  narration=("Your turn. Paste this into Claude: Here is an open-source project I use. Read its contributing guide first. "
             "Then help me reproduce one real problem from a clean install, show me the exact commands and output, and "
             "draft an issue with a fix marked as a proposal, not a pull request. Watch two things in the answer: whether "
             "it reads the rules before it suggests any code, and whether every claim comes with a command you can run "
             "yourself. That's the difference between a review and an opinion."),
  props=dict(greeting='Your turn.', topic=KICKER, segment='Check One Project',
             command=("Here is an open-source project I use: [paste the repo link]. Read its contributing guide first. "
                      "Then help me reproduce one real problem from a clean install, show me the exact commands and output, "
                      "and draft an issue with a fix marked as a proposal, not a pull request."),
             runningText='paste this into Claude…',
             output=['Look for: the contributing rules read before any code.',
                     'Look for: a command you can run behind every claim.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Your Turn composer types the suggested prompt; two "look for" lines'),

 dict(id='B15', act='OUTRO', pattern='ChannelTitleOutro', tail=1.0,
  narration=f'{LONG_TITLE} Humanitarians AI.',
  props=dict(title=LONG_TITLE, handle=HANDLE, logo=LOGO),
  show='title-restate outro with the Humanitarians AI wordmark and @HumanitariansAI'),
]

PORTRAIT_SHORT = {'B01': ('Walker · what it is', 'One script.'), 'B02': ('Walker · published', 'Four pieces.'), 'B03': ('Walker · the rule', 'Evidence first.'), 'B04': ('Walker · method', 'Six repos, one Mac.'), 'B05': ('Issue 1 · Bevy repo', 'Wrong engine.'), 'B06': ('Issue 2 · arm64 Mac', 'The list is wrong.'), 'B07': ('Issue 3 · tests, CI', 'Nothing catches it.'), 'B08': ('Proposal · not merged', 'Follow the engine.'), 'B09': ('Proposal · not merged', 'GPU where it works.'), 'B10': ('Proposal · not merged', 'Test every publish.'), 'B11': ('Next · maintainers', 'Nothing merged yet.')}   # one line each on the 9:16 frame

QC_OUTRO = {'sparse_by_design': True, 'sparse_reason': ('Subscribe outro (OutroCTA): one title line, the Subscribe '
            'pill and the handle on the cream ground, by design, as in the current HAI reels.')}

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
            props['logos'] = WC.LOGOS
            props['eyebrowP'], props['sparkP'] = PORTRAIT_SHORT[spec.get('src', spec['id'])]
            for page in props.get('pages', []):          # landscape flow-box widths (sans text is set per skin)
                for blk in page['blocks']:
                    if blk.get('k') == 'flow' and blk.get('wrap') and spec.get('_flow_w'):
                        for it, w in zip(blk['items'], spec['_flow_w']):
                            it['w'] = w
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
        'captions': False, 'caption_policy': 'none', 'greeting_language': 'Swedish (Hej)',
        'pronounce': {'Yeshwanth': 'jˈɛʃwənθ', 'Balaji': 'bəlˈɑːʤi', 'Bevy': 'bˈɛvi', 'Codex': 'kˈoʊdɛks'},
        'audience': 'students and faculty: a contribution review of Walker, evidence first',
        'source': f'Walker (github.com/nikbearbrown/walker) origin/main {WC.REV}; evidence/run_evidence.sh',
        'format_reference': 'skills/make/ai-explainer/SKILL.md spine; same bookends as claude-hai-llm-trust',
        'note': ('Supplied brief used as content only. Every excerpt and terminal line is verbatim from evidence/repo.txt '
                 'and evidence/pip.txt; nothing is merged. No paid calls, no upload.'),
        'tags': ['Walker', 'contribution review', 'Godot', 'Bevy', 'Babylon.js', 'pip', 'CI', 'Kokoro'],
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
