"""Builds beat_sheet.json for claude-hai-retina-heart — "What Your Eyes Say About Your Heart: AI That Reads the Retina"
(ai-explainer, claude-hai: Yeshwanth Balaji, @HumanitariansAI), on the repo's ai-explainer spine
(skills/make/ai-explainer/SKILL.md), with the same bookends as the earlier claude-hai films:
cold open (ClaudeComposerAsk, "Ola, Yeshwanth") → hesitant-writer BLUF → Claude-palette concept body (RetinaHeart.tsx)
→ verdict artifact page → HANDOFF (Your Turn) → title-restate outro (ChannelTitleOutro, serif handle, no logo).

    python3 make_sheet.py author    # narration + shots (before Kokoro); checks every on-screen value against evidence/
    python3 make_sheet.py finish    # after Kokoro: pad audio, set durations, place cues on the spoken phrases

Primary sources, saved in evidence/: the FDA 510(k) summary and database record for Dr. Noon CVD (K262958); Poplin et
al. 2018 (arXiv 1708.09843, published in Nature Biomedical Engineering); Mediwhale's press release (Nov 2026); the WashU
release on OCTCube-M (June 2026); Ghenciu et al. 2024, the oculomics review (Biomedicines). The retina and eye are
drawings, labelled "Illustration". Spoken spellings for the TTS: "A I", "F D A", "Doctor Noon C V D", "Medi whale",
"Mesa", "C index", "Wash U", "C E O".
"""
import base64
import copy
import json
import math
import re
import subprocess
import sys
from pathlib import Path

REEL = Path(__file__).resolve().parent
TOOLKIT = Path('/Users/yeshwanthbalaji/Documents/Brutalist_Updated')
EV = REEL / 'evidence'

SLUG = 'claude-hai-retina-heart'
LONG_TITLE = 'What Your Eyes Say About Your Heart: AI That Reads the Retina'
FPS = 30
HANDLE = '@HumanitariansAI'
KICKER = 'Irreducibly Human'   # claude-hai fixed kicker (beat_lint branding-kicker)


def uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(Path(path).read_bytes()).decode()


def logo(slug, n='01'):
    return uri(TOOLKIT / f'icons/logos/{slug}/{slug}-{n}.svg', 'image/svg+xml')


def icon(name):
    s = (TOOLKIT / f'icons/svg/{name}.svg').read_text()
    return re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', s, flags=re.S)


LOGO_NAMES = ['google', 'mediwhale']
ICON_NAMES = ['needle', 'droplet-off', 'calendar', 'gender-bigender', 'smoking', 'activity-heartbeat', 'heart-pulse',
              'heart', 'camera', 'stethoscope', 'brain', 'droplet', 'heartbeat', 'alert-triangle']
LOGOS = {k: logo(k) for k in LOGO_NAMES}
ICONS = {k: icon(k) for k in ICON_NAMES}


# ── evidence: every number and quote on screen must appear in a saved source (whitespace-normalised) ──
def norm(t):
    return re.sub(r'\s+', ' ', t.replace('​', ''))


SRC = {k: norm((EV / f).read_text()) for k, f in {
    'fda': 'fda-K262958-summary.txt', 'rec': 'fda-K262958-record.txt', 'pop': 'poplin-2018-arxiv-1708.09843.txt',
    'mw': 'mediwhale-press-2026-11.txt', 'wu': 'washu-octcube-2026-06.txt', 'rev': 'ghenciu-2024-oculomics-review.txt'}.items()}
