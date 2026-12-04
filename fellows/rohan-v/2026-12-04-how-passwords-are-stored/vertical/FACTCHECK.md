# FACTCHECK — How Passwords Are Stored

Status: claims checked 2026-12-04 by an independent fact-check agent (Claude Code) against
`week-15/_research/facts-passwords.md`, `passwords.py`, `evidence/run.log` and `evidence/results.json` (plus two CISA
pages for the B07 advice); 6 claims were held UNVERIFIED and have been re-worded as proposed (now CORRECTED); Rohan V.'s review of the 4K finals still to come.

Every spoken claim, plus the on-screen strings of B00, B07 and B08 (B01–B06 visuals not built at check time, so
their narration only), its source, and its verdict. "The run" means `passwords.py` → `evidence/run.log` /
`evidence/results.json` / `evidence/scene.json`. It is a **model**: a made-up site with 1,000 made-up accounts (seed
20261204). Each account either draws a password from a built-in list of 1,296 word + suffix patterns (52 words × 12
suffixes × lower/capitalised), weighted by a Zipf-like popularity (exponent 0.9), or, with probability 12%, gets 16
random characters (62 letters/digits + 11 symbols). The run got 877 pattern accounts and 123 random ones. The site is
stored unsalted SHA-256 and salted SHA-256 (16 random bytes per account); a PBKDF2-HMAC-SHA256 × 600,000 record is made
for one account. Speeds are timed on **one laptop, one CPU core, Python's `hashlib`** (2 s loops for MD5/SHA-256, 3
calls for PBKDF2/scrypt). The attacker's guessing list **is the same 1,296-pattern list the accounts were drawn
from**, so every pattern account is crackable by construction and no random account can be. The salted slow-hash
attack is **projected** (guesses needed ÷ measured PBKDF2 rate), not run. Artefacts of the account model, true only of
the pretend site: the 61.1% sharing rate, the 82-account biggest group, 877/123, and "every pattern account fell".
No real passwords, lists or breach data are used. No individual is named (fellows-repo rule); the presenter is written
"Rohan V." below. Confidence: HIGH / MED as graded in the fact sheet; "measured" = a number from the run;
"projected" = arithmetic on a measured rate. Verdicts: PASS, PASS (simplified), EXEMPT (a title card, not a claim);
UNVERIFIED = held, blocks GATE F.

