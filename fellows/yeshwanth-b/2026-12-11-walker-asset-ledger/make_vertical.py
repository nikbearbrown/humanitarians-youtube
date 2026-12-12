"""Finish the `./art vertical` plan for this reel.

    python3 make_vertical.py

`./art vertical` rewires every beat to its *916 composition (WalkerBoard916, BrutalistHesitantWriter916,
ClaudeComposerAsk916, ClaudeVerdictArtifact916, ChannelTitleOutro916). This copies the parent's padded audio (the exact
beat lengths) and props (cues, durations, portrait pages), sets the portrait canvas, and sizes the hesitant writer for 9:16.
The writer types its three lines cleanly (no corrections), so the line count, not a word count, sets its size.
"""
import json
import shutil
from pathlib import Path

REEL = Path(__file__).resolve().parent
PORTRAIT_BLUF = 'Every asset: a receipt.\n1 command: credits, spend.\n0 paid credits used.'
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
        # GATE T caps the portrait writer at 12 words, and its arrow / middot glyphs fall under the 72 px portrait floor,
        # so 9:16 types the same three claims in 12 words without them (16:9 keeps the brief's exact lines).
        props.update(text=PORTRAIT_BLUF, fontSize=150, lineSpacing=1.5)
        assert len(PORTRAIT_BLUF.split()) <= 12
    if b['beat_id'] == 'B13':   # the portrait recap card sets small type; fuller lines (same five points, each sourced) fill the frame
        b['shot']['remotion']['props']['artifactLines'] = [
            'Receipt per asset: every call that saves a file or spends money adds one line to design/asset-ledger.jsonl',
            'Credits + spend in one command: asset_gen.py ledger prints the sources table and "Total spend: 51¢ across 5 paid calls"',
            '19/19 edge cases, 60 parallel writes all valid JSON, 6/6 publish targets, and an end-to-end run ✓',
            '1 improvement: a rig timeout now records its model and its cost (55¢), the same way GLB jobs already did',
            'Next: a 2¢ live check from RECORD.md section 6, then the pull request for Issue #3',
            'Tests ran offline with simulated provider calls · 0 paid credits used']
md = sheet['metadata']
md['width'], md['height'], md['aspect_ratio'] = 2160, 3840, '9:16'
md['note'] = md.get('note', '') + ' Vertical companion: every beat re-rendered with its native *916 composition; same narration and timing.'
path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
print('vertical sheet ready:', len(sheet['beats']), 'beats')
