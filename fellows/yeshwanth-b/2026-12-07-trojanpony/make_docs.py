"""Writes SHOTLIST.md from beat_sheet.json (run after make_sheet.py finish)."""
import json
from pathlib import Path
REEL = Path(__file__).resolve().parent
s = json.loads((REEL / 'beat_sheet.json').read_text())
total = sum(b['actual_duration_s'] for b in s['beats'])
rows = ['# SHOTLIST — ' + s['metadata']['title'], '',
        f'16:9 master 3840×2160, 30 fps, {total:.1f} s; a native 9:16 companion (2160×3840) is built from the same beats '
        'with its own page layouts. Every beat is a Remotion composition rendered at 4K: concept illustrations drawn '
        'in code (PoisonedSkills.tsx), toolkit icons and company logos, and one recorded read-only terminal check '
        '(evidence/indicators.txt); no stock footage, no screenshots, no generated images. The twin skill cards in '
        'B04 are labelled as an illustration; no malicious repo, account or developer is shown.', '',
        '| Beat | Start | Length | Composition | What the viewer sees |', '|---|---|---|---|---|']
t = 0.0
for b in s['beats']:
    rows.append(f"| {b['beat_id']} | {t:6.1f} s | {b['actual_duration_s']:.2f} s | `{b['shot']['remotion']['pattern']}` | {b['shot']['show'][0]['event']} |")
    t += b['actual_duration_s']
(REEL / 'SHOTLIST.md').write_text('\n'.join(rows) + '\n')
print('SHOTLIST.md', round(t, 1), 's')