| # | Beat | Claim (as spoken / shown) | Source | Confidence | Verdict |
|---|---|---|---|---|---|
| 1 | B00 | Opening line "Hi, I am … and this video is about …" | `docs/FELLOWS-SUBMISSION.md` line 29 | — | PASS (verbatim) |
| 2 | B00 | AI narration disclosed | on screen "Narration: AI voice (Kokoro af_bella), script by Rohan V." + `metadata.ai_disclosure` | — | PASS |
| 3 | B00 | How websites store your password, and why a good site never keeps it. Screen: "How does a website check my password without keeping it?", "keep a fingerprint, not the password / add a pinch of salt / make guessing slow" | §1 safe wording ("A good site never keeps your password. It keeps a scrambled fingerprint…"); NIST 800-63B-4 "SHALL be salted and hashed"; the three outputs summarise B01, B03, B04 | HIGH | PASS |
| 4 | B00 | I built a pretend site with a thousand made-up accounts | run: "a made-up site: 1,000 made-up accounts, nothing real" | measured | PASS |
| 5 | B01 | A good site doesn't save your password; it saves a fingerprint of it, called a hash | §1 (OWASP: hash, don't store plain text or encrypt). "Fingerprint" is the beginner metaphor the sheet's safe line uses | HIGH | PASS (simplified) |
| 6 | B01 | … that can't be run backwards | §1 (OWASP: "hashing is a one-way function"); §2 DON'T ("MD5 is broken, so it can be reversed"): the narration correctly does not claim reversal. A weak password can still be found by guessing *forwards*, which B02–B05 show, so the line is not left to imply that a hash alone makes a password safe | HIGH | PASS (simplified) |
| 7 | B01 | To log you in, it hashes what you type and compares the two | §1 DON'T line respected (no "decrypts"); run: "logging in hashes what you type with the stored salt and compares: right password -> True, one letter off -> False" | HIGH / measured | PASS (simplified) |
| 8 | B01 | Change one character, maple twenty-nineteen to twenty-eighteen | run: "one character changed (maple2019 -> maple2018)"; both are invented example strings | measured | PASS |
| 9 | B01 | "… and half the fingerprint changes" → now "the whole fingerprint looks different: about half of its bits flip" | run: "127 of 256 fingerprint bits flip" (49.6%), so "half" is right **for bits**. But a SHA-256 fingerprint is normally shown as 64 hex characters, and here **60 of the 64 change** (checked: 260fdb7f… vs 400a96d2…). If B01 shows the hex (as `scene.json` and most explainers do), a viewer sees almost the whole fingerprint change while hearing "half". Proposed: "Change one character, maple twenty-nineteen to twenty-eighteen, and the whole fingerprint looks different: about half of its bits flip." (Cue `half` "half the fingerprint" must be re-anchored, e.g. "half of its bits".) | measured | CORRECTED |
| 10 | B02 | But the same password always makes the same fingerprint | true of an unsalted hash (deterministic); run: 1,000 accounts → 516 distinct unsalted fingerprints. B03 introduces salt as the fix | HIGH / measured | PASS |
| 11 | B02 | On my pretend site, people picked common patterns, and more than half the accounts shared a fingerprint with someone | run: "611 accounts (61.1%) share a fingerprint with someone". **Model artefact** (set by the Zipf weighting, 1,000 users over 1,296 patterns, 12% random), correctly framed "on my pretend site". "Common patterns" = the built-in word + number list, not measured popularity | measured (model) | PASS |
| 12 | B02 | "Crack one, and you've cracked them all" → now "Crack one, and you've cracked every account that shares it" | Cracking one unsalted fingerprint reveals every account **with that fingerprint** (biggest group 82 accounts; `Tiger2019`). But the site had 516 different fingerprints; "them all" can be heard as every account on the site, which is wrong. Proposed: "Crack one, and you've cracked every account that shares it." (Cue `crack` "Crack one" unchanged.) | measured | CORRECTED |
| 13 | B03 | The fix is salt: a random value mixed into each password before hashing, different for every account | §1 (OWASP: "a unique, randomly generated string that is added to each password"; same password → different hashes); `passwords.py`: `sha256(salt + pw)`, 16 random bytes per account (RFC 9106 recommends 16 bytes) | HIGH | PASS |
| 14 | B03 | … and stored right beside it | §1 ("Salts are not secret and are stored next to the hash"); run's stored record: `pbkdf2_sha256$600000 · salt … · hash …`. Not confused with pepper, which "should not be stored along with" the hash | HIGH | PASS |
| 15 | B03 | With salt, my thousand accounts had a thousand different fingerprints | run: "salted SHA-256 (16 random bytes per account): 1000 distinct fingerprints; accounts sharing one: 0" | measured | PASS |
| 16 | B04 | Salt isn't enough on its own. A fast hash like SHA-256 is built for speed | §2 (OWASP: fast hashes "allow attackers to perform large numbers of guesses quickly"); run: salted SHA-256 still gave up 877/1000 to the list in 705 ms | HIGH / measured | PASS |
| 17 | B04 | My laptop tried over eight hundred thousand guesses a second | run: "SHA-256 870,589/s" (one core, Python hashlib). Framed as "my laptop", so honest; it is far below an attacker's rig (§2: one gaming GPU ≈ 22.0 GH/s for SHA2-256, about 25,000× this). No real-world rate is claimed | measured | PASS (simplified) |
| 18 | B04 | So password hashes are slow on purpose | §3 safe wording ("Password hashes are built to be slow on purpose") | HIGH | PASS |
| 19 | B04 | Repeated six hundred thousand times, as the security group OWASP recommends for one of them | §3 (OWASP: PBKDF2-HMAC-SHA256 600,000 iterations; PBKDF2 "repeats an HMAC many times"); `PBKDF2_ROUNDS = 600_000`. "For one of them" correctly hedges: OWASP's first choice is Argon2id and PBKDF2 is its option for FIPS-140 needs. OWASP is a non-profit foundation; "security group" is fair. "Repeated" simplifies PBKDF2's iterated HMAC | HIGH | PASS (simplified) |
| 20 | B04 | My laptop managed about two guesses a second | run: "PBKDF2-HMAC-SHA256 x600,000 2.24/s" (scrypt at OWASP's N=2^17: 2.15/s, not spoken) | measured | PASS |
| 21 | B05 | An attacker with a list of thirteen hundred common patterns | run: "a guessing list of 1296 common patterns (word + number)"; 1,296 → "thirteen hundred" is honest rounding. See row 22 for what the list is | measured | PASS |
| 22 | B05 | "With no salt, every pattern account fell …" → now "Now an attacker with a list of thirteen hundred patterns, the same ones my pretend users chose from. With no salt, every pattern account fell …" | run: "877/1000 accounts cracked" = all 877 pattern accounts. **By construction:** `candidates()` builds the attacker's list and `make_users()` draws every pattern password from that same list, so 100% is guaranteed, not found. Spoken without that, a careful viewer could call the demo rigged or read it as a real-world rate. Proposed (first sentence): "Now an attacker with a list of thirteen hundred patterns, the same ones my pretend users chose from." (Cue `list` "thirteen hundred" unchanged.) | measured (model) | CORRECTED |
| 23 | B05 | … in two thousandths of a second | run: "unsalted SHA-256: 877/1000 accounts cracked in 2 ms (1296 hashes: one pass covers everybody)"; includes hashing the whole list once and the lookups | measured | PASS |
| 24 | B05 | With salt, under a second | run: "salted SHA-256: 877/1000 cracked in 705 ms (681,480 hashes: every account needs its own pass)" | measured | PASS |
| 25 | B05 | "With salt and a slow hash, about three and a half days, on my laptop" → now "With salt and a slow hash, the same guesses would take about three and a half days on my laptop" | run: "the same 681,480 guesses at 2.24/s **would take** 3.5 days on this laptop" (304,768 s = 3.53 days). This is a **projection** from the measured rate, never run; spoken in the same breath as two measured times, it sounds measured. Proposed: "With salt and a slow hash, the same guesses would take about three and a half days on my laptop." (Cue `days` "three and a half" unchanged.) Note: on attacker hardware it is far shorter (arithmetic below: about a minute on one GPU); the line is fair only with "on my laptop" kept | projected | CORRECTED |
| 26 | B05 | "The random sixteen-character passwords never fell" → now "The random sixteen-character passwords weren't on the list, so none of them fell" | run: "never cracked by the list: the 123 random 16-character passwords". They were not on the list, so this list **could not** crack them; "never fell" sounds like they resisted any attack. (Length table: 16 random lowercase ≈ 1.6 billion years at the laptop's SHA-256 speed, so they are strong, but that was not the attack run.) Proposed: "The random sixteen-character passwords weren't on the list, so none of them fell." (Cue `random` "The random sixteen" unchanged.) | measured (model) | CORRECTED |
| 27 | B06 | Real sites learned this the hard way | §4 (LinkedIn 2012, Adobe 2013); framing for row 28 | HIGH | PASS (simplified) |
| 28 | B06 | In twenty twelve, LinkedIn's stolen passwords turned out to be fast hashes with no salt | §4 (TechCrunch 2016: stored as "unsalted SHA-1 hashes"; ~6.5 M hashes posted in 2012; LinkedIn says it has since salted). SHA-1 is a fast hash (§2). No totals spoken, so the MED-graded counts are not used; no "all cracked" claim (§4 DON'T) | HIGH | PASS |
| 29 | B06 | Today, US government guidance says length beats complexity | §5 safe wording ("US government guidance now says length beats complexity"); NIST SP 800-63B-4, final July 2025; "SHALL NOT impose other composition rules" | HIGH | PASS |
| 30 | B06 | At least fifteen characters when a password is all you use | §5 ("a minimum of 15 characters" when a password is the only factor; 8 within MFA). A rule for sites to require; read as guidance, fair | HIGH | PASS |
| 31 | B06 | … and no forced resets | §5 ("SHALL NOT require subscribers to change passwords periodically", except after a compromise; exception omitted) | HIGH | PASS (simplified) |
| 32 | B07 | Use a long passphrase or a password manager | NIST 800-63B-4 "SHALL allow the use of password managers and autofill" (§5); CISA, https://www.cisa.gov/secure-our-world/use-strong-passwords: "At least 16 characters—longer is stronger!", a passphrase of 4–7 unrelated words, and a password manager is "one of the easiest ways to protect ourselves"; run row 17/length table | HIGH | PASS |
| 33 | B07 | Never reuse a password | CISA (same page): "a different strong password for each account"; NIST blocklist includes "previous breach corpuses" (§5) | HIGH | PASS |
| 34 | B07 | Turn on two-step login wherever you can | CISA, https://www.cisa.gov/secure-our-world: "Use multifactor authentication and a password manager"; NIST 800-63B-4 treats MFA as the stronger option (8-character minimum within MFA, §5). "Two-step login" is the plain-language name for MFA | HIGH | PASS (simplified) |
| 35 | B07 | Screen: title "Protect Your Passwords"; steps "Long passphrase or a manager." / "Never reuse a password." / "Turn on two-step login." | rows 32–34 | HIGH | PASS |
| 36 | B07 | Screen lede: "Long, unique, and backed up." → now "Long, unique, plus a second step." | "Long" and "unique" match steps 1–2. "Backed up" is meant as the second step but reads as advice to *make backups of your passwords*, which the video never gives and no source in this pass covers. Proposed: "Long, unique, plus a second step." Changed as proposed. | — | CORRECTED |
| 37 | B07 | Screen sparkLine: "Length beats clever symbols." | §5 (length minimum; "SHALL NOT impose other composition rules"); run length table: 12 random lowercase (9.5e16) > 8 from the full keyboard (6.6e15), §6 "Length grows the search space faster than adding symbols does" | HIGH / measured | PASS (simplified) |
| 38 | B08 | "A fingerprint, a pinch of salt, and a slow hash." | summary of B01, B03, B04 | — | PASS |
| 39 | B08 | "I'm Row-Haan, for Humanitarians AI." | sign-off; phonetic spelling per channel rule | — | PASS |
| 40 | B08 | Screen: "How Passwords Are Stored", "@HumanitariansAI", "Rohan V." | title card | — | EXEMPT (title card) |

## Held: proposed re-wordings (6 rows; re-voice, align and re-sync before GATE F)

- **Row 9 (B01).** Current: "… and half the fingerprint changes." Proposed: "… and the whole fingerprint looks
  different: about half of its bits flip." Re-anchor cue `half` (e.g. "half of its bits"). Alternative if the B01
  visual will show bits, not hex: "… and about half the fingerprint's bits flip."
- **Row 12 (B02).** Current: "Crack one, and you've cracked them all." Proposed: "Crack one, and you've cracked every
  account that shares it."
- **Row 22 (B05).** Current: "Now an attacker with a list of thirteen hundred common patterns." Proposed: "Now an
  attacker with a list of thirteen hundred patterns, the same ones my pretend users chose from."
- **Row 25 (B05).** Current: "With salt and a slow hash, about three and a half days, on my laptop." Proposed: "With
  salt and a slow hash, the same guesses would take about three and a half days on my laptop."
- **Row 26 (B05).** Current: "The random sixteen-character passwords never fell." Proposed: "The random
  sixteen-character passwords weren't on the list, so none of them fell."
- **Row 36 (B07 screen).** Current lede: "Long, unique, and backed up." Proposed: "Long, unique, plus a second step."
  (On-screen only; no re-voice.)

Change each verdict to PASS once the audio is regenerated, `align.py` + `sync_cues.py` re-run and the cue anchors
re-checked.

## Arithmetic, checked separately

- **Avalanche.** SHA-256("maple2019") = 260fdb7f…b2d8, SHA-256("maple2018") = 400a96d2…e6c6 (results.json). XOR
  popcount 127 of 256 bits (49.6%); hex characters differing: 60 of 64 (93.8%), recomputed for this check. Two random
  hex digits differ 15/16 of the time, so ~60 is expected.
- **Sharing.** 1,000 accounts → 516 distinct unsalted fingerprints; accounts in a group of 2+ = 611 (61.1%). Top
  groups: Tiger2019 82, Orbit2025 53, garden1 28 (results.json `top_plain`). Salted: 1,000 distinct, 0 shared.
- **Guessing list.** 52 words × 12 suffixes × 2 capitalisations = 1,296 → "thirteen hundred".
- **Salted work.** Each cracked account costs its pattern's list position; each random account costs the full 1,296.
  123 × 1,296 = 159,408; the 877 pattern accounts add 522,072; total 681,480 (log).
- **Slow projection.** 681,480 ÷ 2.236/s (unrounded) = 304,768 s ÷ 86,400 = 3.53 days → "about three and a half days".
  With the rounded 2.24/s: 304,232 s, also 3.5 days.
- **Slow vs fast.** 870,589 ÷ 2.24 ≈ 389,000× per guess (log: 389,341); measured salted-fast attack 705 ms vs projected
  304,768 s ≈ 432,000× in wall time (the fast attack also does Python loop overhead).
- **Attacker hardware (not in the video; why "on my laptop" must stay).** §2 (MED): one RTX 4090 ≈ 22.0 GH/s SHA2-256,
  ≈ 25,000× the laptop. PBKDF2-HMAC-SHA256: 8.87 MH/s at 999 iterations ≈ 8.87e6 × 999 ÷ 600,000 ≈ 14,800 guesses/s
  at 600,000 → the 681,480 guesses in ≈ 46 s on one card. The slow hash still costs ~400,000× more than fast SHA-256 on
  any hardware; the lesson that survives is the ratio, plus not being on the list.
- **Length table (not spoken).** 26^8 = 2.09e11 → 2.8 days at 870,589/s; 95^8 = 6.63e15 → 241 years; 26^12 = 9.54e16
  → 3,473 years; 26^16 = 4.36e22 → 1.59e9 years (log). These are the laptop's speeds, not an attacker's.

## Not claimed

- That 61%, 82, 877/123 or "every pattern account fell" describe real users or real breaches. They are the pretend
  site's, set by the account model.
- That three and a half days is how long a real attacker would take (row 25 and the arithmetic above).
- That a hash can be reversed, or that MD5/SHA-256 are "broken" for passwords (§2 DON'T): the problem is speed.
- That hashing is encryption, or that a site decrypts your password (§1 DON'T).
- Any LinkedIn or Adobe totals, or that any breach was "all cracked" (§4).
- That NIST bans passwords or that passkeys replace them (§5 DON'T); that 15 characters is required when MFA is used.
- That PBKDF2 is memory-hard (§3 DON'T), or that 600,000 is OWASP's only or first-choice setting.
- A crack time for any real person's password (§6 DON'T).
