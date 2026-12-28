# script — Poisoned AI Skills: The TrojanPony Attack on Claude Code

Narrated by Kokoro `am_onyx` (local AI voice) as Yeshwanth Balaji, @HumanitariansAI. Speed 0.9. Spoken spellings (for the voice): "Trojan Pony", "Mops Stealer", "D L L", "E X E", "G T A six", "skills dot S H".

## B00 · ASK

Hi, I'm Yeshwanth Balaji, from Humanitarians AI. Today: fake Claude Code skills that work perfectly, and quietly hide malware.

## B01 · BLUF

Stars don't mean a skill is safe. At most they mean it's popular, and these stars were most likely bought. A skill is code. So trust the source.

## B02 · BODY

You install a skill to make your coding agent smarter. It works exactly as promised. And it also quietly steals your secrets. Researchers count four hundred and eighty-seven public GitHub repos carrying the kit.

## B03 · BODY

Skills and plugins are add-ons that extend what an AI coding agent can do: write commits, read P D Fs, run tests. Think of them as apps for your AI. Third-party skills are now a common way to extend Claude Code and agents like it, and they live in folders like these.

## B04 · BODY

Researchers at AIR found a campaign they named Trojan Pony. Since July, an attacker has published look-alike copies of popular skills and plugins for Claude Code and similar agents. Not suspicious software: improved copies of tools people already trust, each with a hidden payload.

## B05 · BODY

Why did it fool people? Each fake works like the original. Five of the attacker's repos reached GitHub trending, with two thousand four hundred and eighty-two stars, most likely bought. And on November twenty-sixth, one fake was still listed on skills dot S H, with three security audits. All three said pass.

## B06 · BODY

Here's how it works. On Windows, the fake launches a renamed copy of the Notepad plus plus updater. It's genuinely signed, so it looks trusted. The updater loads a malicious D L L from the same folder. That's called D L L side-loading. The result is a trojan, Mops Stealer. The D L L adds Microsoft Defender exclusions. The trojan hides as Runtime Broker, stays through four scheduled tasks, and pulls in more modules.

## B07 · BODY

The scale. Four hundred and eighty-seven public repositories carry the kit. Four hundred and thirteen are forks of poisoned skills. Fifty-one are a fake P C port of G T A six: one lure and fifty bot forks. Twenty belong to a real developer, hijacked. And three are fake A I desktop apps.

## B08 · BODY

The bigger lesson: a skill is code. Claude Code's sandbox covers the tool calls Claude makes, not the code a plugin runs by itself, and that code runs with your user privileges. Anthropic's own docs warn that a plugin you install can execute arbitrary code on your machine. Stars, trending lists and pass badges are not proof of safety.

## B09 · BODY

What to do. Install skills only from the original author, never an improved fork. Read the files before you run anything. Know the warning sign: an E X E next to gup dot X M L and lib curl dot D L L, in your skills or plugins folder. I ran a read-only check on my own Mac: zero matches.

## B10 · BODY

If a fake skill already ran, the researchers advise three steps. Reimage the machine. From a clean device, rotate every credential it held, GitHub tokens first. And check your GitHub security log for commits or workflows you didn't make.

## B11 · VERDICT

Recap. Trojan Pony hid malware inside improved copies of popular skills. The stars were most likely bought, and three pass audits missed it. A skill is code, and it runs with your power. AI agents are only as safe as what you plug into them. Trust the source, not the stars.

## B12 · HANDOFF

Your turn. Before you install a skill, paste this into Claude: Here are the files of a skill I'm about to install. Without running anything, list every file that can run code, and flag any E X E or D L L. Then watch two things: does it name every file that can run, and does it send you to check the author, not the stars?

## B13 · OUTRO

Poisoned A I Skills: The Trojan Pony Attack on Claude Code. Humanitarians AI.
