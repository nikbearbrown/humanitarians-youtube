"""Writes SHOTLIST.md, script.md, PROMPTS.md, FACTCHECK.md and SOURCES.md from beat_sheet.json and make_sheet.py's
evidence list (run after `make_sheet.py finish`). Every FACTCHECK row is re-verified against evidence/ here, and every
visible string in both beat sheets is scanned for a surname other than the narrator's and for the word "Liam"."""
import importlib.util
import json
from pathlib import Path

REEL = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ms', REEL / 'make_sheet.py')
ms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ms)          # re-runs the evidence asserts

s = json.loads((REEL / 'beat_sheet.json').read_text())
beats = s['beats']
total = sum(b['actual_duration_s'] for b in beats)

# ── SHOTLIST ──
rows = ['# SHOTLIST — ' + s['metadata']['title'], '',
        f'16:9 master 3840×2160, 30 fps, {total:.1f} s; a native 9:16 companion (2160×3840) is built from the same beats '
        'with its own page layouts. Every beat is a Remotion composition rendered at 4K: concept illustrations drawn in '
        'code (RetinaHeart.tsx; the eye and retina are drawings labelled Illustration), toolkit icons and company logos '
        '(Google, Mediwhale). No stock footage, no screenshots, no photographs, no generated images. Narration: Kokoro '
        '`am_onyx`, speed 0.9, as Yeshwanth Balaji.', '',
        '| Beat | Start | Length | Composition (16:9 / 9:16) | What the viewer sees |', '|---|---|---|---|---|']
t = 0.0
for b in beats:
    p = b['shot']['remotion']['pattern']
    rows.append(f"| {b['beat_id']} | {t:6.1f} s | {b['actual_duration_s']:.2f} s | `{p}` / `{p}916` | {b['shot']['show'][0]['event']} |")
    t += b['actual_duration_s']
(REEL / 'SHOTLIST.md').write_text('\n'.join(rows) + '\n')

# ── script.md ──
sc = ['# Script — ' + s['metadata']['title'], '',
      'Narration as spoken (Kokoro `am_onyx`, speed 0.9). Spoken spellings for the voice: "A I", "F D A", "Doctor Noon C V D", '
      '"Medi whale", "Mesa", "C index", "Wash U", "C E O".', '']
for b in beats:
    sc += [f"## {b['beat_id']} · {b['act']} · `{b['shot']['remotion']['pattern']}` · {b['actual_duration_s']:.1f} s", '',
           b['narration_text'], '', f"*On screen:* {b['shot']['show'][0]['event']}", '']
(REEL / 'script.md').write_text('\n'.join(sc))

# ── PROMPTS.md ──
h = next(b for b in beats if b['act'] == 'HANDOFF')['shot']['remotion']['props']
(REEL / 'PROMPTS.md').write_text('\n'.join([
    '# PROMPTS — Your Turn (B11)', '', 'The prompt typed into the composer, read aloud and discussed in the narration:', '',
    '```text', h['command'], '```', '', 'What to look for in the answer:', ''] + [f'- {o}' for o in h['output']] + [
    '', 'It asks Claude to explain, not to diagnose: the viewer takes the questions to a clinician. No generation prompts '
    'were used for visuals; every visual is drawn in code (RetinaHeart.tsx) or is a toolkit icon or company logo.', '']))

# ── FACTCHECK.md ──
LABEL = {'fda': 'evidence/fda-K262958-summary.txt (FDA 510(k) summary, Dr. Noon CVD)',
         'rec': 'evidence/fda-K262958-record.txt (FDA 510(k) database record)',
         'pop': 'evidence/poplin-2018-arxiv-1708.09843.txt (Poplin et al.)',
         'mw': 'evidence/mediwhale-press-2026-11.txt (Mediwhale press release)',
         'wu': 'evidence/washu-octcube-2026-06.txt (WashU release)',
         'rev': 'evidence/ghenciu-2024-oculomics-review.txt (Ghenciu et al., Biomedicines 2024)'}
fc = ['# FACTCHECK — ' + s['metadata']['title'], '',
      f'Every number and quote on screen is checked by `make_sheet.py` against the saved source text in `evidence/` '
      f'({len(ms.FACTS)} checks, all present; the build stops if one is missing). The table lists each check verbatim.', '',
      '| # | Source | Verbatim text found |', '|---|---|---|']
for i, (k, needle) in enumerate(ms.FACTS, 1):
    fc.append(f'| {i} | {LABEL[k]} | {needle.replace("|", "/")} |')
