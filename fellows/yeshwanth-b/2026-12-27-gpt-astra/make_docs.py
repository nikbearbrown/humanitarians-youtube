"""Writes SHOTLIST.md, script.md, PROMPTS.md, FACTCHECK.md and SOURCES.md from beat_sheet.json and make_sheet.py's
evidence list (run after `make_sheet.py finish`). Importing make_sheet re-runs every evidence assert."""
import importlib.util
import json
from pathlib import Path

REEL = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ms', REEL / 'make_sheet.py')
ms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ms)

s = json.loads((REEL / 'beat_sheet.json').read_text())
beats = s['beats']
total = sum(b['actual_duration_s'] for b in beats)
T = s['metadata']['title']

rows = [f'# SHOTLIST — {T}', '',
        f'16:9 master 3840×2160, 30 fps, {total:.1f} s, plus a native 9:16 cut (2160×3840) of the same beats with its own '
        'layouts. Every beat is a Remotion composition rendered at 4K. The games, court, city and parrot are drawn in '
        'code (AstraTopic.tsx) as illustrations; no footage, screenshots or generated images are used. Narration: Kokoro '
        '`am_onyx`, speed 0.9, as Yeshwanth Balaji.', '',
        '| Beat | Start | Length | Composition (16:9 / 9:16) | What the viewer sees |', '|---|---|---|---|---|']
t = 0.0
for b in beats:
    p = b['shot']['remotion']['pattern']
    rows.append(f"| {b['beat_id']} | {t:.1f} s | {b['actual_duration_s']:.2f} s | `{p}` / `{p}916` | "
                f"{b['shot']['show'][0]['event'].replace('|', '/')} |")
    t += b['actual_duration_s']
(REEL / 'SHOTLIST.md').write_text('\n'.join(rows) + '\n')

sc = [f'# Script — {T}', '', 'Narration as spoken (Kokoro `am_onyx`, speed 0.9). "G P T", "A I" and "U S" are spelled '
      'out for the voice.', '']
for b in beats:
    sc += [f"## {b['beat_id']} · {b['act']} · `{b['shot']['remotion']['pattern']}` · {b['actual_duration_s']:.1f} s", '',
           b['narration_text'], '', f"*On screen:* {b['shot']['show'][0]['event']}", '']
(REEL / 'script.md').write_text('\n'.join(sc))

h = next(b for b in beats if b['act'] == 'HANDOFF')['shot']['remotion']['props']
(REEL / 'PROMPTS.md').write_text('\n'.join([
    '# PROMPTS — Your Turn (B12)', '', '```text', h['command'], '```', '', 'What to look for in the answer:', '']
    + [f'- {o}' for o in h['output']] + ['', 'No generation prompts were used for visuals.', '']))

# key: (saved file, title, URL)
SRC = {
 'openai': ('openai-intro', 'OpenAI, "Introducing GPT-6.3 Astra"', 'https://openai.com/index/introducing-gpt-6-3-astra/'),
 'card': ('systemcard', 'OpenAI, GPT-6.3 Astra system card', 'https://deploymentsafety.openai.com/gpt-6-3-astra'),
 'willison': ('willison', 'Simon Willison, 13 Dec 2026', 'https://simonwillison.net/2026/Dec/13/astra-is-a-beast/'),
 'nielsen': ('nielsen', 'Jakob Nielsen, UX Roundup, 14 Dec 2026', 'https://jakobnielsenphd.substack.com/p/ux-roundup-20261214'),
 'neuro': ('neurohive', 'Neurohive, benchmarks and reviews', 'https://neurohive.io/en/news/gpt-6-3-astra-benchmarks-reviews/'),
 'mind': ('mindstudio', 'MindStudio, viral demos', 'https://mindstudio.ai/blog/gpt-6-3-astra-viral-demos'),
 'mayhem': ('mayhem', 'MayhemCode, demos, games and 3D films', 'https://mayhemcode.com/2026/12/gpt-63-astra-demos-games-and-3d-films.html'),
 'spawn': ('aftershock', 'Aftershock game page on Spawn', 'https://spawn.co/@mattshumer/aftershock'),
 'jarta': ('journalarta', 'Journalarta on Aftershock, 14 Dec 2026', 'https://journalarta.com/en/2026/12/14/aftershock-first-ai-generated-video-game-gpt-6/'),
 'kundel': ('kundel', 'Account of Dominik Kundel’s launch film', 'https://ai.joaoqueiros.com/blog/dominik-kundel-gpt-6-3-astra-launch-video-codex-prompts'),
 'sub': ('substack34', 'AI Connections, "34 wild things people built"', 'https://aiconnections.substack.com/p/34-wild-things-people-built-with'),
 'fortune': ('fortune', 'Fortune, 11 Dec 2026', 'https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/'),
 'rli': ('rli', 'Remote Labor Index', 'https://remotelabor.ai'),
 'scale': ('rli-scale', 'Remote Labor Index leaderboard, Scale AI', 'https://labs.scale.com/leaderboard/rli'),
 'arxiv': ('rli-arxiv', 'Remote Labor Index paper, 30 Oct 2025', 'https://arxiv.org/abs/2510.26787'),
 'canaries': ('canaries', 'Stanford Digital Economy Lab, "Canaries in the Coal Mine?", Aug 2026', 'https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/'),
}
assert set(SRC) == set(ms.SRC)
fc = [f'# FACTCHECK — {T}', '', f'`make_sheet.py` checks {len(ms.FACTS)} passages against pages saved on 27 Dec 2026 and '
      'stops the build if one is missing. A match shows the source says it, not that the source is right; see the notes '
      'below for claims that rest on one person’s word.', '', '| # | Source | Text found |', '|---|---|---|']
