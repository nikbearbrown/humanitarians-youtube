# SOURCES — How Passwords Are Stored

Full notes, confidence levels and the "don't say" items: `week-15/_research/facts-passwords.md`. Pages read
2026-12-03; the fact check (FACTCHECK) added two CISA pages on 2026-12-04. No breach data or password lists were
downloaded. No person is named here, in the narration or on screen (fellows-repo rule); one benchmark page whose web
address carries an individual's handle is left out.

## Hashing, salt and pepper

- OWASP, Password Storage Cheat Sheet: hash passwords, don't store them in plain text or encrypt them ("hashing is a
  one-way function"); a salt is "a unique, randomly generated string that is added to each password", so the same
  password gives different hashes; fast hashes "allow attackers to perform large numbers of guesses quickly";
  PBKDF2-HMAC-SHA256 at 600,000 iterations (OWASP's option where FIPS-140 is needed; its first choice is Argon2id).
  <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html>. B01, B03, B04.
- NIST SP 800-63B-4: passwords "SHALL be salted and hashed using a suitable password hashing scheme".
  <https://pages.nist.gov/800-63-4/sp800-63b.html>. B00, B03.
- RFC 9106 (Argon2): a 16-byte salt "is RECOMMENDED", the size `passwords.py` uses; salts are not secret and are
  stored next to the hash. <https://www.rfc-editor.org/rfc/rfc9106.html>. B03.
- RFC 8018 (PBKDF2, from PKCS #5; Jan 2017): PBKDF2 repeats an HMAC many times; its own "minimum iteration count of 1,000" is
  far below today's guidance. <https://www.rfc-editor.org/rfc/rfc8018.html>. B04 ("Repeated six hundred thousand
  times" simplifies the iterated HMAC).
- Pepper (a secret kept apart from the hash; OWASP and NIST): background; not stated, and not confused with salt.

## Slow hashes

- RFC 7914 (scrypt), and OWASP's scrypt setting N=2^17 (128 MiB), r=8, p=1, the one `passwords.py` times.
  <https://www.rfc-editor.org/rfc/rfc7914.html>. B04 (on screen only: scrypt 2.15 guesses a second).
- bcrypt ("A Future-Adaptable Password Scheme", USENIX 1999) and Argon2 (Password Hashing Competition winner, 2015):
  <https://www.usenix.org/conference/1999-usenix-annual-technical-conference/future-adaptable-password-scheme>,
  <https://www.password-hashing.net/>. Background; not stated.

## How fast attackers are

- A public hashcat benchmark on one gaming graphics card (2022; MED in the fact sheet): about 22.0 billion SHA2-256
  guesses a second, and 8.87 million PBKDF2-HMAC-SHA256 at 999 iterations. Its page is left out because its address
  carries an individual's handle; a corroborating forum thread: <https://hashcat.net/forum/post-56468.html>.
  Background; not stated. FACTCHECK uses it to show why "on my laptop" must stay in B04 and B05 (on that card the
  3.5 days would be about a minute).
- Hive Systems, "Are your passwords in the green?" (2025): its crack-time table assumes randomly generated
  passwords. <https://www.hivesystems.com/blog/are-your-passwords-in-the-green-2025>. Background; not stated.

## Breach lessons

- TechCrunch, 2016: the LinkedIn passwords stolen in 2012 were stored as "unsalted SHA-1 hashes"; LinkedIn says it
  has since salted its hashes.
  <https://techcrunch.com/2016/05/18/117-million-linkedin-emails-and-passwords-from-a-2012-hack-just-got-posted-online>.
  B06. No totals are spoken (LinkedIn never confirmed them).
- Adobe, 2013 (encrypted, not hashed, with readable hints): CSO Online, PCWorld, Have I Been Pwned. Background; not
  stated.

## Today's guidance

- NIST SP 800-63B-4 (final, July 2025): a minimum of 15 characters when a password is the only factor (8 within
  multi-factor); sites "SHALL NOT impose other composition rules" and "SHALL NOT require subscribers to change
  passwords periodically" (except after a compromise); sites "SHALL allow the use of password managers and
  autofill". <https://csrc.nist.gov/pubs/sp/800/63/b/4/final>,
  <https://pages.nist.gov/800-63-4/sp800-63b.html>. B06, B07.
- CISA, "Use strong passwords": long passwords or passphrases, a different strong password for each account, and a
  password manager. <https://www.cisa.gov/secure-our-world/use-strong-passwords>. B07.
- CISA, "Secure Our World": "Use multifactor authentication and a password manager".
  <https://www.cisa.gov/secure-our-world>. B07 ("two-step login" is the plain-language name for multi-factor).

## Evidence and tools

- `passwords.py`, `build_hf.py`, `author_sheet.py`, `hyperframes/scenes/` and `evidence/` in this folder; the shared
  week kit in `week-15/_kit/` (`hfkit.py`, `hfparts.py`, `kit3.js`, `author.py`, `add_qc.py`, `inkfloor.py`,
  `vertical_strings.py`); `week-15/run_audio.sh`, `snap.sh`, `render_hf.sh`, `hfgate.py`.
- Python's `hashlib` (MD5, SHA-256, PBKDF2-HMAC-SHA256, scrypt) and NumPy; no cracking tool.
- three.js 0.187.0 (MIT licence), shipped in `hyperframes/assets/` (`three.module.min.js`, `three.core.min.js`,
  `three-LICENSE.txt`); vendored for the week in `week-15/_vendor`.
- HyperFrames 0.8.43 (HTML rendered to video, GSAP timeline); Kokoro `af_bella` for the narration; Source Serif 4
  and Inter for type.
