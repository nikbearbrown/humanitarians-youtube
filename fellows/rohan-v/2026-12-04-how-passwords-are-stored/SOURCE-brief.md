# SOURCE-brief — "How Passwords Are Stored"

## What was asked for

One of this week's STEM explainers for the week of 30 Nov–4 Dec, following the current Brutalist framework (see
[PROMPT.md](./PROMPT.md)), with its motion beats built in HyperFrames and three.js. Rohan asked for variety this
week, audio topics included, and picked this topic. It pairs with this week's other explainer, "How Vinyl Records
Store Sound".

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who type passwords every day and have
heard that sites get "hacked", but have never been told what a site actually keeps, or why some stolen passwords
fall in seconds and others don't. No security, maths or programming background assumed.

## What it must leave them with

A good site doesn't keep your password: it keeps a fingerprint of it, a hash, and checks you by hashing what you
type and comparing the two. On its own, the same password always makes the same fingerprint, so one guess opens
every account that shares it; salt, a random value per account stored beside the hash, makes every fingerprint its
own. Salt isn't enough with a fast hash, so password hashes are slow on purpose, and that is what turns an attack
from milliseconds into days, while a long random password that was never on the attacker's list doesn't fall at
all. So: use a long passphrase or a password manager, never reuse a password, and turn on two-step login.

## Evidence the reel stands on

`passwords.py` and its outputs in `evidence/` (a made-up site, 1,000 made-up accounts, timed on this laptop);
OWASP's Password Storage Cheat Sheet for hashing, salt and the 600,000 rounds; NIST SP 800-63B-4 for salting and
the length, composition and reset rules; TechCrunch (2016) for LinkedIn's unsalted fast hashes in 2012; CISA for
the advice card. Details in [SOURCES.md](./SOURCES.md).