fc += [f"| {i} | {SRC[k][1]} | {n.replace('|', '/')} |" for i, (k, n) in enumerate(ms.FACTS, 1)]
fc += ['', '## Notes on wording', '',
 '- **Makers’ own claims.** The 50-minute shooter (B04) is "according to its author", and the film says "one builder says". That Aftershock began from one prompt (B06) is its maker’s claim; nobody has verified it, and the film says "its maker says".',
 '- **Aftershock figures.** 1,309,783 plays and 561 updates were read from the game page on 27 Dec 2026. Both will grow.',
 '- **"No video generator inside"** (B03) follows Willison: the answer is code plus OpenAI’s still-image model. The film does not mention the still images.',
 '- **"A football goal"** (B05): the demo used a real player’s goal; no player is named or drawn. The errors in its lines are reported by Neurohive.',
 '- **29% and 17%** (B07): 29.3% and 17.4%, on tests where a blocker showed the agent should stop. OpenAI says most trials were low-stakes, and the source line repeats that.',
 '- **Remote Labor Index** (B08): 52.92% is Claude Opus 5.6, not Astra. GPT-6 Astra scored 20.83%. GPT-6.3 Astra was not on the board on 27 Dec 2026. The index leaves out direct client work, physical labor and long-term evaluation.',
 '- **Disclosure** (B08): the top score belongs to Claude and the film was made with Claude, so the screen says so.',
 '- **−19%** (B09): employment of 22 to 25-year-olds in AI-exposed jobs, compared with keeping pace with less-exposed peers. The authors call their results descriptive, not causal; the 16:9 source line says "not proof of cause".',
 '- **Will AI replace us?** (B10, B11): Nielsen’s pattern is one expert’s view. "Not on today’s evidence" is the film’s own conclusion from B08 and B09.', '']
(REEL / 'FACTCHECK.md').write_text('\n'.join(fc))

used = {k: [] for k in SRC}
for k, n in ms.FACTS:
    used[k].append(1)
(REEL / 'SOURCES.md').write_text('\n'.join([f'# SOURCES — {T}', '', 'Read and saved on 27 Dec 2026. The text the checks run against is in `evidence/pages/<name>.txt`.',
    '', '| Source | URL | Saved as | Checks |', '|---|---|---|---|']
    + [f'| {a} | {u} | {f} | {len(used[k])} |' for k, (f, a, u) in SRC.items()]
    + ['', 'Any other file in that folder is background reading and is not used in the film.', '',
       '**Logos:** OpenAI and Claude, from the toolkit’s `icons/logos/`.', '']))

(REEL / 'BUILD-PROMPT.md').write_text(f'''# BUILD-PROMPT — {ms.SLUG}

Run from the `brutalist.art` toolkit root. Free pipeline; no paid calls; never publishes.

```text
1. Requirement: runtime/remotion/src/scenes/AstraTopic.tsx registered in Root.tsx (9 compositions, each with *916).
2. python3 make_sheet.py author        # stops if an on-screen fact is missing from evidence/pages
3. python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 0.9
4. python3 make_sheet.py finish
5. ./art vertical <reel>; python3 make_vertical.py
6. python3 runtime/scripts/remotion_scenes.py <reel>   and   <reel>/vertical
7. ./art final <reel> --fps 30 --out <reel>/exports
8. ./art final <reel>/vertical --fps 30 --height 3840 --out <reel>/exports/vertical
9. python3 make_docs.py; read frames of every beat in both masters
```
''')
for f in ('SHOTLIST.md', 'PROMPTS.md', 'FACTCHECK.md', 'SOURCES.md'):   # ./art final needs them beside each sheet
    (REEL / 'vertical' / f).write_text((REEL / f).read_text())
for path in (REEL / 'beat_sheet.json', REEL / 'vertical/beat_sheet.json'):
    txt = path.read_text()
    assert 'Liam' not in txt and 'NikBearBrown' not in txt, f'channel slip in {path}'
print(f'docs written; {total:.1f} s; {len(ms.FACTS)} facts re-verified')
