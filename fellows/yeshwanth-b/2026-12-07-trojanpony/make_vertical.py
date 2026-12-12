"""Finish the `./art vertical` plan for this reel.

    python3 make_vertical.py

`./art vertical` rewires every beat to its *916 composition (Poison*916, BrutalistHesitantWriter916,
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
    if b['beat_id'] == 'B11':   # the shared portrait verdict card sets small type; fuller lines fill the tall frame
        b['shot']['remotion']['props']['artifactLines'] = [
            'TrojanPony: look-alike “improved” copies of popular coding-agent skills and plugins, since July 2026.',
            'Each fake works like the original and hides a Windows payload that installs the MopsStealer trojan.',
            '487 public GitHub repos carried the kit (AIR Research, checked 26 November 2026).',
            'Trending stars were most likely bought; three PASS audits on skills.sh did not catch it.',
            'A skill is code, and it runs with your user privileges.',
            'Install from the original author, read the files first, and trust the source, not the stars.',
            'If one ran: reimage the machine, rotate every credential from a clean device (GitHub first), check your GitHub security log.']
md = sheet['metadata']
md['width'], md['height'], md['aspect_ratio'] = 2160, 3840, '9:16'
md['note'] = md.get('note', '') + ' Vertical companion: every beat re-rendered with its native *916 composition; same narration and timing.'
path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
for f in ('SHOTLIST.md', 'FACTCHECK.md', 'PROMPTS.md', 'SOURCES.md', 'script.md'):
    if (REEL / f).exists():
        shutil.copy2(REEL / f, REEL / 'vertical' / f)
print('vertical sheet ready:', len(sheet['beats']), 'beats')
