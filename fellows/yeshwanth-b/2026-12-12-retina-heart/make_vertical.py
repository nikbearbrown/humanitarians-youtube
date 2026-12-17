"""Finish the `./art vertical` plan for this reel.

    python3 make_vertical.py

`./art vertical` rewires every beat to its *916 composition (Retina*916, BrutalistHesitantWriter916,
ClaudeComposerAsk916, ClaudeVerdictArtifact916, ChannelTitleOutro916). This copies the parent's padded audio (the exact
beat lengths) and props (cues, durations, portrait text), sets the portrait canvas, gives the portrait writer its
12-word overview (BrutalistHesitantWriter916 is not exempt from the no-wordy-card rule), and gives the portrait verdict
card fuller lines so the tall frame is filled. Every portrait line comes from the same evidence as the 16:9 sheet.
"""
import json
import shutil
from pathlib import Path

REEL = Path(__file__).resolve().parent
PORTRAIT_WRITER = 'An eye photo can\ndiagnose heart disease.\nYour doctor decides.'
PORTRAIT_OUTRO = 'What Your Eyes\nSay About\nYour Heart:\nAI That Reads\nthe Retina'
PORTRAIT_VERDICT = [
    'A retina photo, plus age and sex, gives a 10-year heart-risk group: low, moderate or high.',
    'Dr. Noon CVD (Mediwhale): FDA 510(k) K262958, decision date 11/23/2026.',
    'For adults 45 to 79 with no prior diagnosis of ASCVD; prescription use only.',
    'MESA test, 4,624 adults: 2.8%, 9.7% and 20.1% had a first event, low to high.',
    'C-index 0.695; it tends to overestimate risk, most at the high end.',
    'Not established in people with atrial fibrillation or heart failure.',
    'A scaffold for your doctor, not a substitute.',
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
    props = b['shot']['remotion']['props']
    if pattern == 'BrutalistHesitantWriter':
        props.update(text=PORTRAIT_WRITER, fontSize=150, lineSpacing=1.5)
        final = props['text'].replace(props['triggerWords'], props['replacementWords'])
        assert len(props['text'].split()) <= 12 and len(final.split()) <= 12, 'portrait writer: 12 words max'
    if pattern == 'ClaudeVerdictArtifact':
        props['artifactLines'] = PORTRAIT_VERDICT
    if pattern == 'ChannelTitleOutro':
        props['title'] = PORTRAIT_OUTRO
md = sheet['metadata']
md['width'], md['height'], md['aspect_ratio'] = 2160, 3840, '9:16'
md['note'] = md.get('note', '') + ' Vertical companion: every beat re-rendered with its native *916 composition; same narration and timing.'
path.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
for f in ('SHOTLIST.md', 'FACTCHECK.md', 'PROMPTS.md', 'SOURCES.md', 'script.md'):
    if (REEL / f).exists():
        shutil.copy2(REEL / f, REEL / 'vertical' / f)
print('vertical sheet ready:', len(sheet['beats']), 'beats')