FACTS = [
    ('rec', 'Decision Date 11/23/2026'), ('rec', 'Dr. Noon CVD'), ('rec', 'Mediwhale, Inc.'), ('rec', 'K262958'),
    ('fda', 'adults between ages 45 to 79 with no prior diagnosis of ASCVD'),
    ('fda', 'Topcon TRC-NW400 or Canon CR-2 AF'), ('fda', 'Prescription use only'),
    ('fda', 'color fundus photo images with patient age, and sex'),
    ('fda', 'AI model that analyzes retinal features relevant to ASCVD risk'),
    ('fda', 'A statistical model that incorporates age and sex'),
    ('fda', 'low (< 5%), moderate (≥ 5% to < 20%), or high (≥ 20%)'),
    ('fda', 'risk of occurrence of the first atherosclerotic cardiovascular disease (ASCVD) event within 10 years'),
    ('fda', 'The device is not intended to replace established cardiovascular risk assessment tools'),
    ('fda', 'Individuals identified as at increased risk should undergo further evaluation using guideline-recommended risk '
            'assessment and management approaches'),
    ('fda', 'without blood tests or invasive procedures'),
    ('fda', 'The pivotal analysis included 4,624 adults aged 45-79'), ('fda', 'Multi-Ethnic Study of Atherosclerosis (MESA)'),
    ('fda', 'First ASCVD events, n (%) 406 (8.8)'), ('fda', 'Follow-up, mean (SD), years 9.1 (2.2)'),
    ('fda', 'Low risk: 2.8%'), ('fda', 'Moderate risk: 9.7%'), ('fda', 'High risk: 20.1%'),
    ('fda', 'The c-index was 0.695 (95% CI 0.671–0.718)'),
    ('fda', 'Dr. Noon CVD tended to overestimate the observed 10-year ASCVD risk, particularly at higher estimated risk'),
    ('fda', 'observed ratio 1.12–1.14'), ('fda', 'observed ratio 0.58–0.71'), ('fda', '(n = 3,868)'),
    ('fda', 'Device performance in individuals with atrial fibrillation or heart failure has not been established'),
    ('pop', 'from 284,335 patients'), ('pop', 'age (within 3.26 years)'), ('pop', 'gender (0.97 AUC)'),
    ('pop', 'smoking status (0.71 AUC)'), ('pop', 'systolic blood pressure (within 11.23mmHg)'),
    ('pop', 'major adverse cardiac events (0.70 AUC)'), ('pop', 'the AUC of 0.72 (0.67, 0.76) for the European SCORE risk calculator'),
    ('pop', 'Google Research'),
    ('mw', 'Retinal cameras are already in primary care clinics across the United States, where they are used every day '
           'for diabetic eye exams'), ('mw', 'Kevin Taegeun Choi, CEO of Mediwhale'),
    ('wu', 'predicting outcomes such as heart attack, stroke and kidney failure based solely on retinal imaging'),
    ('wu', 'OCTCube-M'), ('wu', 'Nature Biomedical Engineering. April 24, 2026'), ('wu', 'experimental'),
    ('rev', 'The term “oculomics” originates from the combination of “oculo-”, referring to the eye, and “-omics”'),
    ('rev', 'non-invasive, and can yield high-resolution images of retinal vascularization'),
]
for k, needle in FACTS:
    assert norm(needle) in SRC[k], f'not in evidence ({k}): {needle}'

QUOTE_FDA = '“The device is not intended to replace established cardiovascular risk assessment tools.”'
QUOTE_FDA2 = ('“Individuals identified as at increased risk should undergo further evaluation using guideline-recommended '
              'risk assessment and management approaches.”')
QUOTE_MW = ('“Retinal cameras are already in primary care clinics across the United States, where they are used every day '
            'for diabetic eye exams.”')

