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
PORTRAIT_BLUF = 'Mac fix: live.\nAsset ledger: live.\nSpend budget: proposed.'
assert len(PORTRAIT_BLUF.split()) <= 12
PORTRAIT_OUTRO = 'Walker Update:\nTwo Updates\nLive, a Third\nProposed'   # hand-set breaks for the narrow frame
PORTRAIT_RECAP = [
    "Installs on a Mac: PR #2, merged into Walker's main on 17 Dec; macOS now gets onnxruntime with Core ML",
    'Receipt per asset: PR #4, merged 18 Dec; every call that saves a file or spends money adds one line to design/asset-ledger.jsonl',
    'Total spend in one command: asset_gen.py ledger prints the sources table and "Total spend: 51¢ across 5 paid calls"',
    'Checked again on main 1468f11: 19/19 edge cases, 6/6 publish targets, a clean Mac install',
    'Licenses read UNKNOWN until a person confirms them; an UNKNOWN license does not ship',
    'Spend budget: proposed in Issue #5 (open), not built yet; next, build it and test it offline',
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
