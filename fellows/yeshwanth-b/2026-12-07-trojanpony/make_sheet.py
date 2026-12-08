"""Builds beat_sheet.json for claude-hai-trojanpony — "Poisoned AI Skills: The TrojanPony Attack on Claude Code"
(ai-explainer, claude-hai: Yeshwanth Balaji, @HumanitariansAI), on the repo's ai-explainer spine
(skills/make/ai-explainer/SKILL.md), with the same bookends as claude-hai-llm-trust and claude-hai-walker-weekly:
cold open (ClaudeComposerAsk, "Hi, Yeshwanth") → hesitant-writer BLUF → Claude-palette concept body (PoisonedSkills.tsx)
→ verdict artifact page → HANDOFF (Your Turn) → title-restate outro (ChannelTitleOutro, serif handle, no logo).

    python3 make_sheet.py author    # narration + shots (before Kokoro)
    python3 make_sheet.py finish    # after Kokoro: pad audio, set durations, place cues on the spoken phrases

The supplied 8-beat brief is content only; the format is the repo's. Facts follow the primary source, AIR Research's
report "TrojanPony" (26 Nov 2026), and Anthropic's "Plugin security and trust" page; FACTCHECK.md lists each claim
and where the brief's wording was tightened (26 November, not 29; "most likely bought"; four scheduled tasks; the
scanner names are not in the report). No malicious repo, account or developer is named or shown. The twin skill
cards are labelled as an illustration. evidence/check_indicators.sh is a read-only search of my own skill folders.
Spoken spellings for the TTS: "Trojan Pony", "Mops Stealer", "D L L", "E X E", "G T A six", "skills dot S H",
"Notepad plus plus", "gup dot X M L", "lib curl dot D L L", "P D Fs".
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

SLUG = 'claude-hai-trojanpony'
LONG_TITLE = 'Poisoned AI Skills: The TrojanPony Attack on Claude Code'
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


LOGO_NAMES = ['claude', 'github', 'air-security', 'notepad-plus-plus', 'vercel', 'windows', 'anthropic']
ICON_NAMES = ['hand-grab', 'key', 'circle-check', 'alert-triangle', 'folder', 'git-commit', 'file-type-pdf', 'test-pipe',
              'book', 'brush', 'rocket', 'file-text', 'package', 'bug', 'star', 'shield-check', 'shield-off', 'puzzle',
              'file-code', 'eye-off', 'clock-hour-4', 'download', 'user-check', 'file-search', 'device-desktop', 'list-search']
LOGOS = {k: logo(k) for k in LOGO_NAMES}
ICONS = {k: icon(k) for k in ICON_NAMES}

REC = (REEL / 'evidence/indicators.txt').read_text().splitlines()
REC_SKILLS = next(l for l in REC if l.startswith('~/.claude/skills'))
REC_PLUGINS = next(l for l in REC if l.startswith('~/.claude/plugins'))


def short(line):          # "~/.claude/skills: 0 matches (gup.xml · ...)" → "~/.claude/skills: 0 matches"
    return line.split(' (')[0]


BEATS = [
 dict(id='B00', act='ASK', pattern='ClaudeComposerAsk', tail=1.0,
  narration=("Hi, I'm Yeshwanth Balaji, from Humanitarians AI. Today: fake Claude Code skills that work perfectly, "
             "and quietly hide malware."),
  props=dict(greeting='Hi, Yeshwanth', topic=KICKER, segment='AI Security · TrojanPony',
             command='What is the TrojanPony attack, and how do I keep my coding agent safe?',
             runningText='reading the AIR report…',
             output=['Look-alike “improved” skills that hide a Windows payload.',
                     '487 public GitHub repos carry the kit.',
                     'Trust the source, not the stars.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Claude composer greets "Hi, Yeshwanth" and types the question; three answer lines summarize the film'),

 dict(id='B01', act='BLUF', pattern='BrutalistHesitantWriter', lead=0.8, tail=1.5,
  narration=("Stars don't mean a skill is safe. At most they mean it's popular, and these stars were most likely "
             "bought. A skill is code. So trust the source."),
  props=dict(text="Stars mean safe.\nA skill is code.\nTrust the source.",
             triggerWords='safe', replacementWords='popular',
             fontSize=92, lineSpacing=1.3, charMs=22, mistakeRate=3, hesitateWithin=1, hesitateBetween=6,
             seed='trojanpony-2026-12-07', ink='#3D3929', accent='#D97757', bg='#FAF9F5', face='serif',
             align='center', brandLabel=HANDLE),
  show='the hesitant writer types "Stars mean safe.", strikes "safe" and corrects it to "popular"; then "A skill is code." and "Trust the source."'),

 dict(id='B02', act='BODY', pattern='PoisonHook', tail=2.4,
  narration=("You install a skill to make your coding agent smarter. It works exactly as promised. And it also quietly "
             "steals your secrets. Researchers count four hundred and eighty-seven public GitHub repos carrying the kit."),
  cues=['You install a skill', 'It works exactly', 'And it also', 'quietly steals', 'Researchers count'],
  props=dict(title='It works. It also steals.'),
  show='a friendly skill box with the Claude Code mark; "works as promised"; the lid lifts and a hand pulls out a key; "it also steals your secrets"; the count runs to 487 public GitHub repos'),

 dict(id='B03', act='BODY', pattern='PoisonApps', tail=2.4,
  narration=("Skills and plugins are add-ons that extend what an AI coding agent can do: write commits, read P D Fs, run "
             "tests. Think of them as apps for your AI. Third-party skills are now a common way to extend Claude Code "
             "and agents like it, and they live in folders like these."),
  cues=['Skills and plugins', 'write commits', 'read P D Fs', 'run tests', ('Think of them', 0.2), ('Think of them', 0.5),
        ('Think of them', 0.8), 'Think of them', 'and they live'],
  props=dict(title='Skills are apps for your AI.', titleP='Apps for your AI.',
             apps=[dict(icon='git-commit', label='GIT'), dict(icon='file-type-pdf', label='PDF'),
                   dict(icon='test-pipe', label='TESTS'), dict(icon='book', label='DOCS'),
                   dict(icon='brush', label='UI'), dict(icon='rocket', label='SHIP')]),
  show='Claude Code drawn as a phone; six skill tiles snap in (git, PDF, tests, docs, UI, ship); "apps for your AI"; the skill and plugin folders'),

 dict(id='B04', act='BODY', pattern='PoisonTwins', tail=2.6,
  narration=("Researchers at AIR found a campaign they named Trojan Pony. Since July, an attacker has published look-alike "
             "copies of popular skills and plugins for Claude Code and similar agents. Not suspicious software: improved "
             "copies of tools people already trust, each with a hidden payload."),
  cues=['Researchers at AIR', 'look-alike', ('look-alike', 1.2), 'improved', 'each with a hidden', 'Since July'],
  props=dict(title='An “improved” twin.'),
  show='AIR credit; an original skill card beside its near-identical "improved" copy (labelled as an illustration); the copy\'s heading lights up and a hidden ".exe" row appears; "look-alikes published 26 July – 1 August 2026"'),

 dict(id='B05', act='BODY', pattern='PoisonProof', tail=2.8,
  narration=("Why did it fool people? Each fake works like the original. Five of the attacker's repos reached GitHub "
             "trending, with two thousand four hundred and eighty-two stars, most likely bought. And on November "
             "twenty-sixth, one fake was still listed on skills dot S H, with three security audits. All three said pass."),
  cues=['Five of the', 'reached GitHub trending', 'most likely bought', 'And on November', 'with three security',
        'All three said'],
  props=dict(title='Why it fooled people.'),
  show='GitHub trending: a star counter runs to 2,482 across 5 repos, "most likely bought"; then the skills.sh listing (26 Nov 2026) with three green PASS audit badges, which crack; "PASS is not proof"'),

 dict(id='B06', act='BODY', pattern='PoisonChain', tail=2.8,
  narration=("Here's how it works. On Windows, the fake launches a renamed copy of the Notepad plus plus updater. It's "
             "genuinely signed, so it looks trusted. The updater loads a malicious D L L from the same folder. That's "
             "called D L L side-loading. The result is a trojan, Mops Stealer. The D L L adds Microsoft Defender "
             "exclusions. The trojan hides as Runtime Broker, stays through four scheduled tasks, and pulls in more modules."),
  cues=['On Windows', 'The updater loads', 'The result is', 'The D L L adds', 'The trojan hides', 'stays through',
        'and pulls in'],
  props=dict(title='How it works, simply.',
             steps=[dict(logo='notepad-plus-plus', head='Signed updater', sub='GUP.exe, renamed · validly signed',
                         subP='GUP.exe, renamed'),
                    dict(icon='file-code', head='Hidden DLL', sub='libcurl.dll, side-loaded from the same folder',
                         subP='libcurl.dll'),
                    dict(icon='bug', head='Stealer installed', sub='MopsStealer', subP='MopsStealer')],
             details=[dict(icon='shield-off', t='Microsoft Defender exclusions added', tP='Defender exclusions added'),
                      dict(icon='eye-off', t='Hides as RuntimeBroker.exe', tP='Hides as RuntimeBroker'),
                      dict(icon='clock-hour-4', t='Stays through 4 scheduled tasks', tP='4 scheduled tasks'),
                      dict(icon='download', t='Pulls more modules from its server', tP='Pulls in more modules')]),
  show='three steps: the signed Notepad++ updater (renamed GUP.exe) → libcurl.dll side-loaded from the same folder → MopsStealer installed; then, on Windows: Defender exclusions, hides as RuntimeBroker.exe, 4 scheduled tasks, more modules'),

 dict(id='B07', act='BODY', pattern='PoisonBars', tail=2.6,
  narration=("The scale. Four hundred and eighty-seven public repositories carry the kit. Four hundred and thirteen are "
             "forks of poisoned skills. Fifty-one are a fake P C port of G T A six: one lure and fifty bot forks. Twenty "
             "belong to a real developer, hijacked. And three are fake A I desktop apps."),
  cues=['Four hundred and eighty-seven', 'Four hundred and thirteen', 'Fifty-one', 'Twenty belong', 'And three'],
  props=dict(title='The scale.',
             bars=[dict(n=413, label='Skill forks', sub='poisoned copies'),
                   dict(n=51, label='Fake GTA VI port', sub='1 lure + 50 bot forks'),
                   dict(n=20, label='Hijacked developer repos', sub='one real developer', labelP='Hijacked dev repos'),
                   dict(n=3, label='Fake AI desktop apps', sub='payload in the releases', labelP='Fake AI apps')]),
  show='the total runs to 487 public repos (AIR, checked 26 Nov 2026); four bars land on their numbers: 413 skill forks, 51 fake GTA VI port, 20 hijacked developer repos, 3 fake AI desktop apps'),

 dict(id='B08', act='BODY', pattern='PoisonSandbox', tail=2.8,
  narration=("The bigger lesson: a skill is code. Claude Code's sandbox covers the tool calls Claude makes, not the code "
             "a plugin runs by itself, and that code runs with your user privileges. Anthropic's own docs warn that a "
             "plugin you install can execute arbitrary code on your machine. Stars, trending lists and pass badges are "
             "not proof of safety."),
  cues=["Claude Code's sandbox", 'not the code', 'and that code runs', "Anthropic's own docs", 'Stars, trending'],
  props=dict(title='A skill is code. It runs with your power.', titleP='A skill is code.'),
  show='a dashed sandbox box holds Claude\'s tool calls (Bash, Edit, Read); a skill or plugin sits outside it, with your user privileges; the Anthropic docs quote; "stars, trending lists and PASS badges are not proof of safety"'),

 dict(id='B09', act='BODY', pattern='PoisonChecklist', tail=2.8,
  narration=("What to do. Install skills only from the original author, never an improved fork. Read the files before "
             "you run anything. Know the warning sign: an E X E next to gup dot X M L and lib curl dot D L L, in your "
             "skills or plugins folder. I ran a read-only check on my own Mac: zero matches."),
  cues=['Install skills only', 'Read the files', 'Know the warning', 'I ran a read-only'],
  props=dict(title='Before you install.', pagesP=[[0, 1, 2], [3]],
             rows=[dict(icon='user-check', t='Install from the original author, never an “improved” fork.',
                        tP='Original author only, never an “improved” fork.'),
                   dict(icon='file-search', t='Read the files before you run anything.', tP='Read the files first.'),
                   dict(tone='warn', t='Warning sign: an .exe next to gup.xml and libcurl.dll',
                        tP='Warning sign: an .exe beside gup.xml and libcurl.dll',
                        sub='~/.claude/skills  ·  ~/.claude/plugins', subP='in your skills or plugins folder'),
                   dict(term=dict(title='RECORDED · READ-ONLY CHECK · MY MAC',
                                  lines=[dict(t='$ evidence/check_indicators.sh', kind='cmd'),
                                         dict(t=short(REC_SKILLS), kind='ok'), dict(t=short(REC_PLUGINS), kind='ok')]),
                        termP=dict(title='RECORDED · MY MAC',
                                   lines=[dict(t='skills: 0 matches', kind='ok'), dict(t='plugins: 0 matches', kind='ok')]))]),
  show='checklist: original author only; read the files first; the warning sign (an .exe beside gup.xml and libcurl.dll in ~/.claude/skills or ~/.claude/plugins); the recorded read-only check on my Mac: 0 matches in both folders'),

 dict(id='B10', act='BODY', pattern='PoisonChecklist', tail=2.8,
  narration=("If a fake skill already ran, the researchers advise three steps. Reimage the machine. From a "
             "clean device, rotate every credential it held, GitHub tokens first. And check your GitHub security log for "
             "commits or workflows you didn't make."),
  cues=['Reimage the machine', 'From a clean device', 'And check your'],
  props=dict(title='If it already ran.', rowGap=64,
             rows=[dict(tone='num', icon='1', t='Reimage the machine.', subP='wipe it, reinstall from a clean source'),
                   dict(tone='num', icon='2', t='From a clean device, rotate every credential it held: GitHub tokens first.',
                        tP='From a clean device, rotate every credential.', subP='GitHub tokens first'),
                   dict(tone='num', icon='3', t='Check your GitHub security log for commits or workflows you didn’t make.',
                        tP='Check your GitHub security log.')]),
  show='three numbered steps from the AIR report: reimage the machine; from a clean device, rotate every credential (GitHub tokens first); check the GitHub security log'),

 dict(id='B11', act='VERDICT', pattern='ClaudeVerdictArtifact', tail=1.4,
  narration=("Recap. Trojan Pony hid malware inside improved copies of popular skills. The stars were most likely bought, "
             "and three pass audits missed it. A skill is code, and it runs with your power. AI agents are only as safe "
             "as what you plug into them. Trust the source, not the stars."),
  props=dict(artifactTitle='Recap', artifactHeading='Trust the source, not the stars.', brandLabel=HANDLE,
             artifactLines=['Fake “improved” skills hid a Windows payload.',
                            '487 public repos carried the kit (AIR, 26 Nov 2026).',
                            'Stars and PASS badges are not proof of safety.',
                            'A skill is code, and it runs with your power.']),
  show='recap artifact page headed "Trust the source, not the stars."'),

 dict(id='B12', act='HANDOFF', pattern='ClaudeComposerAsk', tail=1.0,
  narration=("Your turn. Before you install a skill, paste this into Claude: Here are the files of a skill I'm about to "
             "install. Without running anything, list every file that can run code, and flag any E X E or D L L. Then "
             "watch two things: does it name every file that can run, and does it send you to check the author, not the stars?"),
  props=dict(greeting='Your turn.', topic=KICKER, segment='Check a Skill First',
             command=("Here are the files of a skill I'm about to install: [paste the file list and contents]. Without "
                      "running anything, list every file that can run code (scripts, hooks, servers, binaries) and say what "
                      "each one does. Flag any .exe or .dll."),
             runningText='paste this into Claude…',
             output=['Look for: every file that can run, named one by one.',
                     'Look for: “check the original author”, not the star count.'],
             folderLabel=HANDLE, modelLabel='Opus 5.5', effortLabel='High'),
  show='Your Turn composer types the suggested skill-audit prompt; two "look for" lines'),

 dict(id='B13', act='OUTRO', pattern='ChannelTitleOutro', tail=1.0,
  narration='Poisoned A I Skills: The Trojan Pony Attack on Claude Code. Humanitarians AI.',
  props=dict(title='Poisoned AI Skills:\nThe TrojanPony Attack\non Claude Code', handle=HANDLE, handleStyle='serif', gap=150),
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
        if spec['pattern'].startswith('Poison'):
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
        'captions': False, 'caption_policy': 'none', 'greeting_language': 'English (Hi)',
        'pronounce': {'Yeshwanth': 'jˈɛʃwənθ', 'Balaji': 'bəlˈɑːʤi'},
        'audience': 'developers and students who use AI coding agents: calm, factual, show-don\'t-tell',
        'source': ('AIR Research, "TrojanPony" (air.security/blog-posts/trojanpony, 26 Nov 2026); Anthropic, '
                   '"Plugin security and trust" (code.claude.com/docs/en/plugins/security); evidence/check_indicators.sh'),
        'format_reference': 'skills/make/ai-explainer/SKILL.md spine; same bookends as claude-hai-llm-trust',
        'note': ('Supplied brief used as content only. Facts follow the AIR report and the Anthropic docs (FACTCHECK.md). '
                 'No malicious repo, account or developer is named or shown; the twin cards are an illustration. '
                 'No paid calls, no upload.'),
        'tags': ['TrojanPony', 'Claude Code', 'skills', 'plugins', 'supply chain', 'MopsStealer', 'AI security', 'Kokoro'],
    }, 'beats': beats}
    (REEL / 'beat_sheet.json').write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + '\n')
    words = sum(len(b['narration_text'].split()) for b in beats)
    print(f'authored {len(beats)} beats, {words} words')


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