BEATS = [
 dict(id='B00', act='ASK', pattern='ClaudeComposerAsk', tail=1.0,
  narration=("Ola, I'm Yeshwanth Balaji, from Humanitarians AI. Today: an A I that looks at a photo of the back of your "
             "eye, and estimates your risk of a first heart attack or stroke."),
  props=dict(greeting='Ola, Yeshwanth', topic=KICKER, segment='AI in Health · Retina to Heart',
             command='Can a photo of my eye tell me anything about my heart?',
             runningText='reading the FDA summary…',
             output=['Yes: a 10-year heart-risk group, from a retina photo plus age and sex.',
                     'FDA-cleared on 23 November 2026, for clinicians.',
                     'An estimate, not a diagnosis.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Claude composer greets "Ola, Yeshwanth" and types the question; three answer lines summarize the film'),

 dict(id='B01', act='BLUF', pattern='BrutalistHesitantWriter', lead=0.8, tail=1.5,
  narration=("A photo of your eye can't diagnose heart disease. But it can estimate your risk. A I reads the tiny blood "
             "vessels in the retina, and your doctor decides what to do with it."),
  props=dict(text="An eye photo can\ndiagnose heart disease.\nAI reads the vessels.\nYour doctor decides.",
             triggerWords='diagnose heart disease', replacementWords='estimate heart risk',
             fontSize=92, lineSpacing=1.3, charMs=22, mistakeRate=3, hesitateWithin=1, hesitateBetween=6,
             seed='retina-heart-2026-12-12', ink='#3D3929', accent='#D97757', bg='#FAF9F5', face='serif',
             align='center', brandLabel=HANDLE),
  show='the hesitant writer types "An eye photo can diagnose heart disease.", strikes "diagnose heart disease" and corrects it to "estimate heart risk"; then "AI reads the vessels." and "Your doctor decides."'),

 dict(id='B02', act='BODY', pattern='RetinaEye', tail=2.4,
  narration=("Why the eye? At the back of your eye is the retina, and its tiny blood vessels can be photographed "
             "directly. No needle, no blood test. Researchers call this field oculomics: using the eye as a window on "
             "the rest of the body."),
  cues=['Why the eye', 'At the back', 'tiny blood vessels', 'can be photographed', 'No needle', 'Researchers call'],
  props=dict(title='Why the eye?', vesselsLabel='blood vessels', discLabel='optic disc',
             chips=[dict(icon='needle', t='No needle'), dict(icon='droplet-off', t='No blood test')],
             term='Oculomics', termSub='“oculo-”, the eye, + “-omics”: the eye as a window on the body',
             source='Ghenciu et al., Biomedicines 2024; FDA K262958', sourceP=''),
  show='a drawn eye; a camera flash; the view moves through the pupil to a drawn retina whose blood vessels draw on; labels "blood vessels" and "optic disc"; "No needle", "No blood test"; the word "Oculomics" (labelled Illustration)'),

 dict(id='B03', act='BODY', pattern='RetinaSignals', tail=2.6,
  narration=("A landmark study came in 2018. A Google team trained a model on retinal photos from two hundred and "
             "eighty-four thousand patients. From the eye alone, it estimated age to within about three years on "
             "average, and sex, smoking and blood pressure. For major heart events it scored point seven zero, close to "
             "a standard risk calculator at point seven two."),
  cues=['A Google team', 'it estimated age', 'and sex', 'smoking and', 'blood pressure', 'For major heart',
        'close to a standard'],
  props=dict(title='What a retina photo revealed, 2018', titleP='What the retina revealed.', logo='google',
             study='Trained on 284,335 patients', studyP='Trained on 284,335 patients',
             cards=[dict(icon='calendar', label='Age', sub='average error', value='3.26 years'),
                    dict(icon='gender-bigender', label='Sex', sub='AUC', value='0.97'),
                    dict(icon='smoking', label='Smoking', sub='AUC', value='0.71'),
                    dict(icon='activity-heartbeat', label='Systolic blood pressure', labelP='Blood pressure',
                         sub='average error', value='11.23 mmHg'),
                    dict(icon='heart-pulse', label='Major heart events', labelP='Heart events',
                         sub='AUC; SCORE calculator 0.72', value='0.70')],
             note='AUC: 0.5 is chance, 1.0 is perfect.', noteP='AUC: 0.5 is chance, 1.0 is perfect.',
             source='Poplin et al., Nature Biomedical Engineering 2018 (arXiv 1708.09843)', sourceP='POPLIN ET AL., 2018'),
  show='Google mark; a drawn retina; "Trained on 284,335 patients"; five predictions land with their published numbers: age 3.26 years average error, sex AUC 0.97, smoking AUC 0.71, systolic blood pressure 11.23 mmHg, major heart events AUC 0.70 (SCORE calculator 0.72)'),

 dict(id='B04', act='BODY', pattern='RetinaPipeline', tail=2.6,
  narration=("Now it's a medical device. On November twenty-third, the F D A cleared Doctor Noon C V D, from the Korean "
             "company Medi whale. It takes a color photo of the retina, plus age and sex. An A I model reads the retina, "
             "a statistical model adds age and sex, and the result is one of three groups: low, moderate or high "
             "ten-year risk."),
  cues=['On November', 'It takes a color', 'plus age and sex', 'An A I model', 'a statistical model', 'low, moderate',
        'moderate or', 'or high'],
  props=dict(title='Now an FDA-cleared device', titleP='Now FDA-cleared.', logo='mediwhale',
             record=['Dr. Noon CVD', 'FDA 510(k) K262958', 'Decision date 11/23/2026'],
             recordP=['Dr. Noon CVD', 'FDA 510(k) K262958', 'Decided 11/23/2026'],
             inputs=['Color fundus photo', 'Age', 'Sex'], inputsP=['Retina photo', 'age', 'sex'],
             models=[dict(head='AI model', sub='analyzes retinal features relevant to ASCVD risk', subP='reads the retina'),
                     dict(head='Statistical model', sub='incorporates age and sex', subP='adds age and sex')],
             outTitle='10-year risk of a first ASCVD event', outTitleP='10-year risk',
             outs=[dict(label='Low', range='< 5%'), dict(label='Moderate', range='5% to < 20%'),
                   dict(label='High', range='≥ 20%')],
             source='FDA 510(k) database and summary, K262958', sourceP='FDA 510(K) K262958'),
  show='the FDA record card with the Mediwhale logo (Dr. Noon CVD, 510(k) K262958, decision date 11/23/2026); then the flow: color fundus photo + age + sex → AI model (retinal features) → statistical model (age and sex) → Low < 5%, Moderate 5% to < 20%, High ≥ 20% 10-year risk'),

 dict(id='B05', act='BODY', pattern='RetinaRows', tail=2.6,
  narration=("Who is it for? Adults forty-five to seventy-nine who have never been diagnosed with this kind of artery "
             "disease, photographed on one of two specific cameras. It's prescription only: an extra input for "
             "clinicians. And the F D A summary is clear: it's not meant to replace the standard risk tools."),
  cues=['Adults forty-five', 'who have never', 'photographed on', "It's prescription", 'And the F D A'],
  props=dict(title='Who it is for', titleP='Who it is for.',
             rows=[dict(icon='calendar', t='Adults 45 to 79'),
                   dict(icon='heart', t='No prior diagnosis of ASCVD'),
                   dict(icon='camera', t='Topcon TRC-NW400\nor Canon CR-2 AF camera', tP='Topcon TRC-NW400\nor Canon CR-2 AF'),
                   dict(icon='stethoscope', t='Prescription use only, for healthcare professionals', tP='Prescription use only')],
             quote=QUOTE_FDA, quoteBy='FDA 510(k) summary, K262958',
             quoteP='“not intended to replace established cardiovascular risk assessment tools”',
             quoteByP='FDA 510(K) SUMMARY, K262958', sourceP='FDA 510(K) SUMMARY, K262958'),
  show='four rows: adults 45 to 79; no prior diagnosis of ASCVD; Topcon TRC-NW400 or Canon CR-2 AF camera; prescription use only; then the FDA summary quote: "The device is not intended to replace established cardiovascular risk assessment tools."'),

 dict(id='B06', act='BODY', pattern='RetinaBars', tail=2.6,
  narration=("Does it work? It was tested on four thousand six hundred and twenty-four adults from a long-running U S "
             "heart study called Mesa, followed for about nine years, with four hundred and six first events. In the "
             "low group, two point eight percent had a first event. Moderate, nine point seven. High, twenty point one. "
             "The groups sort people in the right order."),
  cues=['It was tested', 'followed for', 'with four hundred', 'two point eight', 'Moderate, nine', 'High, twenty'],
  props=dict(title='Does it work? The MESA test', titleP='Does it work?',
             stats=[dict(n='4,624', t='adults, aged 45 to 79 (MESA)', tP='adults'),
                    dict(n='9.1 years', t='mean follow-up', tP='follow-up'),
                    dict(n='406', t='first ASCVD events', tP='first events')],
             chartTitle='Observed 10-year ASCVD event rate, by Dr. Noon CVD risk group',
             chartTitleP='Observed 10-year event rate',
             bars=[dict(label='Low', v=2.8, shown='2.8%'), dict(label='Moderate', v=9.7, shown='9.7%'),
                   dict(label='High', v=20.1, shown='20.1%')], vmax=22,
             source='FDA 510(k) summary K262958: MESA clinical validation', sourceP='FDA 510(K) SUMMARY, MESA'),
  show='cohort: 4,624 adults aged 45 to 79 (MESA), 9.1 years mean follow-up, 406 first ASCVD events; three bars grow to the observed 10-year event rate by risk group: Low 2.8%, Moderate 9.7%, High 20.1%'),

 dict(id='B07', act='BODY', pattern='RetinaLimits', tail=2.8,
  narration=("But it isn't perfect. Its C index is point six nine five. On this scale, point five is a coin flip and one "
             "is perfect ranking. It also tends to overestimate risk, especially at the high end, while the American "
             "Heart Association's Prevent equations underestimated risk in the same people. And its performance in "
             "people with atrial fibrillation or heart failure hasn't been established."),
  cues=['Its C index', 'point six nine five', 'It also tends', 'overestimate', 'the American', 'And its performance'],
  props=dict(title='Good, not perfect', titleP='Good, not perfect.',
             cLabel='C-index', cValue=0.695, cShown='0.695', cSub='95% CI 0.671–0.718', lo='0.5 chance', hi='1.0 perfect',
             calTitle='Calibration: predicted / observed 10-year risk (n 3,868)', calTitleP='Predicted vs observed risk',
             ranges=[dict(label='Dr. Noon CVD', a=1.12, b=1.14, shown='1.12–1.14', verdict='overestimates'),
                     dict(label='AHA PREVENT', a=0.58, b=0.71, shown='0.58–0.71', verdict='underestimates')],
             exact='1.0 exact', note='Not established in atrial fibrillation or heart failure.',
             noteP='Not established in atrial fibrillation or heart failure',
             source='FDA 510(k) summary K262958: MESA clinical validation', sourceP=''),
  show='a c-index scale from 0.5 (chance) to 1.0 (perfect); the marker moves to 0.695 (95% CI 0.671–0.718); a calibration axis around 1.0: Dr. Noon CVD 1.12–1.14 overestimates, AHA PREVENT 0.58–0.71 underestimates (n 3,868); "Not established in atrial fibrillation or heart failure."'),

 dict(id='B08', act='BODY', pattern='RetinaBloom', tail=2.8,
  narration=("Why could this bloom? Medi whale's C E O points out that retinal cameras are already in primary care "
             "clinics across the U S, used every day for diabetic eye exams. So one photo could also flag heart risk. "
             "And research is going further: a 2026 Wash U model predicted heart attack, stroke and kidney failure from "
             "retinal scans alone. That work is still experimental."),
  cues=['points out', 'So one photo', 'flag heart risk', 'heart attack', 'stroke and', 'kidney failure', 'That work'],
  props=dict(title='Why it could bloom', titleP='Why it could bloom.', logo='mediwhale',
             quote=QUOTE_MW, quoteBy='Kevin Taegeun Choi, CEO of Mediwhale, November 2026',
             quoteP='“Retinal cameras are already in primary care clinics across the United States”',
             quoteByP='MEDIWHALE CEO, NOV 2026',
             spokes=[dict(icon='heart-pulse', t='10-year heart risk', status='cleared'),
                     dict(icon='heartbeat', t='Heart attack', status='research'),
                     dict(icon='brain', t='Stroke', status='research'),
                     dict(icon='droplet', t='Kidney failure', status='research')],
             clearedLabel='FDA-cleared', researchLabel='research stage',
             researchSub='Research: WashU OCTCube-M, 3D retinal scans (OCT), Nature Biomedical Engineering, 24 April 2026',
             researchSubP='', source='', sourceP=''),
  show='the Mediwhale CEO quote card; a drawn retina with spokes: 10-year heart risk (FDA-cleared); heart attack, stroke, kidney failure (research stage, dashed); "Research: WashU OCTCube-M, 3D retinal scans (OCT), Nature Biomedical Engineering, 24 April 2026"'),

 dict(id='B09', act='BODY', pattern='RetinaRows', tail=2.8,
  narration=("So how can you use this? If you're forty-five to seventy-nine and already get retinal photos, for "
             "example for diabetes, ask whether a heart-risk read is offered. It's new, so many clinics won't have it "
             "yet. If you're told low, that's lower, not zero: two point eight percent still had an event. And high "
             "means more checks with your doctor, like blood pressure and cholesterol, not a diagnosis."),
  cues=["If you're forty", "If you're told", 'And high means', 'like blood pressure'],
  props=dict(title='How to use it', titleP='How to use it.',
             rows=[dict(num='1', t='Aged 45 to 79 and getting retinal photos? Ask if a heart-risk read is offered.',
                        sub='It is new: many clinics will not have it yet.', tP='Ask if it is offered.',
                        subP='Ages 45 to 79; still new'),
                   dict(num='2', t='Low is lower, not zero.', sub='In the low group, 2.8% still had a first event.',
                        tP='Low is lower, not zero.', subP='2.8% still had an event'),
                   dict(num='3', t='High means more checks, not a diagnosis.',
                        sub='Blood pressure and cholesterol, with your doctor.', tP='High means more checks.',
                        subP='with your doctor')],
             quote=QUOTE_FDA2, quoteBy='FDA 510(k) summary, K262958',
             quoteP='“should undergo further evaluation”', quoteByP='FDA 510(K) SUMMARY',
             sourceP='FDA 510(K) SUMMARY, K262958'),
  show='three numbered steps: ask if a heart-risk read is offered (ages 45 to 79, still new); low is lower, not zero (2.8% in the low group still had a first event); high means more checks with your doctor; the FDA summary quote on further evaluation'),

 dict(id='B10', act='VERDICT', pattern='ClaudeVerdictArtifact', tail=1.4,
  narration=("Recap. A photo of your retina, plus age and sex, now gives an F D A cleared ten-year heart-risk group. In "
             "testing it sorted people in the right order, but it isn't perfect, and it errs on the high side. Use A I "
             "like this as a scaffold for your doctor, not a substitute. A clue from your eye, not a verdict."),
  props=dict(artifactTitle='Recap', artifactHeading='A clue from your eye, not a verdict.', brandLabel=HANDLE,
             artifactLines=['A retina photo, age and sex give a 10-year heart-risk group.',
                            'FDA-cleared 23 November 2026: adults 45 to 79, prescription only.',
                            'MESA test: 2.8%, 9.7%, 20.1% had first events, low to high.',
                            'C-index 0.695; it tends to overestimate risk.',
                            'A scaffold for your doctor, not a substitute.']),
  show='recap artifact page headed "A clue from your eye, not a verdict."'),

 dict(id='B11', act='HANDOFF', pattern='ClaudeComposerAsk', tail=1.0,
  narration=("Your turn. Paste this into Claude: I'm, and then your age, and my clinic offers a retinal photo that "
             "estimates my ten-year heart risk. Without giving medical advice, explain what a low, moderate or high "
             "result would mean, what this test can't tell me, and three questions I should ask my doctor. Then watch "
             "two things: does it say low means lower, not zero? And do its questions send you back to your doctor?"),
  props=dict(greeting='Your turn.', topic=KICKER, segment='Read a Retina Heart Score',
             command=("I'm [age] and my clinic offers a retinal photo that estimates my 10-year heart risk. Without giving "
                      "medical advice, explain what a low, moderate or high result would mean, what this test can't tell "
                      "me, and three questions I should ask my doctor."),
             runningText='paste this into Claude…',
             output=['Look for: low means lower risk, not zero.',
                     'Look for: questions that send you back to your doctor.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Your Turn composer types the suggested prompt; two "look for" lines'),

 dict(id='B12', act='OUTRO', pattern='ChannelTitleOutro', tail=1.0,
  narration='What Your Eyes Say About Your Heart. Humanitarians AI.',
  props=dict(title='What Your Eyes Say\nAbout Your Heart:\nAI That Reads the Retina', handle=HANDLE, handleStyle='serif', gap=150),
  show='title-restate outro with the @HumanitariansAI handle in the Claude serif'),
]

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
        if spec['pattern'].startswith('Retina'):
            props.update(handle=HANDLE, logos=LOGOS, icons=ICONS)
        b = {'beat_id': spec['id'], 'act': spec['act'], 'narration_text': spec['narration'],
             'voice': 'am_onyx', 'engine': 'kokoro',
             'estimated_duration_s': round(len(spec['narration'].split()) / 2.5, 1),
             'shot': {'type': 'GRAPHIC', 'source': 'remotion',
                      'remotion': {'pattern': spec['pattern'], 'props': props},
                      'show': [{'at': 0.0, 'event': spec['show']}]}}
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
        'captions': False, 'caption_policy': 'none', 'greeting_language': 'Portuguese (Ola)',
        'pronounce': {'Yeshwanth': 'jˈɛʃwənθ', 'Balaji': 'bəlˈɑːʤi'},
        'audience': 'students and curious non-specialists: calm, factual, show-don\'t-tell; when AI helps and when it does not',
        'source': ('FDA 510(k) K262958 summary and record (Dr. Noon CVD, decision 11/23/2026); Poplin et al. 2018 '
                   '(arXiv 1708.09843); Mediwhale press release (Nov 2026); WashU OCTCube-M release (Jun 2026); '
                   'Ghenciu et al. 2024 (Biomedicines) — all saved in evidence/'),
        'format_reference': 'skills/make/ai-explainer/SKILL.md spine; same bookends as claude-hai-trojanpony',
        'note': ('Topic chosen for the week: AI that estimates heart risk from a retina photo. Every on-screen number is '
                 'checked against evidence/ by make_sheet.py. The eye and retina are drawings labelled Illustration. '
                 'Not medical advice. No paid calls, no upload.'),
        'tags': ['oculomics', 'retina', 'heart risk', 'FDA', 'Dr. Noon CVD', 'Mediwhale', 'AI in health', 'Kokoro'],
    }, 'beats': beats}
    (REEL / 'beat_sheet.json').write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
    words = sum(len(b['narration_text'].split()) for b in beats)
    print(f'authored {len(beats)} beats, {words} words; {len(FACTS)} evidence facts verified')


def place(narration, phrase, lead, speech, total):
    dt = 0.0
    if isinstance(phrase, tuple):
        phrase, dt = phrase
    if isinstance(phrase, (int, float)):
        return round(total + phrase if phrase < 0 else phrase, 2)
    pos = narration.find(phrase)
    if pos < 0:
        raise SystemExit(f'cue phrase not in narration: {phrase!r}')
    return round(lead + speech * pos / len(narration) + dt, 2)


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
