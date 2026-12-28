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
# The portrait writer: same three claims, no arrow glyphs (they fall under the portrait size floor), 12 words at most.
PORTRAIT_BLUF = 'You set the limit.\nThe agent stops and asks.\nCharges counted once.'
assert len(PORTRAIT_BLUF.split()) <= 12
PORTRAIT_OUTRO = 'Walker:\nThe Spend\nBudget, Built\nand Tested'   # hand-set breaks for the narrow frame
PORTRAIT_RECAP = [
    'One setting, ASSET_GEN_BUDGET_CENTS, caps the spend; 200 means $2.00, and with no budget set no call is refused',
    'A call that would go over is refused before the provider is contacted, so 0¢ is charged',
    'The agent stops and asks: on a 20¢ budget, a fresh agent made 2 of 4 images, spent 14¢ and asked what to do next',
    'Recorded charges are counted once, even when a job is resumed: model 30¢ + rig 25¢ = 55¢',
    'Tested offline with simulated providers: 46/46 budget checks, 64/64 charge checks, 6/6 publish targets',
    'Next: a 2¢ live check with a real key; PR #6 is open',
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
md = sheet['metadata']
md['width'], md['height'], md['aspect_ratio'] = 2160, 3840, '9:16'
md['note'] = md.get('note', '') + ' Vertical companion: every beat re-rendered with its native *916 composition; same narration and timing.'
path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
print('vertical sheet ready:', len(sheet['beats']), 'beats')
