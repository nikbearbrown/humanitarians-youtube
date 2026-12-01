"""Finish the `./art vertical` plan for this reel.

    python3 make_vertical.py

`./art vertical` rewires every beat to its *916 composition (WalkerBoard916, BrutalistHesitantWriter916,
ClaudeComposerAsk916, ClaudeVerdictArtifact916, ChannelTitleOutro916). This copies the parent's padded audio (the exact beat lengths) and props
(cues, durations, portrait pages), sets the portrait canvas, and sizes the hesitant writer for 9:16
(the portrait writer card allows 12 words, counting the corrected phrase).
"""
import json
import shutil
from pathlib import Path

REEL = Path(__file__).resolve().parent
parent = {b['beat_id']: b for b in json.loads((REEL / 'beat_sheet.json').read_text())['beats']}
path = REEL / 'vertical/beat_sheet.json'
sheet = json.loads(path.read_text())
(REEL / 'vertical/audio').mkdir(exist_ok=True)
for b in sheet['beats']:
    pb = parent[b['beat_id']]
    shutil.copy2(REEL / pb['audio_file'], REEL / 'vertical' / pb['audio_file'])
    b['audio_file'] = pb['audio_file']
    b['actual_duration_s'] = pb['actual_duration_s']
    pattern = pb['shot']['remotion']['pattern']
    b['shot']['remotion']['pattern'] = pattern if pattern.endswith('916') else pattern + '916'
    b['shot']['remotion']['props'] = json.loads(json.dumps(pb['shot']['remotion']['props']))
    if pattern == 'BrutalistHesitantWriter':
        props = b['shot']['remotion']['props']
        props.update(fontSize=150, lineSpacing=1.5)
        final = props['text'].replace(props['triggerWords'], props['replacementWords'])
        assert len(props['text'].split()) <= 12 and len(final.split()) <= 12, 'portrait writer: 12 words max'
    if b['beat_id'] == 'B12':   # a bare "→" reads as a sub-floor text run on the portrait canvas (GATE T)
        for page in b['shot']['remotion']['props'].get('pagesP', []):
            for blk in page['blocks']:
                for it in blk.get('items', []):
                    if isinstance(it.get('t'), str):
                        it['t'] = it['t'].replace('After approval → focused PR', 'After approval: one focused PR')
    if b['beat_id'] == 'B02':   # engine / agent logos are images: their separate grey faces are not typography
        b['qc'] = {'typography_regions': [
            {'box': [0.0, 0.0, 1.0, 0.31], 'label': 'bug, status tag, eyebrow, headline, ENGINES label'},
            {'box': [0.155, 0.31, 1.0, 0.75], 'label': 'engine and agent names (logo column excluded)'},
            {'box': [0.0, 0.75, 1.0, 1.0], 'label': 'spark caption'}],
            'typography_reason': ('Portrait B01 samples the engines/agents page; the Godot, Bevy, Babylon.js, Claude Code '
                                  'and Codex marks are images whose separate faces read as sub-floor runs. All text, '
                                  'including the AGENTS label, stays in the checked regions.'),
            'typography_fill': '#FAF9F5'}
    if b['beat_id'] == 'B13':   # the shared portrait verdict card sets small type; fuller lines fill the tall frame
        b['shot']['remotion']['props']['artifactLines'] = [
            'Walker publishes the instructions an AI agent builds a game from, for three engines and two agents.',
            'Issue 1: the design text tells every engine to use Godot and typed GDScript.',
            'Issue 2: two GPU-only packages stop the install on a Mac; the CPU package works.',
            'Issue 3: there are no tests and no CI, so nothing would catch a bad publish.',
            'Three fixes are proposed, and the Godot default is a maintainer decision.',
            'Nothing is merged yet: evidence first, approval second, code third.']
md = sheet['metadata']
md['width'], md['height'], md['aspect_ratio'] = 2160, 3840, '9:16'
md['note'] = md.get('note', '') + ' Vertical companion: every beat re-rendered with its native *916 composition; same narration and timing.'
path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
for f in ('SHOTLIST.md', 'FACTCHECK.md', 'PROMPTS.md', 'SOURCES.md', 'script.md'):
    if (REEL / f).exists():
        shutil.copy2(REEL / f, REEL / 'vertical' / f)
print('vertical sheet ready:', len(sheet['beats']), 'beats')