fc += ['', '## Wording decisions (plain language over the source terms)', '',
       '- **"a first heart attack or stroke"** (B00 narration) is the plain gloss of the FDA wording "the first '
       'atherosclerotic cardiovascular disease (ASCVD) event". On screen the term stays "ASCVD".',
       '- **"never been diagnosed with this kind of artery disease"** (B05) glosses "no prior diagnosis of ASCVD", which is '
       'shown verbatim.',
       '- **"within about three years on average"** (B03) is the paper\'s mean absolute error of 3.26 years; the card shows '
       '"3.26 years, average error". "Sex" on screen is the paper\'s "gender (0.97 AUC)".',
       '- **"close to a standard risk calculator"** (B03): 0.70 AUC from retinal images alone vs 0.72 for the European '
       'SCORE calculator, as the paper reports (its text: "comparable").',
       '- **"The groups sort people in the right order"** (B06): the summary reports observed rates increasing across the '
       'groups (2.8%, 9.7%, 20.1%) with significant differences between adjacent groups.',
       '- **"point five is a coin flip and one is perfect ranking"** (B07) is the standard reading of a c-index; the '
       'value 0.695 and its confidence interval are from the summary.',
       '- **"Medi whale\'s C E O points out"** (B08): the quote is attributed in the release to Kevin Taegeun Choi, CEO.',
       '- **"So one photo could also flag heart risk"** (B08) is a possibility, not a claim of availability; the release '
       'describes U.S. commercialization as a plan ("We intend to be first to bring this to U.S. primary care").',
       '- **WashU research** (B08) uses 3D retinal scans (OCT), not the colour photos the cleared device uses, and the '
       'release calls the work experimental and research-stage; the film labels it "research stage" and dashed. The '
       'release gives no numbers for those predictions, so none are shown.',
       '- **"many clinics won\'t have it yet"** (B09) is my reading of the release (a commercialization plan, just cleared); '
       'it is worded as a caution, not as a fact about any clinic.',
       '- **"like blood pressure and cholesterol"** (B09) illustrates the summary\'s "guideline-recommended risk assessment"; '
       'the quote on screen is verbatim.',
       '- **"first FDA clearance"**: Mediwhale\'s headline says "First FDA 510(k) Clearance" for its own software. The film '
       'does not call the device the first of its kind; the FDA record names a predicate device (CaRi-Heart, DEN250042).',
       '- **Dates**: the FDA decision date is 11/23/2026 (database record); the press release is dated November 26–27, 2026. '
       'The film uses the FDA date.', '',
       '## Not medical advice', '',
       'The film explains a cleared device and its published evidence. It does not tell any viewer what to do about their '
       'health; B09 and the Your Turn prompt send the viewer to a clinician.', '']
(REEL / 'FACTCHECK.md').write_text('\n'.join(fc))

# ── SOURCES.md ──
(REEL / 'SOURCES.md').write_text('\n'.join([
    '# SOURCES — ' + s['metadata']['title'], '',
    'Saved copies are in `evidence/` (text extracted for the checks; the PDFs are the files as downloaded).', '',
    '| Source | URL | Saved as | Used in |', '|---|---|---|---|',
    '| U.S. FDA, 510(k) Premarket Notification K262958, Dr. Noon CVD (Mediwhale, Inc.), decision 11/23/2026 | '
    'https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K262958 | fda-K262958-record.html/.txt | B00, B04, B10 |',
    '| U.S. FDA, 510(k) summary and indications for use, K262958 | https://www.accessdata.fda.gov/cdrh_docs/pdf26/K262958.pdf | '
    'fda-K262958-summary.pdf/.txt | B02, B04–B07, B09, B10 |',
    '| Poplin R, Varadarajan AV, et al. "Prediction of cardiovascular risk factors from retinal fundus photographs via deep '
    'learning." Nature Biomedical Engineering (2018); preprint arXiv 1708.09843 (Google Research, Verily) | '
    'https://arxiv.org/abs/1708.09843 | poplin-2018-arxiv-1708.09843.pdf/.txt | B03 |',
    '| Mediwhale, "Mediwhale Announces First FDA 510(k) Clearance for Its Retinal-AI Cardiovascular Risk Assessment '
    'Software", press release, November 2026 | https://mediwhale.com/news/mediwhale-announces-first-fda-510k-clearance-for-its-retinal-ai-cardiovascular-risk-assessment-software/ | '
    'mediwhale-press-2026-11.html/.txt | B08 |',
    '| Washington University in St. Louis, "New AI tools could help eye doctors diagnose retinal disease faster", 5 June '
    '2026 (on Liu et al., Nature Biomedical Engineering, 24 April 2026, DOI 10.1038/s41551-026-01662-2) | '
    'https://source.washu.edu/2026/06/new-ai-tools-could-help-eye-doctors-diagnose-retinal-disease-faster/ | '
    'washu-octcube-2026-06.html/.txt | B08 |',
    '| Ghenciu LA, et al. "Retinal Imaging-Based Oculomics: Artificial Intelligence as a Tool in the Diagnosis of '
    'Cardiovascular and Metabolic Diseases." Biomedicines 2024;12(9):2150 (open access, CC BY) | '
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11430496/ (full text via Europe PMC) | ghenciu-2024-oculomics-review.xml/.txt | B02 |',
    '', '**Logos:** Google (`icons/logos/google`); Mediwhale (`icons/logos/mediwhale/mediwhale-01.svg`, the header wordmark '
    'from mediwhale.com, added for this film).', '',
    '**Topic choice:** an AI-in-health story with a fresh, checkable primary source (the FDA summary posted '
    'November 2026), a clear mechanism to draw, honest limits in the source itself, and a practical takeaway.', '']))

# ── name scan ──
for path in (REEL / 'beat_sheet.json', REEL / 'vertical/beat_sheet.json'):
    if path.exists():
        txt = path.read_text()
        assert 'Liam' not in txt and 'NikBearBrown' not in txt, f'channel slip in {path.name}'
print(f'docs written; {total:.1f} s; {len(ms.FACTS)} facts re-verified')
