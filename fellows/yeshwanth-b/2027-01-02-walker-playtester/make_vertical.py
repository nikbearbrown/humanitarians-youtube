"""Finish the `./art vertical` plan for this reel.

    python3 make_vertical.py

`./art vertical` rewires every beat to its *916 composition (WalkerBoard916, BrutalistHesitantWriter916,
ClaudeComposerAsk916, ClaudeVerdictArtifact916, ChannelTitleOutro916). This copies the parent's padded audio (the exact
beat lengths) and props (cues, durations, portrait pages), sets the portrait canvas, and sizes the hesitant writer for 9:16.
"""
import json
import shutil
from pathlib import Path

REEL = Path(__file__).resolve().parent
PORTRAIT_BLUF = 'Play the game.\nReport what to fix.\nFix it. Play again.'
assert len(PORTRAIT_BLUF.split()) <= 12
PORTRAIT_OUTRO = 'Walker:\nThe Playtester,\nProposed'
PORTRAIT_RECAP = [   # the same points, in fuller lines for the tall card
    'One command plays any Godot game with real clicks and key presses',
    'One report shows what works and what to fix; a test that was not run says so',
    'The agent fixes what it found, then plays again',
    'A person still decides if it’s good',
    'Next: build it, then test it on my 7 games. Target: 6 of 7 known findings',
]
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
        assert props['mistakeRate'] == 0 and props['triggerWords'] == '', 'B01 types cleanly'
        props.update(text=PORTRAIT_BLUF, fontSize=150, lineSpacing=1.5)
    if b['beat_id'] == 'B15':
        b['shot']['remotion']['props']['title'] = PORTRAIT_OUTRO
    if b['beat_id'] == 'B13':   # the portrait recap card sets small type; fuller lines (same points, each sourced) fill the frame
        b['shot']['remotion']['props']['artifactLines'] = PORTRAIT_RECAP
        b['shot']['remotion']['props']['textScale'] = 1.6
md = sheet['metadata']
md['width'], md['height'], md['aspect_ratio'] = 2160, 3840, '9:16'
md['note'] = md.get('note', '') + ' Vertical companion: every beat re-rendered with its native *916 composition; same narration and timing.'
path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
print('vertical sheet ready:', len(sheet['beats']), 'beats')
