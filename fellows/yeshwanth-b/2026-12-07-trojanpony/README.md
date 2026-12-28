# Poisoned AI Skills: The TrojanPony Attack on Claude Code

**Author:** Yeshwanth Balaji · **Channel:** @HumanitariansAI · **Built:** 2026-12-07
**Voice:** Kokoro `am_onyx` (local AI voice) narrating as Yeshwanth Balaji. It is not a recording of me.
**Subject:** AIR Research's report "TrojanPony" (26 November 2026): fake "improved" coding-agent skills and plugins that hide a Windows stealer.

Videos (Google Drive folder, both cuts): https://drive.google.com/drive/folders/14BCwiJrH9-BzYE138TRlMEYvvPo1U9gE?usp=drive_link

---

## Subject

A 4:14 ai-explainer for the claude-hai channel, for developers and students who use AI coding agents. It is built
on the repo's ai-explainer spine (`skills/make/ai-explainer/SKILL.md`), with the same opening and closing as my
LLM-trust and Walker films. The tone is calm and factual: show, don't tell.

| Beat | What it shows |
|---|---|
| B00 | Cold open: Claude composer, "Hi, Yeshwanth"; the question answered in three lines |
| B01 | Hesitant writer: "Stars mean safe" is corrected to "popular"; "A skill is code. Trust the source." |
| B02 | Hook: a friendly skill box; a hand lifts a key out; 487 public GitHub repos carry the kit |
| B03 | What skills are: the agent as a phone, skill tiles snapping in, "apps for your AI", the skill folders |
| B04 | The attack: an original skill beside its "improved" twin (an illustration), with the hidden .exe |
| B05 | Why it fooled people: 2,482 stars (most likely bought); three PASS audits on skills.sh, cracking |
| B06 | How it works: signed Notepad++ updater → side-loaded libcurl.dll → MopsStealer, and what it does next |
| B07 | The scale: 413 skill forks · 51 fake GTA VI · 20 hijacked developer repos · 3 fake AI apps = 487 |
| B08 | The lesson: the sandbox covers Claude's tool calls, not the code a plugin runs; the Anthropic docs quote |
| B09 | Before you install: the checklist, the warning sign, and my recorded read-only check (0 matches) |
| B10 | If it already ran: reimage, rotate every credential from a clean device (GitHub first), check the security log |
| B11 | Recap: "Trust the source, not the stars." |
| B12 | Your Turn: a prompt to audit a skill's files before installing, read aloud and discussed |
| B13 | Title outro with @HumanitariansAI in the Claude serif |

## Sources and evidence

- **Primary:** AIR Research, https://www.air.security/blog-posts/trojanpony, and Anthropic's
  "Plugin security and trust", https://code.claude.com/docs/en/plugins/security. `SOURCES.md` lists the
  secondary coverage too.
- **`evidence/check_indicators.sh`:** a read-only search of my own `~/.claude/skills` and `~/.claude/plugins`
  for the report's warning sign (an .exe next to gup.xml and libcurl.dll). It lists file names only and runs
  nothing it finds. The result, 0 matches in both folders, is in `evidence/indicators.txt` and on screen in B09.
  It also checks that 413 + 51 + 20 + 3 = 487.

`FACTCHECK.md` maps each claim to its source. It also lists where I changed the brief's wording to match the report:

- skills.sh still listed the fake on **26 November**, not 29.
- The three PASS audits are not named in the report, so the film does not name them.
- The stars were "most likely bought".
- It steals "secrets", and it persists through "four scheduled tasks".
- The clean-up steps use the report's wording.

No malicious repo, account or developer is named or shown. Nothing says Claude Code itself was compromised, and the film does not claim so.

## Human and AI work

**My decisions:**

- The topic and the 8-beat content brief.
- The format: the repo's ai-explainer, consistent with my earlier HAI films.

**Claude (Claude Code):**

- Checked each claim against the AIR report and the Anthropic docs, and wrote and ran the read-only evidence check.
- Wrote `src/PoisonedSkills.tsx`: eight concept scenes, each with a native 9:16 layout, in the Claude palette with the handle as serif text.
- Added the AIR and Notepad++ logos to the toolkit (`src/logos/`), from each project's own public mark.
- Extended `ChannelTitleOutro` with an optional title-to-handle gap and explicit title line breaks (`src/ChannelTitleOutro.excerpt.tsx`). Existing films are unchanged.
- Wrote the narration timing, both cuts, and these records.

**Corrected during the build (`CHECKS-REPORT.md`):**

- GATE T read the Claude Code crab mark and terracotta arrows as low-contrast accent text. The film shows the standard Claude mark beside the words "Claude Code", and the arrows are ink.
- A few sub-floor runs were fixed: a caps label, an icon stroke, and on 9:16 the `~` of the folder paths, which 9:16 now names in words.
- Gate V flagged the outro and two 9:16 checklist pages as underfilled, and they were re-laid out.
- The checkers were not changed.

**Not done:**

- YouTube 4K processing has not been checked.
- The film runs 4:14, slightly over the brief's "about 3 to 4 minutes".

## Reproduce

| Item | Value |
|---|---|
| Toolkit | brutalist.art at `ecb6343`, Remotion 4.0.549, with local uncommitted changes: `PoisonedSkills.tsx` (+ registration, `src/`), `ChannelTitleOutro` `handleStyle` / `gap` in `BackgroundAgents.tsx`, `icons/logos/air-security`, `icons/logos/notepad-plus-plus` |
| Build | `BUILD-PROMPT.md`: `make_sheet.py` → Kokoro at speed 0.9 → `remotion_scenes.py` → `./art final`; vertical via `./art vertical` + `make_vertical.py` |
| Checks | beat-lint clean on both; GATE T PASS on both masters (`TYPECHECK.md`, `TYPECHECK-vertical.md`); Gate V 0 BLOCKER / 0 MAJOR on both (`qc/`); frames reviewed by eye |

## Watch and review

| Video | Drive link | Size | Duration | SHA-256 |
|---|---|---|---|---|
| Landscape (`trojanpony_yeshwanth_16x9.mp4`) | [Drive folder](https://drive.google.com/drive/folders/14BCwiJrH9-BzYE138TRlMEYvvPo1U9gE?usp=drive_link) | 3840×2160, 18 MB | 253.5 s | `b3cfb5df4d19588d03462b9e23e331873dc0bd5dd5191ed4df93734f1a17afbb` |
| Vertical (`trojanpony_yeshwanth_9x16.mp4`) | [Drive folder](https://drive.google.com/drive/folders/14BCwiJrH9-BzYE138TRlMEYvvPo1U9gE?usp=drive_link) | 2160×3840, 20 MB | 253.5 s | `3fdd06a3bf4ea038c9add929254e7892b7af64f06137b64ca0d55336d36ec460` |

The vertical is a native 9:16 cut, not a crop. It keeps the same narration and timing, has its own layouts, and
uses the toolkit's 916 compositions for the composer, writer, recap and outro.

| Review step | Status |
|---|---|
| Professor review | pending |
